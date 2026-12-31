#!/usr/bin/env python3
"""Generate, audit and run conservative CPU-only baselines for canonical PUI89 topics.

Uses only the Python standard library and existing PUI89 synthetic generators.
This is an experiment runner, not a high-fidelity simulator or physical validator.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from pui89_core.topic_generators import (
    TOPIC_PRODUCTS,
    build_manifest,
    canonical_jsonl,
    generate_topic_records,
    validate_topic_records,
)
from pui89_core.synthetic_semantics import validate_semantic_records
from pui89_core.c02_geometry import evaluate_c02_geometry
from pui89_core.n02_residual_baselines import evaluate_n02_residual_baselines, evaluate_n02_controller_counterfactual

TOPICS = tuple(TOPIC_PRODUCTS)
# Fail closed where labels are directly computable from exposed inputs or
# where the current GT does not provide a meaningful supervised target.
# C01/S01 now use noisy observations and audit-only latent truth on this branch;
# their CPU baselines are exploratory and remain synthetic-only.
BLOCKED_TRAINING = {
    "H01": "H01 now includes synthetic room-layout profiles, room area, sensor-mount geometry and repeated room/site-device groups (five episodes per group); these are simulator-generated proxies, not independent real rooms/sites/devices. Remain blocked pending overlapping sensor ranges analysis across room profiles, true room-layout/trajectory episode/group-disjoint OOD, count ground truth, confounder-stratified negative controls and privacy/non-linkability evaluation.",
    "N02": "Class-conditional observability is improved: a residual-detector benchmark now includes synthetic train/validation-only threshold calibration, and the energy-aware fan/load controller has a paired synthetic counterfactual on held-out thermal-parameter groups. This is not hardware calibration or physical controller validation; held-out detector FPR/F1, thermal model assumptions and energy/workload proxies remain synthetic. Remain blocked pending external thermal calibration, workload/ambient and parameter-shift OOD, independent negative controls, sensitivity/ablation, statistical analysis, physical validation and safety/energy-throughput review.",
    "M02": "Five within-group synthetic episodes now include predeclared nominal-stable, road-disturbance-only, instability-positive, sensor-only-fault and sensor-dropout controls. The planar roll-moment model remains simplified, uncalibrated and independently unreviewed; controls are synthetic contract checks, not a validated two-wheel dynamics benchmark. Remain blocked pending independent dynamics review, calibrated parameter envelope, statistical/robustness analysis and physical validation.",
}
LABEL_PATHS = {
    "C02": ("localization_valid",),
    "N02": ("degradation_state",),
    "S02": ("robot_fault_type",),
    "N01": ("event_type",),
    "V01": ("hazard_state",),
    "V02": ("risk_state",),
    "M01": ("hazard_state",),
    "M02": ("stability_state",),
}
# For H01 the label is the scalar GT value; the remaining paths address nested GT.
TRAINABLE = {"C01", "C02", "S01", "S02", "H02", "N01", "V01", "V02", "M01"}

def nested_get(obj: Any, path: tuple[str, ...]) -> Any:
    for part in path:
        if not isinstance(obj, dict):
            return None
        obj = obj.get(part)
    return obj

def label_for(topic: str, row: dict[str, Any]) -> str | None:
    if row.get("ground_truth", {}).get("status") != "KNOWN":
        return None
    value = row["ground_truth"].get("value")
    path = LABEL_PATHS.get(topic)
    label = value if path is None else nested_get(value, path)
    if label is None or isinstance(label, (dict, list)):
        return None
    return str(label)

def flatten_inputs(value: Any, prefix: str = "") -> dict[str, Any]:
    out: dict[str, Any] = {}
    if isinstance(value, dict):
        for key in sorted(value):
            name = f"{prefix}.{key}" if prefix else str(key)
            out.update(flatten_inputs(value[key], name))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            name = f"{prefix}[{index}]"
            out.update(flatten_inputs(item, name))
    elif isinstance(value, bool):
        out[prefix] = float(value)
    elif isinstance(value, (int, float)) and math.isfinite(float(value)):
        out[prefix] = float(value)
    elif isinstance(value, str):
        out[prefix] = value
    return out

def split_name(group_id: str, seed: int) -> str:
    digest = hashlib.sha256(f"{seed}:{group_id}".encode()).digest()
    bucket = int.from_bytes(digest[:4], "big") % 100
    return "train" if bucket < 70 else ("validation" if bucket < 85 else "test")


def grouping_key_for(row: dict[str, Any]) -> tuple[str, str]:
    """Return the strongest declared synthetic OOD group available for a topic."""
    for field in ("room_layout_group_id", "thermal_group_id", "dynamics_group_id",
                  "site_device_group_id", "episode_id", "scene_id"):
        if row.get(field):
            return field, str(row[field])
    return "record_id", str(row["record_id"])


def assign_group_splits(rows: list[dict[str, Any]], seed: int) -> dict[str, str]:
    """Assign every record sharing the strongest declared group to one split."""
    group_splits: dict[str, str] = {}
    record_splits: dict[str, str] = {}
    for row in rows:
        _, group_id = grouping_key_for(row)
        group_splits.setdefault(group_id, split_name(group_id, seed))
        record_splits[str(row["record_id"])] = group_splits[group_id]
    return record_splits


def build_group_split_audit(rows: list[dict[str, Any]], seed: int) -> dict[str, Any]:
    split = assign_group_splits(rows, seed)
    groups: dict[str, str] = {}
    split_records = Counter()
    split_groups = Counter()
    for row in rows:
        field, group_id = grouping_key_for(row)
        name = split[str(row["record_id"])]
        if group_id in groups and groups[group_id] != name:
            return {"status": "FAIL_GROUP_LEAKAGE", "grouping_field": field}
        groups[group_id] = name
        split_records[name] += 1
    for name in groups.values():
        split_groups[name] += 1
    return {
        "status": "PASS_SYNTHETIC_GROUP_DISJOINT",
        "grouping_field": grouping_key_for(rows[0])[0] if rows else "none",
        "unique_groups": len(groups),
        "groups_by_split": dict(split_groups),
        "records_by_split": dict(split_records),
        "group_disjoint": True,
        "physical_or_external_ood_established": False,
    }

def fit_encoder(train_rows: list[dict[str, Any]]) -> tuple[list[str], dict[str, Any]]:
    flattened = [flatten_inputs(row["inputs"]) for row in train_rows]
    keys = sorted({k for row in flattened for k in row})
    spec: dict[str, Any] = {}
    for key in keys:
        vals = [row[key] for row in flattened if key in row]
        numeric = [v for v in vals if isinstance(v, (int, float))]
        if len(numeric) == len(vals):
            mean = sum(numeric) / max(1, len(numeric))
            variance = sum((v - mean) ** 2 for v in numeric) / max(1, len(numeric))
            spec[key] = ("num", mean, math.sqrt(variance) or 1.0)
        else:
            spec[key] = ("cat", sorted({str(v) for v in vals}))
    return keys, spec

def encode(row: dict[str, Any], keys: list[str], spec: dict[str, Any]) -> list[float]:
    flat = flatten_inputs(row["inputs"])
    vector: list[float] = []
    for key in keys:
        if key not in flat:
            if spec[key][0] == "num":
                vector.append(0.0)
            else:
                vector.extend([0.0] * len(spec[key][1]))
            continue
        item = spec[key]
        value = flat[key]
        if item[0] == "num":
            vector.append((float(value) - item[1]) / item[2] if isinstance(value, (int, float)) else 0.0)
        else:
            categories = item[1]
            vector.extend([1.0 if str(value) == category else 0.0 for category in categories])
    return vector

def train_centroid(train_rows: list[dict[str, Any]], topic: str, seed: int) -> dict[str, Any]:
    usable = [(row, label_for(topic, row)) for row in train_rows]
    usable = [(row, label) for row, label in usable if label is not None]
    if len(usable) < 10 or len({label for _, label in usable}) < 2:
        return {"status": "NOT_TRAINED", "reason": "fewer_than_10_examples_or_fewer_than_2_classes"}
    encoder_rows = [row for row, _ in usable]
    keys, spec = fit_encoder(encoder_rows)
    vectors = [(encode(row, keys, spec), label) for row, label in usable]
    grouped: dict[str, list[list[float]]] = defaultdict(list)
    for vector, label in vectors:
        grouped[label].append(vector)
    centroids = {}
    for label, group in grouped.items():
        centroids[label] = [sum(v[i] for v in group) / len(group) for i in range(len(group[0]))]
    return {
        "status": "TRAINED_BASELINE",
        "feature_keys": keys,
        "encoder": spec,
        "centroids": centroids,
        "train_count": len(usable),
        "class_counts": {k: len(v) for k, v in grouped.items()},
        "seed": seed,
        "method": "standardized_numeric_one_hot_categorical_nearest_centroid",
    }

def predict(model: dict[str, Any], row: dict[str, Any]) -> str:
    vector = encode(row, model["feature_keys"], model["encoder"])
    best_label, best_distance = None, float("inf")
    for label, centroid in sorted(model["centroids"].items()):
        distance = sum((a - b) ** 2 for a, b in zip(vector, centroid))
        if distance < best_distance:
            best_label, best_distance = label, distance
    return str(best_label)

def holdout_gate(rows: list[dict[str, Any]], topic: str, minimum_known: int = 30) -> dict[str, Any]:
    labels = [label_for(topic, row) for row in rows]
    labels = [label for label in labels if label is not None]
    classes = sorted(set(labels))
    if len(labels) < minimum_known:
        return {"status": "BLOCKED_INSUFFICIENT_TEST_LABELS", "test_known": len(labels),
                "minimum_required": minimum_known, "test_classes": len(classes)}
    if len(classes) < 2:
        return {"status": "BLOCKED_SINGLE_CLASS_HOLDOUT", "test_known": len(labels),
                "minimum_required": minimum_known, "test_classes": len(classes)}
    return {"status": "PASS", "test_known": len(labels),
            "minimum_required": minimum_known, "test_classes": len(classes)}


def score(model: dict[str, Any], rows: list[dict[str, Any]], topic: str) -> dict[str, Any]:
    known = [(row, label_for(topic, row)) for row in rows]
    known = [(row, label) for row, label in known if label is not None]
    if not known:
        return {"status": "NO_SCORABLE_TEST_LABELS", "test_known": 0}
    confusion: dict[str, Counter[str]] = defaultdict(Counter)
    correct = 0
    for row, truth in known:
        predicted = predict(model, row)
        confusion[truth][predicted] += 1
        correct += predicted == truth
    labels = sorted(set(confusion) | {p for counts in confusion.values() for p in counts})
    f1s = []
    for label in labels:
        tp = confusion[label][label]
        fp = sum(confusion[other][label] for other in labels if other != label)
        fn = sum(confusion[label][other] for other in labels if other != label)
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1s.append(2 * precision * recall / (precision + recall) if precision + recall else 0.0)
    return {
        "status": "SCORED_SYNTHETIC_HOLDOUT",
        "test_known": len(known),
        "accuracy": correct / len(known),
        "macro_f1": sum(f1s) / len(f1s),
        "labels": labels,
        "confusion_matrix": {truth: dict(counts) for truth, counts in confusion.items()},
    }

def estimate_h01_tof_cluster_count(row: dict[str, Any]) -> int | None:
    """Count 4-connected anonymous range clusters in a low-resolution ToF grid."""
    inputs = row.get("inputs", {})
    grid = inputs.get("tof_range_grid_m")
    if inputs.get("tof_sensor_fault") or not isinstance(grid, list) or len(grid) != 4:
        return None
    if any(not isinstance(line, list) or len(line) != 4 for line in grid):
        return None
    active = set()
    for rr, line in enumerate(grid):
        for cc, value in enumerate(line):
            if isinstance(value, (int, float)) and math.isfinite(float(value)) and value > 0:
                active.add((rr, cc))
            elif value is not None:
                return None
    components = 0
    while active:
        components += 1
        pending = [active.pop()]
        while pending:
            rr, cc = pending.pop()
            for neighbor in ((rr - 1, cc), (rr + 1, cc), (rr, cc - 1), (rr, cc + 1)):
                if neighbor in active:
                    active.remove(neighbor)
                    pending.append(neighbor)
    return components


def evaluate_h01_count_proxy(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Evaluate a simple anonymous 4-connected ToF range-grid count baseline."""
    errors = []
    exact = 0
    confusion: dict[str, Counter[str]] = defaultdict(Counter)
    abstained = 0
    for row in rows:
        gt = row.get("ground_truth", {})
        latent = gt.get("simulator_latent_truth_audit_only", {})
        truth = latent.get("occupancy_count")
        if gt.get("status") != "KNOWN" or not isinstance(truth, int):
            abstained += 1
            continue
        estimate = estimate_h01_tof_cluster_count(row)
        if estimate is None:
            abstained += 1
            continue
        errors.append(abs(estimate - truth))
        exact += estimate == truth
        confusion[str(truth)][str(estimate)] += 1
    scored = len(errors)
    return {
        "status": "SYNTHETIC_TOF_GRID_CONNECTED_COMPONENT_COUNT_DIAGNOSTIC_ONLY",
        "counting_method": "4_CONNECTED_COMPONENTS_ON_ANONYMOUS_4X4_RANGE_GRID",
        "scored_records": scored,
        "abstained_records": abstained,
        "coverage": scored / (scored + abstained) if scored + abstained else 0.0,
        "mean_absolute_error_persons": sum(errors) / scored if scored else None,
        "exact_count_accuracy": exact / scored if scored else None,
        "count_confusion_matrix": {truth: dict(counts) for truth, counts in confusion.items()},
        "interpretation": "Synthetic low-resolution ToF-like grid and simulator-only count GT; adjacent occupants may merge and nuisance objects may create false clusters. Not a physical sensor result or independent ground truth.",
    }


def evaluate_m02_scenario_controls(rows: list[dict[str, Any]], model: dict[str, Any]) -> dict[str, Any]:
    """Evaluate predeclared M02 controls separately; never promotes the research gate."""
    expected = {
        "nominal_stable": "stable",
        "road_disturbance_only": "stable",
        "instability": "unstable",
        "sensor_only_fault": "stable",
        "sensor_dropout": "UNKNOWN",
    }
    counts: dict[str, Counter] = {name: Counter() for name in expected}
    for row in rows:
        audit = row.get("ground_truth", {}).get("simulator_latent_truth_audit_only", {})
        mode = audit.get("scenario_mode")
        if mode not in counts:
            continue
        gt = row.get("ground_truth", {})
        if gt.get("status") != "KNOWN":
            counts[mode]["unknown"] += 1
            continue
        truth = label_for("M02", row)
        prediction = predict(model, row)
        counts[mode]["known"] += 1
        counts[mode]["correct"] += int(prediction == truth)
        counts[mode]["false_unstable"] += int(truth == "stable" and prediction == "unstable")
        counts[mode]["true_unstable"] += int(truth == "unstable" and prediction == "unstable")
        counts[mode]["false_stable"] += int(truth == "unstable" and prediction == "stable")
    by_mode = {}
    for mode, count in counts.items():
        known = count["known"]
        row = {
            "expected_truth": expected[mode],
            "known": known,
            "unknown_abstentions": count["unknown"],
            "accuracy": count["correct"] / known if known else None,
        }
        if expected[mode] == "stable":
            row["false_positive_rate"] = count["false_unstable"] / known if known else None
        elif expected[mode] == "unstable":
            row["sensitivity"] = count["true_unstable"] / known if known else None
            row["false_negative_rate"] = count["false_stable"] / known if known else None
        by_mode[mode] = row
    return {
        "status": "SYNTHETIC_CONTROL_DIAGNOSTICS_ONLY_NOT_RESEARCH_GATE_PASS",
        "by_scenario_mode": by_mode,
        "interpretation": "Mode-stratified synthetic control results; not an independent dynamics benchmark or physical validation.",
    }


def run_topic(topic: str, args: argparse.Namespace, out_dir: Path) -> dict[str, Any]:
    rows = generate_topic_records(topic, args.count, args.seed)
    structural = validate_topic_records(rows)
    semantic = validate_semantic_records(rows)
    manifest = build_manifest(rows)
    payload = canonical_jsonl(rows)
    data_path = out_dir / f"{topic}.jsonl"
    data_path.write_bytes(payload)
    (out_dir / f"{topic}.manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    known_count = sum(r["ground_truth"]["status"] == "KNOWN" for r in rows)
    unknown_count = len(rows) - known_count
    result: dict[str, Any] = {
        "topic": topic,
        "product": TOPIC_PRODUCTS[topic],
        "generated": len(rows),
        "known": known_count,
        "unknown": unknown_count,
        "unknown_rate": unknown_count / len(rows),
        "dataset_sha256": hashlib.sha256(payload).hexdigest(),
        "structural_validation": structural,
        "semantic_validation": semantic,
        "training": {"status": "BLOCKED"},
        "holdout": {"status": "NOT_RUN"},
        "evidence_status": "SYNTHETIC_GENERATED_NOT_PHYSICALLY_VALIDATED",
    }
    if structural["status"] != "PASS" or semantic["status"] != "PASS":
        result["training"] = {"status": "BLOCKED_VALIDATION_FAILURE"}
        return result
    if topic in BLOCKED_TRAINING:
        labelled_for_audit = [r for r in rows if label_for(topic, r) is not None]
        result["group_split_audit"] = build_group_split_audit(labelled_for_audit, args.seed)

        # Run a clearly segregated exploratory diagnostic on the existing
        # group-disjoint synthetic split. This is NOT a research-gate waiver:
        # blocked topics remain blocked, and no model/checkpoint is exported.
        diagnostic_split = assign_group_splits(labelled_for_audit, args.seed)
        diagnostic_train = [r for r in labelled_for_audit if diagnostic_split[str(r["record_id"])] == "train"]
        diagnostic_val = [r for r in labelled_for_audit if diagnostic_split[str(r["record_id"])] == "validation"]
        diagnostic_test = [r for r in labelled_for_audit if diagnostic_split[str(r["record_id"])] == "test"]
        train_groups = {grouping_key_for(r)[1] for r in diagnostic_train}
        val_groups = {grouping_key_for(r)[1] for r in diagnostic_val}
        test_groups = {grouping_key_for(r)[1] for r in diagnostic_test}
        diagnostic_disjoint = not (
            (train_groups & val_groups) or (train_groups & test_groups) or (val_groups & test_groups)
        )
        diagnostic_gate = holdout_gate(diagnostic_test, topic)
        diagnostic_model = (
            train_centroid(diagnostic_train, topic, args.seed)
            if diagnostic_disjoint and diagnostic_gate["status"] == "PASS"
            else {"status": "NOT_TRAINED"}
        )
        if diagnostic_model.get("status") == "TRAINED_BASELINE":
            result["exploratory_holdout"] = {
                "status": "SCORED_SYNTHETIC_DIAGNOSTIC_NOT_RESEARCH_GATE_PASS",
                "method": diagnostic_model["method"],
                "validation": score(diagnostic_model, diagnostic_val, topic),
                "test": score(diagnostic_model, diagnostic_test, topic),
                "holdout_gate": diagnostic_gate,
                "split_counts": {
                    "train": len(diagnostic_train),
                    "validation": len(diagnostic_val),
                    "test": len(diagnostic_test),
                },
                "grouping_unit": grouping_key_for(labelled_for_audit[0])[0],
                "unique_group_count": len({grouping_key_for(r)[1] for r in labelled_for_audit}),
                "group_disjoint": diagnostic_disjoint,
                "model_exported": False,
                "interpretation": "Exploratory synthetic diagnostic only. Does not satisfy calibration, negative-control, OOD, independent-review, rights, physical-validation or publication gates.",
            }
        else:
            result["exploratory_holdout"] = {
                "status": "NOT_SCORED",
                "reason": diagnostic_gate.get("status", diagnostic_model.get("status")),
                "holdout_gate": diagnostic_gate,
                "group_disjoint": diagnostic_disjoint,
            }

        if topic == "M02":
            all_record_splits = assign_group_splits(rows, args.seed)
            diagnostic_test_all = [r for r in rows if all_record_splits[str(r["record_id"])] == "test"]
            result["m02_negative_control_diagnostics"] = evaluate_m02_scenario_controls(diagnostic_test_all, diagnostic_model)
        if topic == "H01":
            result["count_proxy_diagnostics"] = evaluate_h01_count_proxy(diagnostic_test)
        if topic == "N02":
            heldout_rows = diagnostic_test
            calibration_rows = diagnostic_train + diagnostic_val
            result["residual_baseline_diagnostics"] = evaluate_n02_residual_baselines(
                heldout_rows, calibration_rows=calibration_rows, target_false_positive_rate=0.05
            )
            result["residual_baseline_diagnostics"]["evaluation_partition"] = "held_out_synthetic_thermal_parameter_groups"
            result["residual_baseline_diagnostics"]["calibration_partition"] = "train_plus_validation_synthetic_thermal_parameter_groups"
            result["residual_baseline_diagnostics"]["heldout_group_count"] = len(test_groups)
            result["controller_counterfactual_diagnostics"] = evaluate_n02_controller_counterfactual(
                heldout_rows, calibration_rows=calibration_rows
            )
            result["controller_policy"] = {
                "status": "PAIRED_SYNTHETIC_COUNTERFACTUAL_SIMULATED_NOT_HARDWARE_VALIDATED",
                "policy": "thermal_protect >=55C or >=25C above ambient: fan 1.0/load 0.50; balanced >=45C or >=18C above ambient: fan 0.75/load 0.75; battery conserve <=20% below 45C: fan 0.35/load 0.80; otherwise fan 0.50/load 1.0",
                "actuation_performed": False,
                "plant_counterfactual_simulated": True,
                "evaluation_partition": "held_out_synthetic_thermal_parameter_groups",
            }
        result["training"] = {"status": "BLOCKED_BY_RESEARCH_GATE", "reason": BLOCKED_TRAINING[topic]}
        return result
    if topic not in TRAINABLE:
        result["training"] = {"status": "NOT_IMPLEMENTED_FOR_TARGET"}
        return result

    labelled = [r for r in rows if label_for(topic, r) is not None]
    split = assign_group_splits(labelled, args.seed)
    train_rows = [r for r in labelled if split[r["record_id"]] == "train"]
    val_rows = [r for r in labelled if split[r["record_id"]] == "validation"]
    test_rows = [r for r in labelled if split[r["record_id"]] == "test"]
    train_groups = {grouping_key_for(r)[1] for r in train_rows}
    val_groups = {grouping_key_for(r)[1] for r in val_rows}
    test_groups = {grouping_key_for(r)[1] for r in test_rows}
    if (train_groups & val_groups) or (train_groups & test_groups) or (val_groups & test_groups):
        result["training"] = {"status": "BLOCKED_GROUP_SPLIT_LEAKAGE"}
        return result
    gate = holdout_gate(test_rows, topic)
    result["holdout_gate"] = gate
    if gate["status"] != "PASS":
        result["training"] = {"status": gate["status"], "reason": "Holdout must contain at least 30 known records and two classes."}
        return result
    model = train_centroid(train_rows, topic, args.seed)
    result["training"] = {k: v for k, v in model.items() if k not in {"feature_keys", "encoder", "centroids"}}
    if model["status"] != "TRAINED_BASELINE":
        return result
    result["holdout"] = {
        "validation": score(model, val_rows, topic),
        "test": score(model, test_rows, topic),
        "split_counts": {"train": len(train_rows), "validation": len(val_rows), "test": len(test_rows)},
        "split_method": "sha256_topic_specific_hierarchical_group_70_15_15",
        "grouping_unit": grouping_key_for(labelled[0])[0] if labelled else "none",
        "unique_group_count": len({grouping_key_for(r)[1] for r in labelled}),
        "warning": ("H01 now has synthetic repeated episode_id and site_device_group_id groups with shared site/device confounders; the group split is synthetic only and does not establish independently sourced site/device OOD or physical validation." if topic == "H01" else "Other current generators still emit one independently sampled scene per record; unique scene splits prevent record overlap only and are not meaningful episode/site/device/route OOD, multi-frame sequence, distribution-shift, or independent physical validation."),
    }
    if topic == "C02":
        result["holdout"]["test"]["geometry_regression"] = evaluate_c02_geometry(test_rows)
        result["holdout"]["validation"]["geometry_regression"] = evaluate_c02_geometry(val_rows)
    model_export = {
        "topic": topic,
        "method": model["method"],
        "seed": model["seed"],
        "feature_keys": model["feature_keys"],
        "encoder": model["encoder"],
        "centroids": model["centroids"],
    }
    (out_dir / f"{topic}.baseline_model.json").write_text(
        json.dumps(model_export, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8"
    )
    return result

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--workers", type=int, default=min(8, os.cpu_count() or 1),
                        help="parallel topic workers (1-12; default capped at 8)")
    parser.add_argument("--out", type=Path, default=Path("artifacts/research-run"))
    args = parser.parse_args()
    if not 100 <= args.count <= 100000:
        parser.error("--count must be between 100 and 100000")
    if not 1 <= args.workers <= len(TOPICS):
        parser.error(f"--workers must be between 1 and {len(TOPICS)}")
    args.out.mkdir(parents=True, exist_ok=True)
    results = {}
    # Each topic writes to distinct filenames, so process-level parallelism is safe.
    # Keep a bounded worker count to avoid oversubscribing free/local CPU resources.
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(run_topic, topic, args, args.out): topic for topic in TOPICS}
        for future in as_completed(futures):
            topic = futures[future]
            try:
                results[topic] = future.result()
            except Exception as exc:
                results[topic] = {"topic": topic, "status": "ERROR",
                                  "error": f"{type(exc).__name__}: {exc}"}
    summary = {
        "run_id": f"pui89-all-topics-{args.seed}-{args.count}",
        "seed": args.seed,
        "requested_records_per_topic": args.count,
        "topic_count": len(TOPICS),
        "results": results,
        "portfolio_warning": "All outputs are synthetic. Baselines are exploratory CPU-only references, not Q1 evidence, physical validation, or product safety evidence.",
    }
    raw = json.dumps(summary, indent=2, sort_keys=True, allow_nan=False) + "\n"
    (args.out / "portfolio_summary.json").write_text(raw, encoding="utf-8")
    print(raw)
    return 0 if all(v.get("structural_validation", {}).get("status") == "PASS" and
                     v.get("semantic_validation", {}).get("status") == "PASS" for v in results.values()) else 2

if __name__ == "__main__":
    raise SystemExit(main())
