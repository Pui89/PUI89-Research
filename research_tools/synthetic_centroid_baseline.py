#!/usr/bin/env python3
"""Train/evaluate a transparent nearest-centroid baseline on PUI89 synthetic data.

This is classical ML, not deep-neural-network training. Outputs are SYNTHETIC_ONLY
and must never be presented as physical validation or real-world performance.
"""
from __future__ import annotations
import argparse, hashlib, json, math, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

TARGETS = {
    "C01": "appearance_group", "C02": "visibility_state",
    "S01": "traversability", "S02": "vibration_source",
    "H01": "zone_occupied", "H02": "hazard_state",
    "N01": "handling_event", "N02": "cooling_state",
    "V01": "water_hazard", "V02": "risk_state",
    "M01": "mobility_hazard", "M02": "stability_state",
}
FORBIDDEN_LABEL_FLAGS = ("human_annotation", "manual_correction", "ai_pseudo_label")

def flatten(value, prefix=""):
    """Flatten nested numeric, boolean and categorical feature values."""
    out = {}
    if isinstance(value, bool):
        out[prefix] = float(value)
    elif isinstance(value, (int, float)) and math.isfinite(float(value)):
        out[prefix] = float(value)
    elif isinstance(value, str):
        out[prefix] = value
    elif isinstance(value, dict):
        for key in sorted(value):
            out.update(flatten(value[key], f"{prefix}.{key}" if prefix else str(key)))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            out.update(flatten(item, f"{prefix}[{index}]"))
    return out

def load_rows(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]

def encode_features(train_rows, test_rows):
    train_maps = [flatten(row.get("features", {})) for row in train_rows]
    test_maps = [flatten(row.get("features", {})) for row in test_rows]
    keys = sorted(set().union(*(row.keys() for row in train_maps)))
    if not keys:
        raise ValueError("no usable features found")
    numeric, categorical = [], {}
    for key in keys:
        values = [row[key] for row in train_maps if key in row]
        if all(isinstance(value, (int, float)) for value in values):
            numeric.append(key)
        else:
            categorical[key] = sorted({str(value) for value in values})
    columns = list(numeric)
    for key, values in categorical.items():
        columns.extend(f"{key}=={value}" for value in values)
    def encode(maps):
        matrix = []
        for row in maps:
            vector = [float(row.get(key, 0.0)) for key in numeric]
            for key, values in categorical.items():
                current = str(row[key]) if key in row else None
                vector.extend(1.0 if current == value else 0.0 for value in values)
            matrix.append(vector)
        return matrix
    return encode(train_maps), encode(test_maps), columns

def verify_manifest(root):
    """Verify every topic file against the generator manifest before fitting."""
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        raise ValueError(f"missing dataset manifest: {manifest_path}")
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    topics = manifest.get("topics", {})
    if set(topics) != set(TARGETS):
        raise ValueError("manifest topic registry does not match the 12 canonical topics")
    verified = {}
    for topic in TARGETS:
        meta = topics[topic]
        path = root / meta.get("path", f"{topic}.jsonl")
        if not path.is_file():
            raise ValueError(f"{topic}: dataset file missing: {path}")
        raw = path.read_bytes()
        actual_hash = hashlib.sha256(raw).hexdigest()
        if actual_hash != meta.get("sha256"):
            raise ValueError(f"{topic}: SHA-256 mismatch against manifest")
        rows = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
        if len(rows) != meta.get("records"):
            raise ValueError(f"{topic}: record count mismatch against manifest")
        verified[topic] = rows
    return manifest, hashlib.sha256(manifest_bytes).hexdigest(), verified

def fit_predict(rows, topic):
    if not rows:
        raise ValueError(f"{topic}: dataset is empty")
    if any(row.get("topic_id") != topic for row in rows):
        raise ValueError(f"{topic}: topic identity mismatch")
    if any(row.get("evidence_class") != "SYNTHETIC_ONLY" or row.get("physical_validated") is not False
           for row in rows):
        raise ValueError(f"{topic}: mixed or non-synthetic evidence; refusing training")
    for row in rows:
        provenance = row.get("ground_truth_provenance", {})
        if any(provenance.get(flag) is not False for flag in FORBIDDEN_LABEL_FLAGS):
            raise ValueError(f"{topic}: forbidden ground-truth source in {row.get('sample_id')}")
    groups = {}
    for row in rows:
        groups.setdefault(row["scenario_group_id"], set()).add(row["split"])
    if any(len(splits) != 1 for splits in groups.values()):
        raise ValueError(f"{topic}: scenario group leakage across splits")

    train = [row for row in rows if row.get("split") == "train"]
    test = [row for row in rows if row.get("split") == "test"]
    if not train or not test:
        raise ValueError(f"{topic}: train and test splits are both required")
    target = TARGETS[topic]
    def label(row):
        value = row.get("ground_truth", {})
        # C01's generator intentionally stores the appearance-group label
        # as a scalar string; other topic targets are fields in a dict.
        if isinstance(value, str) and topic == "C01" and target == "appearance_group":
            return value
        if not isinstance(value, dict) or target not in value:
            raise ValueError(f"{topic}: missing ground-truth target {target}")
        return str(value[target])
    y_train = [label(row) for row in train]
    y_test = [label(row) for row in test]
    x_train, x_test, columns = encode_features(train, test)
    means = [sum(row[j] for row in x_train) / len(x_train) for j in range(len(columns))]
    scales = []
    for j, mean in enumerate(means):
        variance = sum((row[j] - mean) ** 2 for row in x_train) / len(x_train)
        scales.append(math.sqrt(variance) or 1.0)
    def normalize(matrix):
        return [[(value - means[j]) / scales[j] for j, value in enumerate(row)] for row in matrix]
    x_train, x_test = normalize(x_train), normalize(x_test)

    classes = sorted(set(y_train))
    centroids = {}
    for cls in classes:
        vectors = [x for x, y in zip(x_train, y_train) if y == cls]
        centroids[cls] = [sum(x[j] for x in vectors) / len(vectors) for j in range(len(columns))]
    predictions = [
        min(classes, key=lambda cls: sum((a - b) ** 2 for a, b in zip(x, centroids[cls])))
        for x in x_test
    ]
    total = len(y_test)
    correct = sum(y == pred for y, pred in zip(y_test, predictions))
    per_class, f1_values = {}, []
    for cls in sorted(set(y_test) | set(predictions)):
        tp = sum(y == cls and pred == cls for y, pred in zip(y_test, predictions))
        fp = sum(y != cls and pred == cls for y, pred in zip(y_test, predictions))
        fn = sum(y == cls and pred != cls for y, pred in zip(y_test, predictions))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_class[cls] = {"support": sum(y == cls for y in y_test),
                          "precision": round(precision, 6), "recall": round(recall, 6),
                          "f1": round(f1, 6)}
        f1_values.append(f1)
    return {
        "target": target, "algorithm": "standardized_nearest_centroid",
        "train_records": len(train), "test_records": total,
        "feature_count": len(columns), "feature_columns": columns,
        "classes_in_train": classes, "accuracy": round(correct / total, 6),
        "macro_f1": round(sum(f1_values) / len(f1_values), 6) if f1_values else 0.0,
        "per_class": per_class, "predictions_correct": correct,
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-dir", default="datasets/synthetic/structured_v1")
    parser.add_argument("--output", default="reports/benchmarks/pui89_synthetic_centroid_v1.json")
    args = parser.parse_args()
    root = Path(args.dataset_dir)
    started = time.perf_counter()
    manifest, manifest_sha256, verified_rows = verify_manifest(root)
    result = {
        "schema_version": "1.1",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "SYNTHETIC_BASELINE_BENCHMARK",
        "evidence_class": "SYNTHETIC_ONLY",
        "physical_validated": False,
        "model": "standardized_nearest_centroid",
        "training": "fit class centroids on train split only; categorical values one-hot encoded",
        "evaluation_split": "test",
        "dataset_seed": manifest.get("seed"),
        "dataset_manifest_sha256": manifest_sha256,
        "dataset_record_count": manifest.get("total_records"),
        "topics": {},
        "limitations": [
            "Classical ML baseline only; not a deep neural network.",
            "Scores measure fit to synthetic generator labels, not real-world accuracy.",
            "Synthetic generator rules and thresholds may make tasks artificially easy.",
            "C02 evaluates visibility-state classification only, not 3D localization regression.",
            "No physical validation, safety evidence, Q1 novelty or product-readiness claim.",
        ],
    }
    for topic in TARGETS:
        result["topics"][topic] = fit_predict(verified_rows[topic], topic)
    result["duration_seconds"] = round(time.perf_counter() - started, 6)
    result["status"] = "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY"
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "topic_count": len(result["topics"]),
                      "output": str(output), "evidence_class": "SYNTHETIC_ONLY"}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
