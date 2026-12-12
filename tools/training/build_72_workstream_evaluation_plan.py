#!/usr/bin/env python3
"""Build task-specific evaluation plans for the 72 PUI89 product/topic slots."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MATRIX = ROOT / "tools/training/pui89_72_workstream_matrix.json"
OUTPUT = ROOT / "tools/training/pui89_72_evaluation_plan.json"

METRICS = {
  "classification": [
    "macro_f1",
    "balanced_accuracy",
    "per_class_precision_recall",
    "confusion_matrix",
    "calibration_error"
  ],
  "localization_3d": [
    "mean_absolute_xyz_error",
    "median_3d_position_error",
    "pck_at_approved_tolerance",
    "error_by_distance_and_occlusion"
  ],
  "detection_segmentation": [
    "map_at_approved_iou",
    "mean_iou",
    "per_class_precision_recall",
    "false_alarm_rate",
    "privacy_leakage_review"
  ],
  "navigation_state": [
    "macro_f1",
    "balanced_accuracy",
    "transition_confusion_matrix",
    "state_change_detection_latency"
  ],
  "terrain_classification": [
    "macro_f1",
    "per_terrain_recall",
    "confusion_matrix",
    "calibration_error"
  ],
  "temporal_event": [
    "event_f1",
    "event_detection_latency",
    "false_alarms_per_hour",
    "missed_event_rate"
  ],
  "traversability": [
    "per_surface_precision_recall",
    "false_safe_rate",
    "calibration_error",
    "performance_by_slope_and_surface"
  ],
  "temporal_detection_tracking": [
    "map_at_approved_iou",
    "track_idf1_if_tracking_labels_exist",
    "time_to_detection",
    "false_alarm_rate"
  ],
  "evidence_conditioned_risk": [
    "brier_score",
    "expected_calibration_error",
    "auroc_if_class_imbalance_requires",
    "false_reassurance_rate",
    "evidence_abstention_rate"
  ],
  "regression": [
    "mae",
    "rmse",
    "mean_bias",
    "r_squared",
    "error_by_depth_band"
  ],
  "action_conditioned_prediction": [
    "state_prediction_accuracy",
    "ade_if_trajectory_labels_exist",
    "fde_if_trajectory_labels_exist",
    "unsafe_prediction_rate",
    "performance_by_action"
  ]
}

def build(matrix):
    rows = []
    for slot in matrix["workstreams"]:
        task = slot["task_type"]
        if task not in METRICS:
            raise ValueError(f"Missing metric protocol for task type: {task}")
        rows.append({
            "workstream_id": slot["workstream_id"],
            "product_id": slot["product_id"],
            "research_topic_id": slot["research_topic_id"],
            "task_type": task,
            "relationship": slot["relationship"],
            "execution_eligibility": "NATIVE_TOPIC_REQUIRES_DATA_AND_APPROVAL" if slot["relationship"] == "NATIVE" else "HOLD_TRANSFER_ADAPTER_AND_SAFETY_REVIEW",
            "primary_metrics": METRICS[task],
            "metric_thresholds": "NOT_SET_REQUIRES_PRODUCT_REQUIREMENTS_AND_FOUNDER_APPROVAL",
            "dataset_split": ["group_by_source_or_subject_before_sampling", "keep_near_duplicate_frames_in_one_split", "temporal_holdout_for_video_or_sensor_sequences", "freeze_test_set_before_model_selection"],
            "required_reporting": ["sample_count_and_class_distribution", "dataset_hashes_and_license_evidence", "labeler_and_adjudication_protocol", "per_class_metrics_and_confidence_intervals", "failure_cases_and_out_of_distribution_cases", "model_and_code_revision_hashes", "compute_cost_and_hardware"],
            "safety_notes": (["report abstention and false-reassurance separately", "advisory-only; no autonomous control claim"] if task == "evidence_conditioned_risk" else (["depth estimate must not imply riding safety", "report uncertainty and sensor limitations"] if slot["research_topic_id"] == "P11" else [])),
            "status": "PROTOCOL_DEFINED_NOT_EVALUATED"
        })
    if len(rows) != 72:
        raise ValueError(f"Expected 72 slots, got {len(rows)}")
    return {
        "schema_version": "1.0",
        "purpose": "Pre-register task-appropriate evaluation metrics for all 72 product/topic slots. This plan contains no measured results or thresholds.",
        "slot_count": len(rows),
        "metric_definitions": METRICS,
        "global_rules": [
            "Do not report a metric until a frozen test set and approved ground truth exist.",
            "Thresholds must come from product requirements, safety analysis and Founder approval; never invent thresholds.",
            "Report confidence intervals and subgroup/failure-case analysis where sample size permits.",
            "Do not use synthetic smoke-test results as real-world product validation.",
            "Transfer candidates remain blocked until product adapter, label mapping and safety review are approved."
        ],
        "workstreams": rows
    }

def main():
    matrix = json.loads(MATRIX.read_text(encoding="utf-8"))
    result = build(matrix)
    OUTPUT.write_text(json.dumps(result, indent=2) + "\\n", encoding="utf-8")
    print(f"Wrote {len(result['workstreams'])} evaluation protocols to {OUTPUT}")

if __name__ == "__main__":
    main()
