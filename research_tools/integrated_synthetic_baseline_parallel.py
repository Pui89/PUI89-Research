#!/usr/bin/env python3
"""Run leakage-aware classical baseline concurrently across the 12 topics."""
from __future__ import annotations
import argparse, json, os, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from research_tools.integrated_synthetic_baseline import EXPECTED_TOPICS, _load_and_verify, _score_topic

def _worker(task):
    topic, rows = task
    return topic, _score_topic(rows, topic)

def run(dataset_dir, output, workers, authorized):
    if not authorized:
        raise PermissionError("explicit --authorize-synthetic-baseline required")
    started = time.perf_counter()
    manifest, manifest_sha, rows_by_topic = _load_and_verify(dataset_dir)
    results = {}
    with ProcessPoolExecutor(max_workers=min(workers, len(EXPECTED_TOPICS))) as pool:
        futures = {pool.submit(_worker, item): item[0] for item in rows_by_topic.items()}
        for future in as_completed(futures):
            topic, result = future.result()
            results[topic] = result
    results = {topic: results[topic] for topic in sorted(results)}
    blockers = {}
    for topic, result in results.items():
        missing = []
        if topic == "C02":
            if result.get("status") != "COMPLETED_SYNTHETIC_GEOMETRIC_LOCALIZATION_BASELINE_ONLY":
                missing.append("3d_localization_not_evaluable")
            stats = result.get("group_level_statistics", {})
            if stats.get("ci_status") != "ESTIMABLE_CONDITIONALLY":
                missing.append("fewer_than_20_known_test_scenario_groups")
            if not result.get("position_error_m", {}).get("mean") or not result.get("classical_baseline_comparison", {}).get("single_view_median_range_mean_position_error_m"):
                missing.append("3d_position_error_or_classical_geometry_baseline_missing")
            if result.get("uncertainty_evaluation", {}).get("status") != "CALIBRATED_3D_COVERAGE":
                missing.append("3d_uncertainty_calibration_missing")
            if result.get("calibration", {}).get("status") != "VALIDATION_FITTED_MONTE_CARLO_3D_UNCERTAINTY":
                missing.append("validation_fitted_3d_calibration_missing")
            if result.get("negative_control", {}).get("status") != "PASS":
                missing.append("3d_correspondence_negative_control_not_passed")
            if len(result.get("robustness_and_shift", {}).get("results", {})) < 4:
                missing.append("3d_projection_robustness_tests_missing")
            if not result.get("ablation", {}).get("results", {}).get("n_leave_one_view_evaluations"):
                missing.append("3d_camera_view_ablation_missing")
        else:
            if result.get("status") != "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY":
                missing.append("topic_not_evaluable")
            stats = result.get("group_level_statistics", {})
            if stats.get("ci_status") != "ESTIMABLE_CONDITIONALLY":
                missing.append("fewer_than_20_known_test_scenario_groups")
            if not stats.get("accuracy_95pct_bootstrap_ci") or not stats.get("macro_f1_95pct_bootstrap_ci"):
                missing.append("group_bootstrap_confidence_intervals_missing")
            if result.get("calibration", {}).get("status") != "TEMPERATURE_SCALED_ON_VALIDATION":
                missing.append("validation_fitted_calibration_missing")
            if not result.get("confusion_matrix") or not result.get("per_class"):
                missing.append("per_class_or_confusion_evidence_missing")
            if not result.get("classical_baseline_comparison", {}).get("gaussian_naive_bayes"):
                missing.append("classical_baseline_comparison_missing")
            regression_required = {
                "M01": ["scene_water_depth_mm"],
                "M02": ["yaw_residual_rad_s"],
                "N01": ["impact_exposure_index"],
                "N02": ["thermal_model_residual_c"],
                "V01": ["scene_water_depth_mm", "time_to_collision_s", "scene_friction"],
                "V02": ["latent_hazard_score"],
            }.get(topic, [])
            regression_evidence = result.get("regression_evidence", {})
            for task_name in regression_required:
                task = regression_evidence.get(task_name, {})
                if task.get("ci_status") != "ESTIMABLE_CONDITIONALLY" or not task.get("metrics"):
                    missing.append(f"regression_evidence_incomplete:{task_name}")
            if not result.get("ablation", {}).get("results"):
                missing.append("feature_group_ablation_missing")
            if result.get("negative_control", {}).get("status") != "PASS":
                missing.append("negative_control_not_passed")
            if len(result.get("robustness_and_shift", {}).get("results", {})) < 4:
                missing.append("robustness_and_shift_tests_missing")
            if topic == "S01":
                safety = result.get("safety_evidence", {})
                conservative = safety.get("conservative_reference_policy", {})
                if conservative.get("ci_status") != "ESTIMABLE_CONDITIONALLY" or conservative.get("false_safe_rate") is None:
                    missing.append("s01_conservative_false_safe_group_evidence_missing")
                elif conservative.get("false_safe_rate") > 0.05:
                    missing.append("s01_conservative_false_safe_rate_above_5pct")
            if topic == "S02":
                source = result.get("source_separation_evidence", {})
                if source.get("status") != "COMPLETED_SYNTHETIC_PHYSICS_GUIDED_SOURCE_SEPARATION":
                    missing.append("physics_guided_source_separation_missing")
                component_metrics = source.get("component_metrics", {})
                component_ci = source.get("component_group_bootstrap_ci", {})
                for component in ("gait", "terrain", "robot"):
                    if component not in component_metrics or component_metrics[component].get("scenario_group_count", 0) < 20:
                        missing.append(f"s02_{component}_component_group_evidence_missing")
                    if not component_ci.get(component):
                        missing.append(f"s02_{component}_component_confidence_interval_missing")
                if source.get("negative_control", {}).get("status") != "PASS":
                    missing.append("s02_source_separation_negative_control_not_passed")
                if len(source.get("robustness_and_shift", {}).get("results", {})) < 2:
                    missing.append("s02_source_separation_robustness_missing")
        if missing:
            blockers[topic] = missing
    metrics_gate = {
        "status": "PASS_SYNTHETIC_METRICS_COMPLETE" if not blockers else "HOLD_SYNTHETIC_METRICS_INCOMPLETE",
        "topics_expected": len(EXPECTED_TOPICS),
        "topics_evaluated": sum(r.get("status") in {
            "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY",
            "COMPLETED_SYNTHETIC_GEOMETRIC_LOCALIZATION_BASELINE_ONLY"
        } for r in results.values()),
        "topics_with_complete_metrics": len(results) - len(blockers),
        "minimum_known_test_scenario_groups": 20,
        "blockers_by_topic": blockers,
        "scope": "Synthetic simulator evaluation only; not external validation, novelty clearance, or Q1 readiness."
    }
    report = {
        "schema_version": "1.0", "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": metrics_gate["status"],
        "scientific_metrics_gate": metrics_gate,
        "evidence_class": "SYNTHETIC_ONLY", "physical_validated": False,
        "model": "topic_specific_classical_and_geometry_baselines", "execution": "parallel_per_topic",
        "workers": min(workers, len(EXPECTED_TOPICS)), "manifest_sha256": manifest_sha,
        "dataset_seed": manifest.get("seed"), "dataset_record_count": manifest.get("total_records"),
        "topic_count": len(results), "topics": results,
        "limitations": [
            "Classical ML only; no deep-learning weights or checkpoint.",
            "A complete synthetic metrics gate does not establish novelty, external validation, ablation, robustness, OOD or negative-control completion.",
            "Synthetic-label agreement is not real-world accuracy or simulator-fidelity evidence.",
            "UNKNOWN labels remain excluded from supervised scoring and coverage is reported.",
            "No physical validation, safety evidence, novelty clearance or Q1 readiness."],
        "duration_seconds": round(time.perf_counter() - started, 6)}
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dataset-dir", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--workers", type=int, default=min(12, os.cpu_count() or 1))
    p.add_argument("--authorize-synthetic-baseline", action="store_true")
    a = p.parse_args()
    if a.workers < 1:
        p.error("--workers must be >=1")
    try:
        r = run(a.dataset_dir, a.output, a.workers, a.authorize_synthetic_baseline)
    except (OSError, ValueError, KeyError, PermissionError) as exc:
        print(json.dumps({"status": "HOLD", "error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps({"status": r["status"], "topic_count": r["topic_count"],
        "workers": r["workers"], "output": str(a.output),
        "evidence_class": r["evidence_class"]}, indent=2))
    return 0 if r["scientific_metrics_gate"]["status"] == "PASS_SYNTHETIC_METRICS_COMPLETE" else 1

if __name__ == "__main__":
    raise SystemExit(main())