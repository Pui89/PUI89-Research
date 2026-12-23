#!/usr/bin/env python3
"""Leakage-aware classical baseline for the integrated PUI89 synthetic schema.

UNKNOWN labels are excluded from supervised scoring and coverage is reported.
Simulator/latent/true-state fields are excluded from model inputs. Model fitting
requires an explicit SYNTHETIC_ONLY acknowledgement.
"""
from __future__ import annotations
import argparse, hashlib, json, math, time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

# Categorical screening targets emitted by parallel_synthetic_engine.py.
# These do not replace topic-specific regression, geometry, control or safety metrics.
TARGET_FIELDS = {
    "C01": "appearance_group",
    "C02": "visibility_state",
    "S01": "traversability",
    "S02": "vibration_source",
    "H01": "occupancy_count",
    "H02": "hazard_state",
    "N01": "handling_event",
    "N02": "cooling_state",
    "V01": "water_hazard",
    "V02": "risk_state",
    "M01": "mobility_hazard",
    "M02": "stability_state",
}
FORBIDDEN_FEATURE_TOKENS = (
    "simulator", "latent", "ground_truth", "true_", "target_center",
    "target_geometry", "cooling_degradation_injected", "event_state",
    "event_timestamp", "scene_water_depth", "scene_friction",
    "scene_current", "scene_visibility", "robot_component_simulator",
    "terrain_component_simulator", "appearance_score", "robot_anomaly_amplitude",
    "degradation_severity", "fan_efficiency_factor", "airflow_factor", "_true",
    # Generator-known latent variables and explicit injected-fault identifiers
    # are not deployable sensor inputs and must not enter model fitting.
    "object_center_camera", "object_radius", "occlusion_fraction",
    "friction_coefficient", "sensor_fault", "injected_fault", "imu_fault",
)
FORBIDDEN_LABEL_FLAGS = ("human_annotation", "pseudo_label", "ai_prediction_used_as_ground_truth")
EXPECTED_TOPICS = set(TARGET_FIELDS)

def _flatten(value, prefix=""):
    out = {}
    if isinstance(value, bool):
        out[prefix] = float(value)
    elif isinstance(value, (int, float)) and math.isfinite(float(value)):
        out[prefix] = float(value)
    elif isinstance(value, str):
        out[prefix] = value
    elif isinstance(value, dict):
        for key in sorted(value):
            name = f"{prefix}.{key}" if prefix else str(key)
            out.update(_flatten(value[key], name))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            out.update(_flatten(item, f"{prefix}[{index}]"))
    return out

def _features(row):
    # Native structured-v1 records use "features"; legacy integrated records use "inputs".
    source = row.get("features", row.get("inputs", {}))
    flat = _flatten(source)
    return {key: value for key, value in flat.items()
            if not any(token in key.lower() for token in FORBIDDEN_FEATURE_TOKENS)}

def _label(row, topic):
    gt = row.get("ground_truth", {})
    if not isinstance(gt, dict) or gt.get("status") != "KNOWN":
        return None
    value = gt.get("value")
    field = TARGET_FIELDS[topic]
    if field is None:
        return value if isinstance(value, (str, int, float, bool)) else None
    if isinstance(gt, dict) and field in gt:
        selected = gt[field]  # Native structured-v1 generator schema.
    elif isinstance(value, dict) and field in value:
        selected = value[field]  # Legacy integrated schema.
    else:
        return None
    return selected if isinstance(selected, (str, int, float, bool)) else None

def _load_and_verify(root: Path):
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        raise ValueError("manifest.json is missing")
    raw_manifest = manifest_path.read_bytes()
    manifest = json.loads(raw_manifest)
    topics = manifest.get("topics")
    if not isinstance(topics, dict) or set(topics) != EXPECTED_TOPICS:
        raise ValueError("manifest must contain exactly the canonical C01-M02 topic set")

    # Native structured-v1 generator output is accepted directly after strict
    # hash, provenance, schema, identity and group-split checks.
    native = manifest.get("schema") == "pui89.synthetic.structured.v1"
    if native:
        rows_by_topic = {}
        for topic in sorted(EXPECTED_TOPICS):
            meta = topics[topic]
            relative = Path(meta.get("path", ""))
            if not meta.get("path") or relative.is_absolute() or ".." in relative.parts:
                raise ValueError(f"{topic}: unsafe or missing manifest path")
            path = root / relative
            if not path.is_file():
                raise ValueError(f"{topic}: dataset file is missing")
            raw = path.read_bytes()
            if hashlib.sha256(raw).hexdigest() != meta.get("sha256"):
                raise ValueError(f"{topic}: SHA-256 mismatch")
            source_rows = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
            if len(source_rows) != meta.get("records"):
                raise ValueError(f"{topic}: record count mismatch")
            normalized, seen_ids, group_splits = [], set(), defaultdict(set)
            for index, row in enumerate(source_rows):
                if row.get("schema") != "pui89.synthetic.structured.v1" or row.get("topic_id") != topic:
                    raise ValueError(f"{topic}: row {index} has invalid native schema or topic id")
                if row.get("evidence_class") != "SYNTHETIC_ONLY" or row.get("physical_validated") is not False:
                    raise ValueError(f"{topic}: row {index} has invalid evidence class")
                sid, group, split = row.get("sample_id"), row.get("scenario_group_id"), row.get("split")
                if not isinstance(sid, str) or sid in seen_ids:
                    raise ValueError(f"{topic}: missing or duplicate sample id at row {index}")
                seen_ids.add(sid)
                if not isinstance(group, str) or split not in ("train", "validation", "test"):
                    raise ValueError(f"{topic}: missing group id or invalid split at row {index}")
                group_splits[group].add(split)
                provenance = row.get("ground_truth_provenance", {})
                if provenance.get("source") != "deterministic_generator_state_and_rules":
                    raise ValueError(f"{topic}: unsupported ground-truth provenance at row {index}")
                if any(provenance.get(flag) is not False for flag in
                       ("human_annotation", "manual_correction", "ai_pseudo_label")):
                    raise ValueError(f"{topic}: forbidden label source at row {index}")
                gt = row.get("ground_truth")
                if not isinstance(gt, dict):
                    raise ValueError(f"{topic}: invalid ground-truth object at row {index}")
                target = TARGET_FIELDS[topic]
                if target not in gt:
                    raise ValueError(f"{topic}: target field {target!r} missing at row {index}")
                label = gt[target]
                normalized.append({
                    "topic_code": topic,
                    "data_class": "SYNTHETIC",
                    "inputs": row.get("features", {}),
                    "ground_truth": {
                        "status": "KNOWN" if label is not None else "UNKNOWN",
                        "value": gt,
                        "human_annotation": False,
                        "pseudo_label": False,
                        "ai_prediction_used_as_ground_truth": False,
                    },
                    "sequence_id": group,
                    "split": split,
                    "sample_id": sid,
                })
            if any(len(splits) != 1 for splits in group_splits.values()):
                raise ValueError(f"{topic}: scenario-group split leakage")
            if {row["split"] for row in normalized} != {"train", "validation", "test"}:
                raise ValueError(f"{topic}: missing one or more required splits")
            rows_by_topic[topic] = normalized
        return manifest, hashlib.sha256(raw_manifest).hexdigest(), rows_by_topic

    # Legacy integrated schema remains supported for existing datasets.
    if manifest.get("training_authorized") is not False:
        raise ValueError("unexpected manifest training gate; expected false for synthetic-only data")
    rows_by_topic = {}
    for topic in sorted(EXPECTED_TOPICS):
        meta = topics[topic]
        relative = Path(meta.get("path", ""))
        if not meta.get("path") or relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"{topic}: unsafe or missing manifest path")
        path = root / relative
        if not path.is_file():
            raise ValueError(f"{topic}: dataset file is missing")
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != meta.get("sha256_jsonl"):
            raise ValueError(f"{topic}: SHA-256 mismatch")
        rows = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
        if len(rows) != meta.get("record_count"):
            raise ValueError(f"{topic}: record count mismatch")
        for index, row in enumerate(rows):
            if row.get("topic_code") != topic or row.get("data_class") != "SYNTHETIC":
                raise ValueError(f"{topic}: row {index} has invalid topic or evidence class")
            gt = row.get("ground_truth", {})
            if not isinstance(gt, dict):
                raise ValueError(f"{topic}: row {index} has invalid ground truth schema")
            if any(gt.get(flag) is not False for flag in FORBIDDEN_LABEL_FLAGS):
                raise ValueError(f"{topic}: forbidden label provenance in row {index}")
            if gt.get("status") == "UNKNOWN" and gt.get("value") is not None:
                raise ValueError(f"{topic}: UNKNOWN label must have null value")
            if gt.get("status") not in ("KNOWN", "UNKNOWN"):
                raise ValueError(f"{topic}: invalid ground-truth status")
        rows_by_topic[topic] = rows
    return manifest, hashlib.sha256(raw_manifest).hexdigest(), rows_by_topic

def _encode(train_rows, test_rows):
    train_maps = [_features(row) for row in train_rows]
    test_maps = [_features(row) for row in test_rows]
    keys = sorted(set().union(*(item.keys() for item in train_maps)))
    if not keys:
        raise ValueError("no non-leaking model input features available")
    numeric, categorical = [], {}
    for key in keys:
        values = [item[key] for item in train_maps if key in item]
        if values and all(isinstance(value, (int, float)) for value in values):
            numeric.append(key)
        else:
            categorical[key] = sorted({str(value) for value in values})
    columns = list(numeric)
    for key, values in categorical.items():
        columns.extend(f"{key}=={value}" for value in values)
    def encode(maps):
        result = []
        for item in maps:
            vector = [float(item.get(key, 0.0)) for key in numeric]
            for key, values in categorical.items():
                current = str(item[key]) if key in item else None
                vector.extend(1.0 if current == value else 0.0 for value in values)
            result.append(vector)
        return result
    return encode(train_maps), encode(test_maps), columns

def _score_topic(rows, topic):
    groups = defaultdict(set)
    for row in rows:
        sequence, split = row.get("sequence_id"), row.get("split")
        if not isinstance(sequence, str) or split not in ("train", "validation", "test"):
            raise ValueError(f"{topic}: missing sequence_id or invalid split")
        groups[sequence].add(split)
    if any(len(splits) != 1 for splits in groups.values()):
        raise ValueError(f"{topic}: sequence-group split leakage")
    known = [(row, _label(row, topic)) for row in rows]
    unknown_count = sum(label is None for _, label in known)
    train = [(row, label) for row, label in known if row.get("split") == "train" and label is not None]
    test = [(row, label) for row, label in known if row.get("split") == "test" and label is not None]
    if not train or not test:
        return {"status": "NOT_EVALUABLE", "known_records": len(train) + len(test),
                "unknown_records": unknown_count, "reason": "no known train or test labels"}
    train_rows, y_train = zip(*train)
    test_rows, y_test = zip(*test)
    x_train, x_test, columns = _encode(train_rows, test_rows)
    means = [sum(vector[j] for vector in x_train) / len(x_train) for j in range(len(columns))]
    scales = []
    for j, mean in enumerate(means):
        variance = sum((vector[j] - mean) ** 2 for vector in x_train) / len(x_train)
        scales.append(math.sqrt(variance) or 1.0)
    def normalize(matrix):
        return [[(value - means[j]) / scales[j] for j, value in enumerate(vector)]
                for vector in matrix]
    x_train, x_test = normalize(x_train), normalize(x_test)
    classes = sorted(set(y_train), key=str)
    centroids = {}
    for label in classes:
        vectors = [vector for vector, actual in zip(x_train, y_train) if actual == label]
        centroids[label] = [sum(vector[j] for vector in vectors) / len(vectors)
                            for j in range(len(columns))]
    predictions = [min(classes, key=lambda label: sum(
        (a - b) ** 2 for a, b in zip(vector, centroids[label]))) for vector in x_test]
    correct = sum(actual == predicted for actual, predicted in zip(y_test, predictions))
    evaluated_classes = sorted(set(y_test) | set(predictions), key=str)
    per_class, f1_values = {}, []
    for label in evaluated_classes:
        tp = sum(a == label and p == label for a, p in zip(y_test, predictions))
        fp = sum(a != label and p == label for a, p in zip(y_test, predictions))
        fn = sum(a == label and p != label for a, p in zip(y_test, predictions))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_class[str(label)] = {"support": sum(a == label for a in y_test),
                                 "precision": round(precision, 6),
                                 "recall": round(recall, 6), "f1": round(f1, 6)}
        f1_values.append(f1)
    numeric_mae = None
    if all(isinstance(value, (int, float)) and not isinstance(value, bool)
           for value in list(y_test) + list(predictions)):
        numeric_mae = round(sum(abs(float(a) - float(p))
                                for a, p in zip(y_test, predictions)) / len(y_test), 6)
    occupied_f1 = None
    if topic == "H01":
        actual_occupied = [float(value) > 0 for value in y_test]
        predicted_occupied = [float(value) > 0 for value in predictions]
        tp_occ = sum(a and p for a, p in zip(actual_occupied, predicted_occupied))
        fp_occ = sum((not a) and p for a, p in zip(actual_occupied, predicted_occupied))
        fn_occ = sum(a and (not p) for a, p in zip(actual_occupied, predicted_occupied))
        precision_occ = tp_occ / (tp_occ + fp_occ) if tp_occ + fp_occ else 0.0
        recall_occ = tp_occ / (tp_occ + fn_occ) if tp_occ + fn_occ else 0.0
        occupied_f1 = round(2 * precision_occ * recall_occ / (precision_occ + recall_occ)
                            if precision_occ + recall_occ else 0.0, 6)
    raw_feature_keys = set().union(*(_flatten(row.get("features", row.get("inputs", {}))).keys() for row in rows))
    return {
        "status": "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY",
        "target_field": TARGET_FIELDS[topic] or "ground_truth.value",
        "algorithm": "standardized_nearest_centroid",
        "train_known_records": len(train), "test_known_records": len(test),
        "unknown_records_all_splits": unknown_count,
        "test_label_coverage": round(len(test) / max(1, sum(r.get("split") == "test" for r in rows)), 6),
        "feature_count": len(columns),
        "excluded_leakage_features": sorted(key for key in raw_feature_keys
            if any(token in key.lower() for token in FORBIDDEN_FEATURE_TOKENS)),
        "accuracy": round(correct / len(test), 6),
        "macro_f1": round(sum(f1_values) / len(f1_values), 6) if f1_values else 0.0,
        "numeric_mae": numeric_mae,
        "occupied_f1": occupied_f1,
        "per_class": per_class,
        "unseen_test_labels": sorted({str(label) for label in y_test if label not in classes}),
    }

def run(root: Path, output: Path, authorize: bool):
    if not authorize:
        raise PermissionError("model fitting is gated; rerun with --authorize-synthetic-baseline to acknowledge SYNTHETIC_ONLY evaluation")
    started = time.perf_counter()
    manifest, manifest_sha, rows_by_topic = _load_and_verify(root)
    results = {topic: _score_topic(rows, topic) for topic, rows in rows_by_topic.items()}
    report = {
        "schema_version": "1.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY",
        "evidence_class": "SYNTHETIC_ONLY",
        "physical_validated": False,
        "model": "standardized_nearest_centroid",
        "manifest_sha256": manifest_sha,
        "dataset_seed": manifest.get("seed"),
        "dataset_record_count": manifest.get("total_records"),
        "target_fields_by_topic": TARGET_FIELDS,
        "input_schema": manifest.get("schema", "legacy_integrated_schema"),
        "topic_count": len(results), "topics": results,
        "limitations": [
            "Classical ML only; no deep-learning weights or model checkpoint.",
            "Simulator/latent/true-state feature fields are excluded from model inputs.",
            "UNKNOWN ground truth remains UNKNOWN and is excluded from supervised scoring; coverage is reported.",
            "Scores measure agreement with synthetic generator rules, not real-world accuracy or simulator fidelity.",
            "Categorical screening targets do not replace geometric regression, continuous-state estimation, control evaluation or safety metrics required by the topic.",
            "C02 visibility classification does not validate 3D localization or reconstruction accuracy.",
            "N02 cooling-state classification does not validate energy-aware control performance.",
            "No physical validation, safety evidence, novelty clearance or Q1 readiness is established.",
        ],
        "duration_seconds": round(time.perf_counter() - started, 6),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("reports/benchmarks/pui89_integrated_12topic_baseline.json"))
    parser.add_argument("--authorize-synthetic-baseline", action="store_true",
                        help="acknowledge classical model fitting on SYNTHETIC_ONLY data")
    args = parser.parse_args()
    try:
        report = run(args.dataset_dir, args.output, args.authorize_synthetic_baseline)
    except (OSError, ValueError, KeyError, json.JSONDecodeError, PermissionError) as exc:
        print(json.dumps({"status": "HOLD", "error": str(exc), "training_authorized": False}, ensure_ascii=False))
        return 2
    print(json.dumps({"status": report["status"], "topic_count": report["topic_count"],
                      "output": str(args.output), "evidence_class": report["evidence_class"]}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
