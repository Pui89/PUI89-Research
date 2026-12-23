#!/usr/bin/env python3
"""Deterministic CPU-only topic-specific simulators for C02 stereo geometry and N02 thermal control.

Outputs synthetic simulator evidence only. It does not validate cameras, thermal hardware,
battery safety, field performance, or product readiness.
"""
from __future__ import annotations
import argparse
import json
import math
import random
import statistics
from pathlib import Path

def _mean(values):
    return statistics.mean(values) if values else None

def _percentile(values, q):
    if not values:
        return None
    ordered = sorted(values)
    index = (len(ordered) - 1) * q
    lo, hi = math.floor(index), math.ceil(index)
    return ordered[lo] if lo == hi else ordered[lo] * (hi-index) + ordered[hi] * (index-lo)

def simulate_c02(samples: int, seed: int) -> dict:
    """Rectified stereo pinhole reconstruction with known calibration and pixel noise."""
    rng = random.Random(seed)
    focal_px, baseline_m, pixel_sigma = 820.0, 0.24, 0.6
    errors_3d, errors_z, reprojection, successes = [], [], [], 0
    skipped_occlusion = 0
    for _ in range(samples):
        x, y, z = rng.uniform(-1.2, 1.2), rng.uniform(-0.8, 0.8), rng.uniform(1.5, 8.0)
        visible_left = rng.random() > 0.12
        visible_right = rng.random() > 0.12
        if not (visible_left and visible_right):
            skipped_occlusion += 1
            continue
        # Cameras are at +/- baseline/2, looking along +Z; no toe-in or distortion.
        u_l = focal_px * (x + baseline_m / 2) / z + rng.gauss(0, pixel_sigma)
        u_r = focal_px * (x - baseline_m / 2) / z + rng.gauss(0, pixel_sigma)
        v_l = focal_px * y / z + rng.gauss(0, pixel_sigma)
        v_r = focal_px * y / z + rng.gauss(0, pixel_sigma)
        disparity = u_l - u_r
        if disparity <= 1e-6:
            continue
        z_hat = focal_px * baseline_m / disparity
        x_hat = ((u_l + u_r) / 2) * z_hat / focal_px
        y_hat = ((v_l + v_r) / 2) * z_hat / focal_px
        e3 = math.sqrt((x_hat-x)**2 + (y_hat-y)**2 + (z_hat-z)**2)
        ez = abs(z_hat-z)
        # Reproject estimate to both camera image planes.
        ul_hat = focal_px * (x_hat + baseline_m/2) / z_hat
        ur_hat = focal_px * (x_hat - baseline_m/2) / z_hat
        vl_hat = focal_px * y_hat / z_hat
        vr_hat = vl_hat
        er = math.sqrt(((ul_hat-u_l)**2 + (ur_hat-u_r)**2 +
                        (vl_hat-v_l)**2 + (vr_hat-v_r)**2) / 4)
        errors_3d.append(e3); errors_z.append(ez); reprojection.append(er)
        successes += e3 <= 0.05
    n = len(errors_3d)
    return {
        "topic": "C02",
        "status": "SIMULATED_STEREO_METRICS",
        "samples_requested": samples,
        "valid_two_view_samples": n,
        "unknown_due_to_occlusion": skipped_occlusion,
        "camera_model": "rectified_pinhole_two_view",
        "focal_px": focal_px, "baseline_m": baseline_m,
        "pixel_noise_sigma_px": pixel_sigma,
        "mean_3d_center_error_m": _mean(errors_3d),
        "median_3d_center_error_m": _percentile(errors_3d, 0.5),
        "p95_3d_center_error_m": _percentile(errors_3d, 0.95),
        "mean_range_absolute_error_m": _mean(errors_z),
        "mean_reprojection_error_px": _mean(reprojection),
        "success_within_5cm": successes / n if n else None,
        "limitations": [
            "Ideal rectified pinhole cameras; calibration is exact.",
            "No lens distortion, rolling shutter, motion blur, foliage geometry, specular surfaces or correspondence failures.",
            "Occlusion is a Bernoulli visibility gate, not rendered occluder geometry.",
            "This is a geometry simulator baseline, not a learned image model or orchard validation."
        ]
    }

def _thermal_episode(rng, degraded: bool, controller: str, steps: int = 900, dt: float = 1.0):
    """Lumped thermal RC model. All coefficients are explicit synthetic assumptions."""
    ambient = rng.uniform(22.0, 34.0)
    capacity_j_per_c = 900.0
    resistance_c_per_w = 0.85 if degraded else 0.42
    fan_gain_w_per_c = 1.8
    temperature = ambient + rng.uniform(2.0, 5.0)
    fan_energy_wh = 0.0
    temperatures, residuals, loads = [], [], []
    nominal_resistance = 0.42
    for k in range(steps):
        # Bounded compute workload with reproducible slow/fast variation.
        load = 8.0 + 5.0 * (0.5 + 0.5 * math.sin(k / 73.0)) + rng.uniform(-1.0, 1.0)
        if controller == "fixed":
            fan = 0.65
        else:
            # Temperature feedback only; controller has no access to degradation label.
            fan = min(1.0, max(0.15, 0.25 + 0.045 * max(0.0, temperature - 42.0)
                               + 0.018 * max(0.0, load - 8.0)))
        conductance = 1.0 / resistance_c_per_w + fan_gain_w_per_c * fan
        derivative = (load - conductance * (temperature - ambient)) / capacity_j_per_c
        temperature += derivative * dt
        sensor_temperature = temperature + rng.gauss(0.0, 0.12)
        # One-step healthy-model residual from the observed temperature change.
        predicted_rate = (load - (1.0/nominal_resistance + fan_gain_w_per_c*fan)
                          * (temperatures[-1] - ambient)) / capacity_j_per_c if temperatures else derivative
        observed_rate = (sensor_temperature - temperatures[-1]) / dt if temperatures else derivative
        residuals.append(observed_rate - predicted_rate)
        temperatures.append(sensor_temperature); loads.append(load)
        fan_energy_wh += (4.0 * fan**3) * dt / 3600.0
    return {
        "degraded_truth": degraded,
        "controller": controller,
        "ambient_c": ambient,
        "peak_temperature_c": max(temperatures),
        "mean_temperature_c": _mean(temperatures),
        "fan_energy_wh": fan_energy_wh,
        "residual_series": residuals,
        "temperature_series": temperatures,
        "load_series": loads,
    }

def simulate_n02(samples: int, seed: int) -> dict:
    """Independent synthetic calibration/test episodes plus paired controller comparison."""
    per_class_per_split = max(25, samples // 4)
    def make_set(set_seed):
        local_rng = random.Random(set_seed)
        episodes = []
        for degraded in (False, True):
            for _ in range(per_class_per_split):
                episodes.append(_thermal_episode(local_rng, degraded, "feedback"))
        return episodes
    validation = make_set(seed)
    test = make_set(seed + 1)

    val_scores = [abs(_mean(ep["residual_series"][-180:])) for ep in validation]
    val_truth = [ep["degraded_truth"] for ep in validation]
    candidates = sorted(set(val_scores))
    best = None
    for threshold in candidates:
        tp = sum(s >= threshold and y for s, y in zip(val_scores, val_truth))
        fp = sum(s >= threshold and not y for s, y in zip(val_scores, val_truth))
        fn = sum(s < threshold and y for s, y in zip(val_scores, val_truth))
        precision = tp / (tp+fp) if tp+fp else 0.0
        recall = tp / (tp+fn) if tp+fn else 0.0
        f1 = 2*precision*recall/(precision+recall) if precision+recall else 0.0
        if best is None or f1 > best[0]:
            best = (f1, threshold, precision, recall)
    threshold = best[1] if best else 0.0

    test_scores = [abs(_mean(ep["residual_series"][-180:])) for ep in test]
    test_truth = [ep["degraded_truth"] for ep in test]
    tp = sum(s >= threshold and y for s, y in zip(test_scores, test_truth))
    fp = sum(s >= threshold and not y for s, y in zip(test_scores, test_truth))
    fn = sum(s < threshold and y for s, y in zip(test_scores, test_truth))
    tn = sum(s < threshold and not y for s, y in zip(test_scores, test_truth))
    precision = tp / (tp+fp) if tp+fp else 0.0
    recall = tp / (tp+fn) if tp+fn else 0.0
    f1_test = 2*precision*recall/(precision+recall) if precision+recall else 0.0
    # Controller comparison uses a third independent random stream and paired episodes.
    paired = []
    pair_index = 0
    for degraded in (False, True):
        for _ in range(per_class_per_split):
            # Identical RNG seed means the fixed and feedback controllers receive
            # the same ambient/load/noise sequence for this paired episode.
            pair_seed = seed + 2 + pair_index
            fixed = _thermal_episode(random.Random(pair_seed), degraded, "fixed")
            feedback = _thermal_episode(random.Random(pair_seed), degraded, "feedback")
            paired.append((degraded, fixed, feedback))
            pair_index += 1
    fixed_energy = [a["fan_energy_wh"] for _, a, _ in paired]
    feedback_energy = [b["fan_energy_wh"] for _, _, b in paired]
    fixed_peak = [a["peak_temperature_c"] for _, a, _ in paired]
    feedback_peak = [b["peak_temperature_c"] for _, _, b in paired]
    return {
        "topic": "N02",
        "status": "SIMULATED_DYNAMIC_THERMAL_DIAGNOSIS_AND_CONTROL",
        "validation_episodes": len(validation),
        "independent_test_episodes": len(test),
        "time_step_s": 1.0,
        "steps_per_episode": 900,
        "thermal_model": "lumped_RC_with_fan_dependent_conductance",
        "diagnostic": {
            "method": "healthy_model_one_step_residual_mean_abs_last_180s",
            "threshold_selected_on_validation": threshold,
            "validation_f1": best[0] if best else None,
            "test_confusion": {"tp": tp, "fp": fp, "fn": fn, "tn": tn},
            "test_precision": precision,
            "test_recall": recall,
            "test_f1": f1_test,
            "warning": "Independent synthetic episodes only; performance depends on assumed RC parameters and noise."
        },
        "controller_comparison": {
            "fixed_fan_energy_mean_wh": _mean(fixed_energy),
            "feedback_fan_energy_mean_wh": _mean(feedback_energy),
            "fixed_peak_temperature_mean_c": _mean(fixed_peak),
            "feedback_peak_temperature_mean_c": _mean(feedback_peak),
            "paired_episode_count": len(paired),
            "controller": "temperature/load feedback; does not use degradation truth"
        },
        "limitations": [
            "Synthetic lumped RC coefficients and fan power law are assumptions, not measured hardware parameters.",
            "No battery model, fan curve identification, sensor ageing, airflow CFD or actuator constraints.",
            "Diagnostic threshold is selected on a separate synthetic validation split and scored on an independent synthetic test split.",
            "Controller is a simple feedback baseline, not a certified thermal safety controller.",
            "No physical luggage prototype or product safety validation is represented."
        ]
    }

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=2000,
                        help="C02 points per seed; N02 validation and test each use this many total episodes")
    parser.add_argument("--seeds", type=int, nargs="+",
                        default=[8901, 18901, 28901, 38901, 48901])
    parser.add_argument("--output", type=Path,
                        default=Path("reports/benchmarks/pui89_c02_n02_physics_benchmarks.json"))
    args = parser.parse_args(argv)
    if args.samples < 100:
        parser.error("--samples must be at least 100")
    if not args.seeds or len(set(args.seeds)) != len(args.seeds):
        parser.error("provide at least one unique seed")
    runs = []
    for seed in args.seeds:
        runs.append({
            "seed": seed,
            "C02": simulate_c02(args.samples, seed),
            "N02": simulate_n02(args.samples, seed + 100),
        })
    def summarize(topic, metric):
        values = [run[topic].get(metric) for run in runs]
        values = [float(value) for value in values if isinstance(value, (int, float))]
        return {
            "per_seed": values,
            "mean": _mean(values),
            "sample_sd": statistics.stdev(values) if len(values) > 1 else None,
            "seed_count": len(values),
        }
    report = {
        "schema_version": "1.0",
        "portfolio": {"products": 6, "topics": 12},
        "evidence_class": "SYNTHETIC_SIMULATION_ONLY",
        "seeds": args.seeds,
        "samples_per_seed": args.samples,
        "seed_runs": runs,
        "aggregate": {
            "C02_mean_3d_center_error_m": summarize("C02", "mean_3d_center_error_m"),
            "C02_mean_range_absolute_error_m": summarize("C02", "mean_range_absolute_error_m"),
            "C02_mean_reprojection_error_px": summarize("C02", "mean_reprojection_error_px"),
            "N02_test_f1": summarize("N02", "diagnostic"),
            "N02_fixed_fan_energy_wh": summarize("N02", "controller_comparison"),
        },
        "not_established": ["real-world accuracy", "physical safety", "novelty", "Q1 readiness"]
    }
    # Nested metric aggregation requires explicit extraction from the topic reports.
    report["aggregate"]["N02_test_f1"] = {
        "per_seed": [run["N02"]["diagnostic"]["test_f1"] for run in runs],
        "mean": _mean([run["N02"]["diagnostic"]["test_f1"] for run in runs]),
        "sample_sd": statistics.stdev([run["N02"]["diagnostic"]["test_f1"] for run in runs]) if len(runs) > 1 else None,
        "seed_count": len(runs),
    }
    report["aggregate"]["N02_fixed_fan_energy_wh"] = {
        "per_seed": [run["N02"]["controller_comparison"]["fixed_fan_energy_mean_wh"] for run in runs],
        "mean": _mean([run["N02"]["controller_comparison"]["fixed_fan_energy_mean_wh"] for run in runs]),
        "sample_sd": statistics.stdev([run["N02"]["controller_comparison"]["fixed_fan_energy_mean_wh"] for run in runs]) if len(runs) > 1 else None,
        "seed_count": len(runs),
    }
    report["aggregate"]["N02_feedback_fan_energy_wh"] = {
        "per_seed": [run["N02"]["controller_comparison"]["feedback_fan_energy_mean_wh"] for run in runs],
        "mean": _mean([run["N02"]["controller_comparison"]["feedback_fan_energy_mean_wh"] for run in runs]),
        "sample_sd": statistics.stdev([run["N02"]["controller_comparison"]["feedback_fan_energy_mean_wh"] for run in runs]) if len(runs) > 1 else None,
        "seed_count": len(runs),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\\n", encoding="utf-8")
    print(json.dumps({
        "status": "SYNTHETIC_SIMULATION_COMPLETED",
        "output": str(args.output),
        "seed_count": len(runs),
        "C02_valid_samples_per_seed": [run["C02"]["valid_two_view_samples"] for run in runs],
        "N02_test_episodes_per_seed": [run["N02"]["independent_test_episodes"] for run in runs],
        "evidence_class": report["evidence_class"],
    }, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
