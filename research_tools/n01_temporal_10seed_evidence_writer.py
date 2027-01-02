#!/usr/bin/env python3
"""Write a machine-readable N01 evidence report from the frozen evaluator."""
from __future__ import annotations
import argparse, json, math, statistics
from pathlib import Path
from research_tools import n01_temporal_10seed_eval as evaluator

TCRIT_DF9 = 2.2621571627409915

def aggregate(values):
    values = [float(v) for v in values if v is not None]
    mean = statistics.mean(values)
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    half = TCRIT_DF9 * sd / math.sqrt(len(values)) if len(values) == 10 else None
    ci = None if half is None else [mean - half, mean + half]
    return {"mean": mean, "sample_sd": sd, "seed_count": len(values),
            "seed_level_95pct_t_interval": ci}

getters = {
    "nearest_centroid_accuracy": lambda r: r["nearest_centroid"]["accuracy"],
    "nearest_centroid_macro_f1": lambda r: r["nearest_centroid"]["macro_f1"],
    "gaussian_nb_accuracy": lambda r: r["gaussian_nb"]["accuracy"],
    "gaussian_nb_macro_f1": lambda r: r["gaussian_nb"]["macro_f1"],
    "majority_accuracy": lambda r: r["majority"]["accuracy"],
    "negative_control_mean_accuracy": lambda r: r["negative_control"]["mean_accuracy"],
    "frame_precision": lambda r: r["frame_event_reconstruction"]["precision"],
    "frame_recall": lambda r: r["frame_event_reconstruction"]["recall"],
    "frame_f1": lambda r: r["frame_event_reconstruction"]["frame_f1"],
    "event_sequence_detection_recall": lambda r: r["frame_event_reconstruction"]["event_sequence_detection_recall"],
    "onset_mae_s": lambda r: r["frame_event_reconstruction"]["onset_mae_s"],
    "offset_mae_s": lambda r: r["frame_event_reconstruction"]["offset_mae_s"],
    "stress_noise_0_25": lambda r: r["feature_space_stress"]["0.25"],
    "stress_noise_0_5": lambda r: r["feature_space_stress"]["0.5"],
    "stress_noise_1_0": lambda r: r["feature_space_stress"]["1.0"],
    "stress_global_shift": lambda r: r["feature_space_stress"]["global_shift_plus_1_sd"],
}

results = evaluator.results
negative_passes = sum(r["negative_control"]["status"] == "PASS" for r in results)
report = {
    "schema_version": "pui89.n01.temporal.10seed.evidence.v2",
    "topic": "N01", "evidence_class": "SYNTHETIC_ONLY", "status": "HOLD",
    "scientific_gate": "HOLD", "journal_readiness": "NOT_ESTABLISHED",
    "physical_validation": "NOT_PERFORMED", "real_world_validation": "NOT_PERFORMED",
    "seeds": list(evaluator.SEEDS), "seed_count": len(results),
    "trajectory_count_per_seed": 600,
    "total_trajectories": sum(r["trajectory_count"] for r in results),
    "total_frames": sum(r["frame_count_total"] for r in results),
    "steps_per_trajectory": 120, "sample_period_s": 0.05,
    "negative_control_seed_gates_passed": negative_passes,
    "negative_control_seed_gates_total": len(results),
    "held_out_trajectory_groups_mean": statistics.mean(r["test_group_count"] for r in results),
    "aggregate_metrics_mean_and_sample_sd": {
        name: aggregate([getter(r) for r in results]) for name, getter in getters.items()
    },
    "seed_results": results,
    "limitations": [
        "One deterministic synthetic generator supplies observations and simulator ground truth.",
        "Gaussian Naive Bayes is perfectly accurate in all ten seeds, indicating synthetic shortcut/separability risk.",
        "The deterministic group-level permutation negative-control gate fails in at least one seed.",
        "The 0.25 frame threshold is a synthetic proxy and is not physically calibrated.",
        "No independently implemented simulator, measured luggage data, physical force reference or damage labels.",
        "Feature-space perturbations are not calibrated sensor-fault or real payload-shift experiments."
    ]
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("runs/n01_temporal_10seed_evidence_v2.json"))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print("EVIDENCE_JSON", args.output)
    print("EVIDENCE_STATUS", report["status"], "NEGATIVE_CONTROL", negative_passes, "/", len(results))
