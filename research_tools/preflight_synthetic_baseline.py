#!/usr/bin/env python3
"""Fail-closed preflight for PUI89 structured synthetic datasets; never trains."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

EXPECTED_TARGETS = {
    "C01": "external_appearance_group",
    "C02": "3d_harvest_target_localization",
    "S01": "robot_specific_traversability",
    "S02": "terrain_induced_vs_robot_originated_vibration_source_attribution",
    "H01": "identity_free_occupancy_state",
    "H02": "multimodal_home_hazard_evidence_state",
    "N01": "luggage_handling_event_reconstruction",
    "N02": "cooling_degradation_and_energy_aware_control",
    "V01": "temporal_road_hazard_state",
    "V02": "asynchronous_multimodal_vehicle_risk_evidence",
    "M01": "rider_view_flood_hazard_assessment",
    "M02": "two_wheel_stability_anomaly_under_sensor_faults",
}


def preflight(root: Path) -> dict:
    problems = []
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        return {"status": "FAIL", "problems": ["manifest_missing"],
                "training_authorized": False, "training_performed": False}
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        return {"status": "FAIL", "problems": ["manifest_not_object"],
                "training_authorized": False, "training_performed": False}
    topics = manifest.get("topics")
    if not isinstance(topics, dict) or set(topics) != set(EXPECTED_TARGETS):
        problems.append("canonical_12_topic_manifest_mismatch")
        topics = topics if isinstance(topics, dict) else {}

    audited = 0
    for topic, target in EXPECTED_TARGETS.items():
        meta = topics.get(topic)
        if not isinstance(meta, dict):
            problems.append(f"{topic}:manifest_entry_missing")
            continue
        relative = meta.get("path")
        if not isinstance(relative, str) or relative != f"{topic}.jsonl":
            problems.append(f"{topic}:unsafe_or_unexpected_path")
            continue
        root_resolved = root.resolve()
        path = root / relative
        try:
            resolved_path = path.resolve(strict=True)
        except OSError:
            problems.append(f"{topic}:dataset_file_missing")
            continue
        if resolved_path.parent != root_resolved or not resolved_path.is_file():
            problems.append(f"{topic}:path_escapes_dataset_directory")
            continue
        path = resolved_path
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != meta.get("sha256_jsonl"):
            problems.append(f"{topic}:sha256_mismatch")
            continue
        try:
            rows = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
        except (UnicodeDecodeError, json.JSONDecodeError):
            problems.append(f"{topic}:invalid_jsonl")
            continue
        audited += len(rows)
        if len(rows) != meta.get("record_count"):
            problems.append(f"{topic}:record_count_mismatch")
        groups = defaultdict(set)
        split_names = set()
        for index, row in enumerate(rows):
            if not isinstance(row, dict):
                problems.append(f"{topic}:row_{index}_not_object")
                continue
            if row.get("topic_code") != topic:
                problems.append(f"{topic}:row_{index}_topic_code_mismatch")
            if row.get("data_class") != "SYNTHETIC":
                problems.append(f"{topic}:row_{index}_not_synthetic")
            gt = row.get("ground_truth")
            if not isinstance(gt, dict):
                problems.append(f"{topic}:row_{index}_ground_truth_not_object")
            else:
                if gt.get("target") != target:
                    problems.append(f"{topic}:row_{index}_ground_truth_target_mismatch")
                if gt.get("status") == "UNKNOWN" and gt.get("value") is not None:
                    problems.append(f"{topic}:row_{index}_unknown_value_not_null")
                elif gt.get("status") == "KNOWN" and (gt.get("value") is None or not gt.get("source")):
                    problems.append(f"{topic}:row_{index}_known_ground_truth_incomplete")
                elif gt.get("status") not in {"KNOWN", "UNKNOWN"}:
                    problems.append(f"{topic}:row_{index}_invalid_ground_truth_status")
                forbidden_flags = (
                    "human_annotation", "manual_label_correction", "pseudo_label",
                    "ai_prediction_used_as_ground_truth",
                )
                if any(gt.get(flag) is not False for flag in forbidden_flags):
                    problems.append(f"{topic}:row_{index}_forbidden_label_source")
            split = row.get("split")
            if split not in {"train", "validation", "test"}:
                problems.append(f"{topic}:row_{index}_invalid_split")
            else:
                split_names.add(split)
            sequence_id = row.get("sequence_id")
            if not isinstance(sequence_id, str) or not sequence_id:
                problems.append(f"{topic}:row_{index}_sequence_id_missing")
            else:
                groups[sequence_id].add(split)
        if split_names != {"train", "validation", "test"}:
            problems.append(f"{topic}:required_split_missing")
        if any(len(values) != 1 for values in groups.values()):
            problems.append(f"{topic}:scenario_group_split_leakage")

    if manifest.get("training_authorized") is not False:
        problems.append("manifest_training_gate_must_remain_false_during_preflight")
    label_policy = manifest.get("label_policy")
    required_policy = {
        "human_annotation": False,
        "manual_label_correction": False,
        "ai_pseudo_labels": False,
        "unsupported_ground_truth": "UNKNOWN",
    }
    if not isinstance(label_policy, dict) or any(
        label_policy.get(key) != value for key, value in required_policy.items()
    ):
        problems.append("manifest_label_policy_mismatch")

    return {
        "status": "FAIL" if problems else "HOLD_TRAINING_NOT_AUTHORIZED",
        "topics_expected": len(EXPECTED_TARGETS),
        "topics_in_manifest": len(topics),
        "records_audited": audited,
        "problems": problems,
        "training_authorized": False,
        "training_performed": False,
        "scope": "Schema, manifest/hash, deterministic GT policy and split preflight only; no model fit or performance claim.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        report = preflight(args.dataset_dir)
    except (OSError, json.JSONDecodeError, TypeError) as exc:
        report = {"status": "FAIL", "problems": [str(exc)],
                  "training_authorized": False, "training_performed": False}
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 1 if report["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main)
