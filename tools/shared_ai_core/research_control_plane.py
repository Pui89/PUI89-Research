"""PUI89 research control plane: topic profiles, dataset admission and evidence ledger.

Standard-library only. This module never downloads data, starts training, deploys models,
or authorizes physical actions. A PASS means only that supplied metadata passed checks.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any, Mapping

from tools.shared_ai_core.shared_runtime import PRODUCTS, TOPICS, portfolio_matrix

SCHEMA_VERSION = 1
STATUS_ORDER = (
    "PROPOSED", "DISCOVERED", "SCREENED", "RIGHTS_APPROVED",
    "IMPLEMENTED", "TRAINED", "TESTED", "VALIDATED",
)
HEX64 = re.compile(r"^[0-9a-f]{64}$")

# Each topic gets its own automatic-GT source and evaluation focus.
# These are research specifications, not claims that the methods have been run.
TOPIC_PROFILES: dict[str, dict[str, Any]] = {
    "C01": {"ground_truth": "generator_appearance_parameters_and_versioned_deterministic_rules", "modalities": ["RGB", "temporal"], "split_unit": "generated_object_or_sequence", "metrics": ["macro_f1", "per_class_recall", "temporal_flip_rate", "calibration_error", "coverage"], "unknown_cases": "ambiguous appearance boundaries remain UNKNOWN"},
    "C02": {"ground_truth": "known_3d_object_geometry_camera_parameters_and_projection", "modalities": ["RGB", "depth", "camera_geometry"], "split_unit": "scene_and_object_instance", "metrics": ["detection_ap", "3d_localization_error", "range_error", "uncertainty_calibration", "coverage"], "unknown_cases": "occluded or unobservable target geometry remains UNKNOWN"},
    "S01": {"ground_truth": "terrain_mesh_geometry_simulator_contact_state_and_physics", "modalities": ["RGB", "depth", "LiDAR", "IMU"], "split_unit": "terrain_layout_and_simulator_episode", "metrics": ["traversability_macro_f1", "slope_error", "risk_calibration", "OOD_detection", "abstention"], "unknown_cases": "unobserved terrain or unsupported contact state remains UNKNOWN"},
    "S02": {"ground_truth": "simulator_joint_state_contact_forces_and_deterministic_stability_constraints", "modalities": ["joint_state", "IMU", "force", "simulator_state"], "split_unit": "robot_configuration_and_episode", "metrics": ["event_recall", "false_alarm_rate", "warning_lead_time", "calibration", "safe_hold_rate"], "unknown_cases": "unmeasured contact or ambiguous recovery state remains UNKNOWN"},
    "H01": {"ground_truth": "synthetic_scene_geometry_privacy_masks_and_identity_free_zone_rules", "modalities": ["RGB", "depth", "privacy_mask"], "split_unit": "room_layout_and_scene_seed", "metrics": ["privacy_leakage_rate", "mask_iou", "utility_retention", "false_alarm_rate"], "unknown_cases": "identity or sensitive attribute is never inferred; unsupported region remains UNKNOWN"},
    "H02": {"ground_truth": "simulator_map_geometry_obstacle_state_and_kinematic_reachability", "modalities": ["RGB", "depth", "LiDAR", "odometry"], "split_unit": "map_layout_and_navigation_episode", "metrics": ["collision_rate_in_simulation", "path_efficiency", "safe_hold_precision", "localization_error", "OOD_detection"], "unknown_cases": "blocked or unobserved path segment remains UNKNOWN"},
    "N01": {"ground_truth": "simulator_wheel_terrain_parameters_contact_forces_and_motion_state", "modalities": ["RGB", "depth", "wheel_encoder", "IMU", "force"], "split_unit": "terrain_surface_and_load_condition", "metrics": ["slip_estimation_error", "traction_prediction_error", "mobility_success_in_simulation", "calibration"], "unknown_cases": "unknown surface parameters remain UNKNOWN"},
    "N02": {"ground_truth": "terrain_geometry_simulator_state_and_deterministic_mobility_failure_events", "modalities": ["RGB", "depth", "LiDAR", "wheel_encoder", "IMU"], "split_unit": "terrain_route_and_episode", "metrics": ["failure_event_recall", "false_alarm_rate", "risk_coverage", "OOD_detection"], "unknown_cases": "unobserved route or uncertain failure cause remains UNKNOWN"},
    "V01": {"ground_truth": "simulator_world_state_road_geometry_actor_trajectories_and_hazard_rules", "modalities": ["RGB", "depth", "radar_if_available", "vehicle_state", "temporal"], "split_unit": "route_scene_weather_and_episode", "metrics": ["hazard_recall", "time_to_warning", "trajectory_error", "calibration", "OOD_detection"], "unknown_cases": "occluded actor intent and unsupported hazard class remain UNKNOWN"},
    "V02": {"ground_truth": "counterfactual_simulator_events_and_rule_based_hazard_evidence", "modalities": ["RGB", "depth", "vehicle_state", "temporal", "evidence_record"], "split_unit": "scenario_family_and_counterfactual_group", "metrics": ["challenge_detection_rate", "unsupported_warning_rate", "evidence_completeness", "selective_risk"], "unknown_cases": "insufficient evidence must produce abstention, not a guessed warning"},
    "M01": {"ground_truth": "synthetic_water_surface_geometry_depth_sensor_state_and_rider_risk_rules", "modalities": ["RGB", "depth", "IMU", "vehicle_state"], "split_unit": "water_profile_road_geometry_and_episode", "metrics": ["water_depth_mae", "hazard_recall", "risk_calibration", "false_alarm_rate"], "unknown_cases": "depth beyond sensor observability remains UNKNOWN"},
    "M02": {"ground_truth": "two_wheel_vehicle_dynamics_simulator_state_and_action_conditioned_physics", "modalities": ["vehicle_state", "IMU", "wheel_speed", "road_geometry", "temporal"], "split_unit": "vehicle_dynamics_parameters_and_episode", "metrics": ["state_prediction_error", "stability_constraint_violations_in_simulation", "calibration", "OOD_detection"], "unknown_cases": "unmodeled dynamics and unsupported actions remain UNKNOWN"},
}

def portfolio_audit() -> dict[str, Any]:
    matrix = portfolio_matrix()
    return {
        "status": "AUDIT_REPORT_ONLY",
        "product_count": len(PRODUCTS),
        "topic_count": len(TOPICS),
        "workstream_count": len(PRODUCTS) * len(TOPICS),
        "topic_profiles_complete": set(TOPIC_PROFILES) == set(TOPICS),
        "topics": [
            {"topic_id": topic_id, "title": TOPICS[topic_id][1], **TOPIC_PROFILES[topic_id],
             "implementation_status": "SPECIFIED_NOT_EXECUTED"}
            for topic_id in TOPICS
        ],
        "policy": {
            "human_annotation": False,
            "pseudo_labels": False,
            "model_predictions_as_ground_truth": False,
            "unknown_label": "UNKNOWN",
            "china_origin_datasets_allowed_only_if_file_level_rights_pass": True,
            "china_controlled_models_hardware_cloud_and_platform_dependencies_excluded": True,
            "training_authorized": False,
        },
        "matrix_workstream_count": matrix["workstream_count"],
    }

def validate_dataset_manifest(manifest: Mapping[str, Any], dataset_root: Path | None = None) -> dict[str, Any]:
    """Check file-level metadata and optional local hashes. Never grants training approval."""
    errors: list[str] = []
    required_text = ("dataset_id", "source_name", "source_url", "data_origin", "asset_type")
    for key in required_text:
        if not isinstance(manifest.get(key), str) or not manifest[key].strip():
            errors.append(f"missing_or_invalid:{key}")
    if manifest.get("schema_version") != SCHEMA_VERSION:
        errors.append("unsupported_schema_version")
    if manifest.get("asset_type") not in {"dataset", "images", "videos", "raw_sensor_data"}:
        errors.append("asset_type_not_admissible_for_dataset_gate")
    rights = manifest.get("rights", {})
    for key in ("commercial_use", "ai_training"):
        if not isinstance(rights, Mapping) or rights.get(key) is not True:
            errors.append(f"file_level_rights_not_approved:{key}")
    if not isinstance(rights, Mapping) or not rights.get("license_identifier"):
        errors.append("license_identifier_missing")
    if manifest.get("privacy_review") != "APPROVED":
        errors.append("privacy_review_not_approved")
    if manifest.get("provenance_review") != "APPROVED":
        errors.append("provenance_review_not_approved")
    if manifest.get("origin_control_review") != "APPROVED":
        errors.append("origin_control_review_not_approved")
    files = manifest.get("files")
    if not isinstance(files, list) or not files:
        errors.append("file_inventory_missing")
        files = []
    checked_files = 0
    for i, item in enumerate(files):
        if not isinstance(item, Mapping):
            errors.append(f"file_{i}:invalid_record")
            continue
        rel = item.get("path")
        digest = item.get("sha256")
        if not isinstance(rel, str) or not rel.strip():
            errors.append(f"file_{i}:path_missing")
        if not isinstance(digest, str) or not HEX64.fullmatch(digest):
            errors.append(f"file_{i}:sha256_invalid")
        if not isinstance(item.get("size_bytes"), int) or item.get("size_bytes", -1) < 0:
            errors.append(f"file_{i}:size_bytes_invalid")
        if dataset_root is not None and isinstance(rel, str) and isinstance(digest, str) and HEX64.fullmatch(digest):
            candidate = (dataset_root / rel).resolve()
            root = dataset_root.resolve()
            if root not in candidate.parents and candidate != root:
                errors.append(f"file_{i}:path_traversal")
            elif not candidate.is_file():
                errors.append(f"file_{i}:local_file_missing")
            else:
                actual = hashlib.sha256(candidate.read_bytes()).hexdigest()
                if actual != digest:
                    errors.append(f"file_{i}:sha256_mismatch")
                else:
                    checked_files += 1
    return {
        "status": "PASS_METADATA_ONLY" if not errors else "BLOCKED",
        "errors": errors,
        "file_records": len(files),
        "local_hashes_verified": checked_files,
        "data_origin": manifest.get("data_origin"),
        "training_authorized": False,
        "note": "A metadata PASS is not legal advice or training authorization; verify rights at file level and retain source evidence.",
    }

def _canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def append_evidence_event(ledger_path: Path, *, topic_id: str, status: str,
                          evidence: Mapping[str, Any], note: str = "") -> dict[str, Any]:
    """Append a hash-chained status event; progression must be sequential and evidenced."""
    if topic_id not in TOPICS:
        raise ValueError("unknown_topic_id")
    if status not in STATUS_ORDER:
        raise ValueError("unknown_status")
    if not isinstance(evidence, Mapping):
        raise ValueError("evidence_must_be_object")
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    events = read_evidence_ledger(ledger_path)["events"] if ledger_path.exists() else []
    topic_events = [e for e in events if e["topic_id"] == topic_id]
    expected_index = len(topic_events)
    current_index = STATUS_ORDER.index(status)
    if current_index != expected_index:
        raise ValueError("status_must_advance_one_step_without_skipping")
    required = {
        "PROPOSED": [],
        "DISCOVERED": ["source_reference"],
        "SCREENED": ["screening_record"],
        "RIGHTS_APPROVED": ["file_level_rights_record", "privacy_record", "origin_control_record"],
        "IMPLEMENTED": ["commit_or_artifact_sha"],
        "TRAINED": ["checkpoint_sha256", "training_log"],
        "TESTED": ["test_command", "test_log"],
        "VALIDATED": ["independent_validation_report"],
    }[status]
    missing = [key for key in required if not evidence.get(key)]
    if missing:
        raise ValueError("missing_evidence:" + ",".join(missing))
    previous_hash = events[-1]["event_hash"] if events else "GENESIS"
    event = {
        "sequence": len(events) + 1, "topic_id": topic_id, "status": status,
        "evidence": dict(evidence), "note": note, "previous_hash": previous_hash,
    }
    event["event_hash"] = hashlib.sha256(_canonical(event)).hexdigest()
    with ledger_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
    return event

def read_evidence_ledger(ledger_path: Path) -> dict[str, Any]:
    events: list[dict[str, Any]] = []
    errors: list[str] = []
    previous = "GENESIS"
    if not ledger_path.exists():
        return {"status": "EMPTY", "events": [], "errors": []}
    for line_no, line in enumerate(ledger_path.read_text(encoding="utf-8").splitlines(), 1):
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            errors.append(f"line_{line_no}:invalid_json")
            continue
        supplied_hash = event.pop("event_hash", None)
        expected_hash = hashlib.sha256(_canonical(event)).hexdigest()
        if supplied_hash != expected_hash:
            errors.append(f"line_{line_no}:event_hash_mismatch")
        if event.get("previous_hash") != previous:
            errors.append(f"line_{line_no}:hash_chain_break")
        event["event_hash"] = supplied_hash
        previous = supplied_hash or "INVALID"
        events.append(event)
    return {"status": "PASS" if not errors else "FAIL", "events": events, "errors": errors}

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="PUI89 Shared AI Core control-plane audit")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("audit", help="print portfolio and topic-profile audit")
    manifest_parser = sub.add_parser("admit-manifest", help="check a dataset manifest; never authorizes training")
    manifest_parser.add_argument("--manifest", required=True, type=Path)
    manifest_parser.add_argument("--dataset-root", type=Path)
    ledger_parser = sub.add_parser("verify-ledger", help="verify an evidence ledger hash chain")
    ledger_parser.add_argument("--ledger", required=True, type=Path)
    args = parser.parse_args(argv)
    if args.command == "audit":
        result = portfolio_audit()
    elif args.command == "admit-manifest":
        try:
            manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(json.dumps({"status": "BLOCKED", "errors": [str(exc)]}, indent=2))
            return 2
        result = validate_dataset_manifest(manifest, args.dataset_root)
    else:
        result = read_evidence_ledger(args.ledger)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] in {"AUDIT_REPORT_ONLY", "PASS", "PASS_METADATA_ONLY", "EMPTY"} else 2

if __name__ == "__main__":
    raise SystemExit(main())
