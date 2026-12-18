"""Dependency-free AI-first baseline experiments for the canonical PUI89 topics.

This module implements a transparent nearest-centroid classifier and majority baseline.
It is a research baseline, not a production model or a safety controller.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

CANONICAL_TOPICS = {
    "C01": {"title": "Automatic Coconut Appearance-Group Classification under Visual Variations", "target_path": ("value",), "description": "four observable appearance groups", "adapter_status": "PROVISIONAL_CLASSIFICATION_PROXY"},
    "C02": {"title": "Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction", "target_path": ("value", "localization_valid"), "description": "localization validity only; not 3D coordinate/range regression", "adapter_status": "PROVISIONAL_CLASSIFICATION_PROXY"},
    "S01": {"title": "Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation", "target_path": ("value",), "description": "robot-conditioned traversability", "adapter_status": "PROVISIONAL_CLASSIFICATION_PROXY"},
    "S02": {"title": "Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies", "target_path": ("value", "source_class"), "description": "requires source-attribution labels from separate external-excitation and injected-fault states", "adapter_status": "BLOCKED"},
    "H01": {"title": "Privacy-Preserving Identity-Free Occupancy Estimation", "target_path": ("occupancy_state",), "description": "occupancy state; privacy action is not occupancy", "adapter_status": "BLOCKED"},
    "H02": {"title": "Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment", "target_path": ("value",), "description": "supported hazard evidence state", "adapter_status": "PROVISIONAL_CLASSIFICATION_PROXY"},
    "N01": {"title": "Luggage Handling-Event Reconstruction from Multimodal Sensor Data", "target_path": ("value", "event_type"), "description": "event class only; not temporal boundaries or physically validated impact estimation", "adapter_status": "PROVISIONAL_CLASSIFICATION_PROXY"},
    "V01": {"title": "Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions", "target_path": ("value",), "description": "declared road/water hazard classification proxy; not perception geometry", "adapter_status": "PROVISIONAL_CLASSIFICATION_PROXY"},
    "V02": {"title": "Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention", "target_path": ("risk_state",), "description": "requires risk target with asynchronous timing/fault evidence; sufficiency-only labels are not risk", "adapter_status": "BLOCKED"},
    "M01": {"title": "Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment", "target_path": ("water_depth_mm",), "description": "continuous rider-view water-depth regression; this classifier does not implement regression", "adapter_status": "BLOCKED"},
    "M02": {"title": "Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults", "target_path": ("value", "risk_state"), "description": "simulated risk-state classification proxy", "adapter_status": "PROVISIONAL_CLASSIFICATION_PROXY"},
}
# Values that reveal the answer or simulator's hidden state are never model inputs.
FORBIDDEN_FEATURE_TOKENS = ("ground_truth", "label", "target", "simulator_", "latent", "event_state", "risk_state", "rule", "source")


def _get_path(obj: Any, path: tuple[str, ...]) -> Any:
    cur = obj
    for key in path:
        if not isinstance(cur, dict) or key not in cur:
            return None
        cur = cur[key]
    return cur


def _flatten_numeric(value: Any, prefix: str = "") -> dict[str, float]:
    out: dict[str, float] = {}
    if isinstance(value, bool):
        out[prefix] = float(value)
    elif isinstance(value, (int, float)) and not isinstance(value, bool):
        number = float(value)
        if math.isfinite(number):
            out[prefix] = number
    elif isinstance(value, dict):
        for key in sorted(value):
            name = f"{prefix}.{key}" if prefix else str(key)
            if any(token in name.lower() for token in FORBIDDEN_FEATURE_TOKENS):
                continue
            out.update(_flatten_numeric(value[key], name))
    elif isinstance(value, (list, tuple)):
        for index, item in enumerate(value):
            name = f"{prefix}[{index}]"
            out.update(_flatten_numeric(item, name))
    return out


def _features(row: dict[str, Any], columns: list[str]) -> list[float]:
    flat = _flatten_numeric(row.get("inputs", {}))
    return [flat.get(column, 0.0) for column in columns]


def _macro_f1(actual: list[str], predicted: list[str]) -> float:
    labels = sorted(set(actual) | set(predicted))
    if not labels:
        return 0.0
    scores = []
    for label in labels:
        tp = sum(a == label and p == label for a, p in zip(actual, predicted))
        fp = sum(a != label and p == label for a, p in zip(actual, predicted))
        fn = sum(a == label and p != label for a, p in zip(actual, predicted))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        scores.append(2 * precision * recall / (precision + recall) if precision + recall else 0.0)
    return sum(scores) / len(scores)


def _split_groups(rows: list[dict[str, Any]], seed: int, test_fraction: float) -> tuple[list[int], list[int]]:
    groups: dict[str, list[int]] = defaultdict(list)
    for i, row in enumerate(rows):
        groups[str(row.get("sequence_id", row.get("record_id", i)))].append(i)
    names = sorted(groups)
    if len(names) < 2:
        raise ValueError("at least two independent sequence groups are required")
    random.Random(seed).shuffle(names)
    n_test = max(1, min(len(names) - 1, round(len(names) * test_fraction)))
    test_groups = set(names[:n_test])
    train = [i for name, indexes in groups.items() if name not in test_groups for i in indexes]
    test = [i for name, indexes in groups.items() if name in test_groups for i in indexes]
    return train, test


def run_experiment(
    records: list[dict[str, Any]],
    topic_code: str,
    seed: int = 89,
    test_fraction: float = 0.2,
    abstain_distance_quantile: float = 0.98,
) -> dict[str, Any]:
    code = topic_code.upper()
    if code not in CANONICAL_TOPICS:
        raise ValueError(f"not an active canonical topic: {topic_code}")
    if CANONICAL_TOPICS[code]["adapter_status"] == "BLOCKED":
        raise ValueError(f"{code} is blocked in this classifier runner: implement its task-specific target/model before running")
    if not 0.1 <= test_fraction <= 0.5:
        raise ValueError("test_fraction must be between 0.1 and 0.5")
    if not 0.5 <= abstain_distance_quantile <= 1.0:
        raise ValueError("abstain_distance_quantile must be between 0.5 and 1.0")
    usable = []
    unknown_count = 0
    for row in records:
        if row.get("topic_code") != code:
            raise ValueError("mixed-topic input is forbidden")
        gt = row.get("ground_truth", {})
        if gt.get("status") != "KNOWN":
            unknown_count += 1
            continue
        label = _get_path(gt, CANONICAL_TOPICS[code]["target_path"])
        if isinstance(label, bool):
            label = "true" if label else "false"
        if not isinstance(label, (str, int, float)):
            raise ValueError(f"{code} target is not a scalar classification label; use a task-specific regressor")
        item = dict(row)
        item["_ai_first_target"] = str(label)
        usable.append(item)
    if len(usable) < 20:
        raise ValueError("at least 20 KNOWN records are required for a baseline experiment")
    columns = sorted({key for row in usable for key in _flatten_numeric(row.get("inputs", {}))})
    if not columns:
        raise ValueError("no admissible numeric input features found")
    train_idx, test_idx = _split_groups(usable, seed, test_fraction)
    train_rows = [usable[i] for i in train_idx]
    test_rows = [usable[i] for i in test_idx]
    train_labels = [row["_ai_first_target"] for row in train_rows]
    test_labels = [row["_ai_first_target"] for row in test_rows]
    counts = Counter(train_labels)
    majority = counts.most_common(1)[0][0]

    raw_train = [_features(row, columns) for row in train_rows]
    means = [sum(x[j] for x in raw_train) / len(raw_train) for j in range(len(columns))]
    scales = []
    for j, mean in enumerate(means):
        variance = sum((x[j] - mean) ** 2 for x in raw_train) / len(raw_train)
        scales.append(math.sqrt(variance) if variance > 1e-12 else 1.0)

    def transform(row: dict[str, Any]) -> list[float]:
        values = _features(row, columns)
        return [(values[j] - means[j]) / scales[j] for j in range(len(columns))]

    centroids: dict[str, list[float]] = {}
    for label in sorted(counts):
        members = [transform(row) for row in train_rows if row["_ai_first_target"] == label]
        centroids[label] = [sum(v[j] for v in members) / len(members) for j in range(len(columns))]

    # Training-set nearest-centroid distances define a transparent abstention threshold.
    train_distances = []
    for row in train_rows:
        label = row["_ai_first_target"]
        vector = transform(row)
        train_distances.append(math.sqrt(sum((a - b) ** 2 for a, b in zip(vector, centroids[label]))))
    sorted_distances = sorted(train_distances)
    q_index = min(len(sorted_distances) - 1, math.ceil(abstain_distance_quantile * len(sorted_distances)) - 1)
    distance_threshold = sorted_distances[q_index]

    predictions = []
    ai_labels = []
    majority_labels = []
    abstained = 0
    for row in test_rows:
        vector = transform(row)
        distances = {
            label: math.sqrt(sum((a - b) ** 2 for a, b in zip(vector, centre)))
            for label, centre in centroids.items()
        }
        predicted = min(distances, key=distances.get)
        distance = distances[predicted]
        is_unknown = distance > distance_threshold
        abstained += int(is_unknown)
        ai_labels.append("UNKNOWN" if is_unknown else predicted)
        majority_labels.append(majority)
        predictions.append({
            "record_id": row["record_id"],
            "prediction": "UNKNOWN" if is_unknown else predicted,
            "predicted_class_before_abstention": predicted,
            "nearest_centroid_distance": distance,
            "abstained": is_unknown,
        })

    covered = [i for i, value in enumerate(ai_labels) if value != "UNKNOWN"]
    covered_actual = [test_labels[i] for i in covered]
    covered_pred = [ai_labels[i] for i in covered]
    correct = sum(a == p for a, p in zip(covered_actual, covered_pred))
    return {
        "status": "EXPERIMENT_COMPLETED_NOT_VALIDATED",
        "topic_code": code,
        "canonical_title": CANONICAL_TOPICS[code]["title"],
        "target_description": CANONICAL_TOPICS[code]["description"],
        "algorithm": "standardized_nearest_centroid",
        "baseline": "training_majority_class",
        "seed": seed,
        "split": "grouped_by_sequence_id",
        "train_count": len(train_rows),
        "test_count": len(test_rows),
        "unknown_ground_truth_excluded": unknown_count,
        "feature_columns": columns,
        "class_counts_train": dict(sorted(counts.items())),
        "majority_baseline_accuracy": sum(a == majority for a in test_labels) / len(test_labels),
        "ai_coverage": len(covered) / len(test_rows),
        "ai_abstention_rate": abstained / len(test_rows),
        "ai_accuracy_on_covered": correct / len(covered) if covered else None,
        "ai_macro_f1_on_covered": _macro_f1(covered_actual, covered_pred) if covered else None,
        "distance_abstention_threshold": distance_threshold,
        "predictions": predictions,
        "limitations": [
            "synthetic benchmark only; no physical validation",
            "nearest-centroid is a transparent classical AI baseline, not a deep neural model",
            "classification adapter only; continuous 3D/depth/impulse targets require regression models",
            "synthetic feature/label leakage and task-to-canonical-scope alignment require separate review",
            "abstention threshold is heuristic and requires calibration on an independent validation set",
        ],
        "training_authorized": False,
        "human_annotation_used": False,
        "pseudo_labels_used": False,
        "ai_predictions_are_ground_truth": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a grouped AI-first classical baseline on one canonical topic.")
    parser.add_argument("--topic", required=True, choices=sorted(CANONICAL_TOPICS))
    parser.add_argument("--input", required=True, help="Topic JSONL file generated by an approved data pipeline")
    parser.add_argument("--out", required=True, help="Output JSON report path")
    parser.add_argument("--seed", type=int, default=89)
    args = parser.parse_args()
    rows = [json.loads(line) for line in Path(args.input).read_text(encoding="utf-8").splitlines() if line.strip()]
    report = run_experiment(rows, args.topic, seed=args.seed)
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k != "predictions"}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
