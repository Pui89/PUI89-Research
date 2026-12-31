"""Predeclared, CPU-only N02 residual detector and controller diagnostics.

Residual thresholds and fan/load policy candidates may be calibrated/tuned on
synthetic TRAIN/VALIDATION groups only. They remain diagnostic references, not
hardware limits, and do not unblock N02.
"""
from __future__ import annotations

from collections import Counter
import math
from typing import Any

FIXED_THRESHOLD_C = 1.0
EWMA_ALPHA = 0.20
EWMA_THRESHOLD_C = 0.65
CUSUM_ALLOWANCE_C = 0.10
CUSUM_THRESHOLD_C = 1.20


def residual_magnitudes(row: dict[str, Any]) -> list[float] | None:
    trace = row.get("inputs", {}).get("thermal_model_residual_trace_c")
    if not isinstance(trace, list) or len(trace) != 30:
        return None
    try:
        return [max(abs(float(pair[0])), abs(float(pair[1]))) for pair in trace]
    except (TypeError, ValueError, IndexError):
        return None


def _detector_statistics(series: list[float]) -> dict[str, float]:
    ewma = 0.0
    max_ewma = 0.0
    cusum = 0.0
    max_cusum = 0.0
    for value in series:
        ewma = EWMA_ALPHA * value + (1.0 - EWMA_ALPHA) * ewma
        max_ewma = max(max_ewma, ewma)
        cusum = max(0.0, cusum + value - CUSUM_ALLOWANCE_C)
        max_cusum = max(max_cusum, cusum)
    return {"fixed_threshold": max(series, default=0.0), "ewma": max_ewma, "cusum": max_cusum}


def calibrate_n02_residual_thresholds(rows: list[dict[str, Any]], target_false_positive_rate: float = 0.05) -> dict[str, Any]:
    """Calibrate thresholds on known-healthy TRAIN/VALIDATION episodes only."""
    if not 0.0 < target_false_positive_rate < 0.5:
        raise ValueError("target_false_positive_rate must be in (0, 0.5)")
    observations = {"fixed_threshold": [], "ewma": [], "cusum": []}
    healthy_episodes = 0
    for row in rows:
        gt = row.get("ground_truth", {})
        if gt.get("status") != "KNOWN" or (gt.get("value") or {}).get("degradation_state") != "healthy":
            continue
        series = residual_magnitudes(row)
        if not series:
            continue
        healthy_episodes += 1
        for name, value in _detector_statistics(series).items():
            observations[name].append(value)
    if healthy_episodes < 10:
        return {"status": "INSUFFICIENT_HEALTHY_CALIBRATION_EPISODES",
                "healthy_calibration_episodes": healthy_episodes,
                "target_false_positive_rate": target_false_positive_rate,
                "thresholds": None, "calibration_partition": "TRAIN_AND_VALIDATION_ONLY"}
    thresholds = {}
    for name, values in observations.items():
        ordered = sorted(values)
        index = max(0, min(len(ordered)-1, math.ceil((1.0-target_false_positive_rate)*len(ordered))-1))
        thresholds[name] = ordered[index] + 1e-9
    return {"status": "CALIBRATED_ON_SYNTHETIC_TRAIN_VALIDATION_HEALTHY_EPISODES",
            "healthy_calibration_episodes": healthy_episodes,
            "target_false_positive_rate": target_false_positive_rate,
            "thresholds": thresholds, "calibration_partition": "TRAIN_AND_VALIDATION_ONLY",
            "tuned_on_test_data": False}


def _detector_flags(series: list[float], thresholds: dict[str, float] | None = None) -> dict[str, bool]:
    thresholds = thresholds or {"fixed_threshold": FIXED_THRESHOLD_C,
                                 "ewma": EWMA_THRESHOLD_C, "cusum": CUSUM_THRESHOLD_C}
    stats = _detector_statistics(series)
    return {name: stats[name] >= thresholds[name] for name in stats}


def _binary_metrics(pairs: list[tuple[bool, bool]]) -> dict[str, Any]:
    tp = sum(actual and predicted for actual, predicted in pairs)
    fp = sum((not actual) and predicted for actual, predicted in pairs)
    tn = sum((not actual) and (not predicted) for actual, predicted in pairs)
    fn = sum(actual and (not predicted) for actual, predicted in pairs)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "status": "SYNTHETIC_DIAGNOSTIC_ONLY",
        "known_episodes": len(pairs),
        "positive_degradation_episodes": tp + fn,
        "negative_healthy_episodes": tn + fp,
        "tp": tp, "fp": fp, "tn": tn, "fn": fn,
        "precision": precision, "recall": recall, "f1": f1,
        "false_positive_rate": fp / (fp + tn) if fp + tn else None,
    }


def evaluate_n02_residual_baselines(
    rows: list[dict[str, Any]],
    calibration_rows: list[dict[str, Any]] | None = None,
    target_false_positive_rate: float = 0.05,
) -> dict[str, Any]:
    pairs: dict[str, list[tuple[bool, bool]]] = {"fixed_threshold": [], "ewma": [], "cusum": []}
    calibration = calibrate_n02_residual_thresholds(calibration_rows, target_false_positive_rate) if calibration_rows is not None else None
    calibrated = bool(calibration and calibration.get("status") == "CALIBRATED_ON_SYNTHETIC_TRAIN_VALIDATION_HEALTHY_EPISODES")
    thresholds = calibration["thresholds"] if calibrated else {
        "fixed_threshold": FIXED_THRESHOLD_C, "ewma": EWMA_THRESHOLD_C, "cusum": CUSUM_THRESHOLD_C}
    skipped_unknown = 0
    for row in rows:
        gt = row.get("ground_truth", {})
        if gt.get("status") != "KNOWN":
            skipped_unknown += 1
            continue
        state = (gt.get("value") or {}).get("degradation_state")
        if state not in {"healthy", "heatsink_resistance_increase", "fan_efficiency_loss", "airflow_obstruction"}:
            continue
        series = residual_magnitudes(row)
        if not series:
            skipped_unknown += 1
            continue
        actual = state != "healthy"
        for name, predicted in _detector_flags(series, thresholds).items():
            pairs[name].append((actual, predicted))
    return {
        "status": "DIAGNOSTIC_ONLY_NOT_A_COMPLETE_N02_EXPERIMENT",
        "method": "max_abs_core_or_heatsink_residual_per_sample",
        "thresholds": {
            "fixed_threshold_c": thresholds["fixed_threshold"],
            "ewma_alpha": EWMA_ALPHA,
            "ewma_threshold_c": thresholds["ewma"],
            "cusum_allowance_c": CUSUM_ALLOWANCE_C,
            "cusum_threshold_c": thresholds["cusum"],
            "calibrated_to_hardware": False,
            "tuned_on_test_data": False,
            "calibration_source": calibration.get("calibration_partition") if calibration else "FIXED_UNCALIBRATED_DEFAULTS",
            "synthetic_train_validation_calibrated": calibrated,
        },
        "threshold_calibration": calibration or {
            "status": "NOT_CALIBRATED_NO_TRAIN_VALIDATION_ROWS",
            "calibration_partition": "NONE", "tuned_on_test_data": False,
        },
        "skipped_unknown_episodes": skipped_unknown,
        "detectors": {name: _binary_metrics(values) for name, values in pairs.items()},
        "limitations": [
            "Synthetic two-node RC assumptions only; no external thermal calibration.",
            "No workload/ambient transient OOD or parameter-shift stress matrix.",
            "Paired controller counterfactual is reported separately; no external thermal calibration, thermal-limit safety proof, or measured energy/throughput evidence.",
            "Thresholds calibrated on synthetic training/validation healthy episodes are not hardware-calibrated operating limits.",
        ],
        "training_authorized": False,
        "release_gate": "HOLD",
    }


def simulate_n02_controller_pair(row: dict[str, Any], policy_config: dict[str, float] | None = None) -> dict[str, Any] | None:
    """Run paired synthetic plant counterfactuals from identical episode parameters."""
    audit = row.get("ground_truth", {}).get("simulator_latent_truth_audit_only", {})
    required = ("ambient_temperature_c", "workload_heat_w", "battery_state_pct",
                "r_core_sink_k_per_w", "r_sink_air_k_per_w",
                "fan_efficiency_factor", "airflow_factor")
    if any(not isinstance(audit.get(key), (int, float)) for key in required):
        return None
    ambient = float(audit["ambient_temperature_c"])
    workload = float(audit["workload_heat_w"])
    battery = float(audit["battery_state_pct"])
    r_core_sink = max(0.01, float(audit["r_core_sink_k_per_w"]))
    r_sink_air = max(0.01, float(audit["r_sink_air_k_per_w"]))
    fan_efficiency = max(0.1, min(1.2, float(audit["fan_efficiency_factor"])))
    airflow_factor = max(0.1, min(2.0, float(audit["airflow_factor"])))

    def run(adaptive: bool) -> dict[str, float]:
        core = ambient + 3.0
        sink = ambient + 1.5
        energy_wh = 0.0
        delivered_work = 0.0
        max_core = core
        thermal_violation_steps = 0
        dt = 2.0
        for _ in range(900):
            if adaptive:
                policy = rule_based_fan_load_policy(core, ambient, workload, battery, policy_config=policy_config)
                command = float(policy["fan_command_fraction"])
                load_scale = float(policy["workload_scale"])
            else:
                command = max(0.0, min(1.0, (core - 38.0) / 24.0))
                load_scale = 1.0
            commanded_rpm = 500.0 + 3500.0 * command
            fan_rpm = commanded_rpm * fan_efficiency
            airflow = (fan_rpm / 4200.0) * airflow_factor
            q_core_sink = (core - sink) / r_core_sink
            q_sink_air = (sink - ambient) * (1.0 / r_sink_air + 2.2 * airflow)
            core += ((workload * load_scale - q_core_sink) / 900.0) * dt
            sink += ((q_core_sink - q_sink_air) / 2200.0) * dt
            fan_current = 0.18 + 0.00022 * fan_rpm
            energy_wh += 12.0 * fan_current * dt / 3600.0
            delivered_work += workload * load_scale * dt
            max_core = max(max_core, core)
            thermal_violation_steps += int(core > 55.0)
        return {
            "max_core_temperature_c": max_core,
            "fan_energy_wh": energy_wh,
            "delivered_work_ws": delivered_work,
            "thermal_limit_violation_steps": float(thermal_violation_steps),
        }

    return {"baseline": run(False), "rule_policy": run(True)}


N02_CONTROLLER_CANDIDATES: tuple[dict[str, float], ...] = (
    # Conservative fan/load trade-off candidates.
    {"high_temperature_c": 52.0, "high_margin_c": 23.0, "high_fan": 0.70, "high_load": 0.92,
     "mid_temperature_c": 47.0, "mid_margin_c": 19.0, "mid_fan": 0.48, "mid_load": 0.98,
     "battery_threshold_pct": 20.0, "battery_fan": 0.35, "battery_load": 0.90, "normal_fan": 0.42},
    {"high_temperature_c": 50.0, "high_margin_c": 21.0, "high_fan": 0.82, "high_load": 0.88,
     "mid_temperature_c": 46.0, "mid_margin_c": 18.0, "mid_fan": 0.58, "mid_load": 0.96,
     "battery_threshold_pct": 20.0, "battery_fan": 0.35, "battery_load": 0.90, "normal_fan": 0.48},
    {"high_temperature_c": 48.0, "high_margin_c": 20.0, "high_fan": 0.90, "high_load": 0.84,
     "mid_temperature_c": 44.0, "mid_margin_c": 17.0, "mid_fan": 0.65, "mid_load": 0.93,
     "battery_threshold_pct": 20.0, "battery_fan": 0.35, "battery_load": 0.88, "normal_fan": 0.52},
    # Original aggressive rule retained as a reference candidate, not privileged.
    {"high_temperature_c": 55.0, "high_margin_c": 25.0, "high_fan": 1.00, "high_load": 0.50,
     "mid_temperature_c": 45.0, "mid_margin_c": 18.0, "mid_fan": 0.75, "mid_load": 0.75,
     "battery_threshold_pct": 20.0, "battery_fan": 0.35, "battery_load": 0.80, "normal_fan": 0.50},
    # Fan-first candidates preserve full workload instead of shedding compute.
    {"high_temperature_c": 52.0, "high_margin_c": 23.0, "high_fan": 0.78, "high_load": 1.00,
     "mid_temperature_c": 47.0, "mid_margin_c": 19.0, "mid_fan": 0.58, "mid_load": 1.00,
     "battery_threshold_pct": 20.0, "battery_fan": 0.38, "battery_load": 1.00, "normal_fan": 0.48},
    {"high_temperature_c": 50.0, "high_margin_c": 21.0, "high_fan": 0.90, "high_load": 1.00,
     "mid_temperature_c": 46.0, "mid_margin_c": 18.0, "mid_fan": 0.68, "mid_load": 1.00,
     "battery_threshold_pct": 20.0, "battery_fan": 0.40, "battery_load": 1.00, "normal_fan": 0.52},
    {"high_temperature_c": 48.0, "high_margin_c": 20.0, "high_fan": 1.00, "high_load": 1.00,
     "mid_temperature_c": 44.0, "mid_margin_c": 17.0, "mid_fan": 0.80, "mid_load": 1.00,
     "battery_threshold_pct": 20.0, "battery_fan": 0.42, "battery_load": 1.00, "normal_fan": 0.55},
    {"high_temperature_c": 55.0, "high_margin_c": 25.0, "high_fan": 1.00, "high_load": 1.00,
     "mid_temperature_c": 45.0, "mid_margin_c": 18.0, "mid_fan": 0.75, "mid_load": 1.00,
     "battery_threshold_pct": 20.0, "battery_fan": 0.40, "battery_load": 1.00, "normal_fan": 0.50},
    # Additional candidates limit compute shedding to <=2% while moving fan
    # intervention earlier; all are evaluated only on synthetic train/validation.
    {"high_temperature_c": 52.0, "high_margin_c": 23.0, "high_fan": 1.00, "high_load": 0.98,
     "mid_temperature_c": 46.0, "mid_margin_c": 18.0, "mid_fan": 0.85, "mid_load": 0.98,
     "battery_threshold_pct": 20.0, "battery_fan": 0.55, "battery_load": 0.98, "normal_fan": 0.58},
    {"high_temperature_c": 50.0, "high_margin_c": 21.0, "high_fan": 1.00, "high_load": 0.98,
     "mid_temperature_c": 44.0, "mid_margin_c": 17.0, "mid_fan": 0.95, "mid_load": 0.98,
     "battery_threshold_pct": 20.0, "battery_fan": 0.60, "battery_load": 0.98, "normal_fan": 0.65},
    {"high_temperature_c": 48.0, "high_margin_c": 20.0, "high_fan": 1.00, "high_load": 0.98,
     "mid_temperature_c": 42.0, "mid_margin_c": 16.0, "mid_fan": 1.00, "mid_load": 0.98,
     "battery_threshold_pct": 20.0, "battery_fan": 0.65, "battery_load": 0.98, "normal_fan": 0.70},
    {"high_temperature_c": 46.0, "high_margin_c": 18.0, "high_fan": 1.00, "high_load": 0.98,
     "mid_temperature_c": 40.0, "mid_margin_c": 14.0, "mid_fan": 1.00, "mid_load": 0.98,
     "battery_threshold_pct": 20.0, "battery_fan": 0.70, "battery_load": 0.98, "normal_fan": 0.75},
)


def _controller_summary(paired: list[dict[str, Any]], skipped: int,
                        policy_config: dict[str, float]) -> dict[str, Any]:
    def mean(policy: str, metric: str) -> float:
        return sum(item[policy][metric] for item in paired) / len(paired)
    baseline_energy = mean("baseline", "fan_energy_wh")
    policy_energy = mean("rule_policy", "fan_energy_wh")
    baseline_work = mean("baseline", "delivered_work_ws")
    policy_work = mean("rule_policy", "delivered_work_ws")
    baseline_violations = sum(item["baseline"]["thermal_limit_violation_steps"] > 0 for item in paired)
    policy_violations = sum(item["rule_policy"]["thermal_limit_violation_steps"] > 0 for item in paired)
    return {
        "episodes": len(paired),
        "skipped_episodes": skipped,
        "baseline_mean_max_core_temperature_c": mean("baseline", "max_core_temperature_c"),
        "rule_policy_mean_max_core_temperature_c": mean("rule_policy", "max_core_temperature_c"),
        "baseline_mean_fan_energy_wh": baseline_energy,
        "rule_policy_mean_fan_energy_wh": policy_energy,
        "fan_energy_change_pct": ((policy_energy - baseline_energy) / baseline_energy * 100.0) if baseline_energy else None,
        "baseline_mean_delivered_work_ws": baseline_work,
        "rule_policy_mean_delivered_work_ws": policy_work,
        "delivered_work_change_pct": ((policy_work - baseline_work) / baseline_work * 100.0) if baseline_work else None,
        "baseline_thermal_violation_episodes": baseline_violations,
        "rule_policy_thermal_violation_episodes": policy_violations,
        "thermal_violation_episode_ratio": policy_violations / baseline_violations if baseline_violations else (0.0 if not policy_violations else None),
        "policy_config": dict(policy_config),
    }


def _paired_controller_rows(rows: list[dict[str, Any]],
                            policy_config: dict[str, float]) -> tuple[list[dict[str, Any]], int]:
    paired = []
    skipped = 0
    for row in rows:
        if row.get("ground_truth", {}).get("status") != "KNOWN":
            skipped += 1
            continue
        result = simulate_n02_controller_pair(row, policy_config=policy_config)
        if result is None:
            skipped += 1
            continue
        paired.append(result)
    return paired, skipped


def tune_n02_controller_policy(calibration_rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Select a transparent rule policy on TRAIN/VALIDATION synthetic episodes only."""
    if len(calibration_rows) < 10:
        return {
            "status": "INSUFFICIENT_TRAIN_VALIDATION_EPISODES",
            "calibration_partition": "TRAIN_AND_VALIDATION_ONLY",
            "calibration_episodes": len(calibration_rows),
            "selected_policy": dict(N02_CONTROLLER_CANDIDATES[0]),
            "candidate_scores": [],
            "tuned_on_test_data": False,
        }
    candidates = []
    for index, config in enumerate(N02_CONTROLLER_CANDIDATES):
        paired, skipped = _paired_controller_rows(calibration_rows, config)
        if len(paired) < 10:
            continue
        metrics = _controller_summary(paired, skipped, config)
        ratio = metrics["thermal_violation_episode_ratio"]
        energy_delta = metrics["fan_energy_change_pct"]
        work_delta = metrics["delivered_work_change_pct"]
        # Enforce a predeclared <=2% delivered-work loss constraint before
        # ranking thermal violations and fan-energy overhead. This prevents
        # a large throughput sacrifice from winning merely by cooling harder.
        work_loss_pct = max(0.0, -(work_delta or 0.0))
        feasible = work_loss_pct <= 2.0
        score = (
            (0.0 if feasible else 1_000_000.0)
            + 100.0 * (ratio if ratio is not None else 1.0)
            + 0.50 * max(0.0, energy_delta if energy_delta is not None else 100.0)
            + 2.00 * work_loss_pct
        )
        candidates.append({
            "candidate_index": index,
            "objective_score": score,
            "work_retention_constraint_pass": feasible,
            "validation_metrics": metrics,
        })
    if not candidates:
        return {
            "status": "INSUFFICIENT_VALID_PAIRED_TRAIN_VALIDATION_EPISODES",
            "calibration_partition": "TRAIN_AND_VALIDATION_ONLY",
            "calibration_episodes": len(calibration_rows),
            "selected_policy": dict(N02_CONTROLLER_CANDIDATES[0]),
            "candidate_scores": [],
            "tuned_on_test_data": False,
        }
    selected = min(candidates, key=lambda item: (item["objective_score"], item["candidate_index"]))
    return {
        "status": "TUNED_ON_SYNTHETIC_TRAIN_VALIDATION_ONLY",
        "calibration_partition": "TRAIN_AND_VALIDATION_ONLY",
        "calibration_episodes": len(calibration_rows),
        "selected_candidate_index": selected["candidate_index"],
        "selected_policy": dict(N02_CONTROLLER_CANDIDATES[selected["candidate_index"]]),
        "selected_validation_metrics": selected["validation_metrics"],
        "candidate_scores": [
            {"candidate_index": item["candidate_index"], "objective_score": item["objective_score"],
             "work_retention_constraint_pass": item["work_retention_constraint_pass"],
             "validation_metrics": item["validation_metrics"]}
            for item in candidates
        ],
        "objective": "feasible only if delivered_work_loss_pct<=2.0; then 100*thermal_violation_episode_ratio + 0.50*positive_fan_energy_change_pct + 2.00*delivered_work_loss_pct",
        "selection_constraints": {"maximum_delivered_work_loss_pct": 2.0, "partition": "TRAIN_AND_VALIDATION_ONLY"},
        "tuned_on_test_data": False,
        "hardware_calibrated": False,
    }


def evaluate_n02_controller_counterfactual(
    rows: list[dict[str, Any]],
    calibration_rows: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Tune on TRAIN/VALIDATION only, then evaluate the selected policy on held-out rows."""
    tuning = tune_n02_controller_policy(calibration_rows) if calibration_rows is not None else {
        "status": "NOT_TUNED_NO_TRAIN_VALIDATION_ROWS",
        "calibration_partition": "NONE",
        "selected_policy": dict(N02_CONTROLLER_CANDIDATES[0]),
        "candidate_scores": [],
        "tuned_on_test_data": False,
    }
    config = tuning["selected_policy"]
    paired, skipped = _paired_controller_rows(rows, config)
    if not paired:
        return {
            "status": "NO_VALID_PAIRED_SYNTHETIC_EPISODES",
            "episodes": 0,
            "skipped_episodes": skipped,
            "policy_tuning": tuning,
        }
    return {
        "status": "PAIRED_SYNTHETIC_CONTROLLER_COUNTERFACTUAL_ONLY_NOT_HARDWARE_VALIDATION",
        **_controller_summary(paired, skipped, config),
        "policy_tuning": tuning,
        "evaluation_partition": "HELD_OUT_SYNTHETIC_THERMAL_PARAMETER_GROUPS",
        "tuned_on_test_data": False,
        "interpretation": "Policy selection uses only synthetic train/validation episodes; reported counterfactuals use held-out synthetic groups. Neither establishes hardware performance, thermal safety, or production readiness.",
    }


def rule_based_fan_load_policy(
    core_temperature_c: float,
    ambient_temperature_c: float,
    workload_heat_w: float,
    battery_state_pct: float,
    policy_config: dict[str, float] | None = None,
) -> dict[str, float | str]:
    """Return a configurable transparent proposal; never actuates hardware."""
    config = policy_config or {
        "high_temperature_c": 55.0, "high_margin_c": 25.0,
        "high_fan": 1.0, "high_load": 0.50,
        "mid_temperature_c": 45.0, "mid_margin_c": 18.0,
        "mid_fan": 0.75, "mid_load": 0.75,
        "battery_threshold_pct": 20.0, "battery_fan": 0.35,
        "battery_load": 0.80, "normal_fan": 0.50,
    }
    margin = core_temperature_c - ambient_temperature_c
    if core_temperature_c >= config["high_temperature_c"] or margin >= config["high_margin_c"]:
        fan_command = config["high_fan"]
        load_scale = config["high_load"]
        mode = "thermal_protect"
    elif core_temperature_c >= config["mid_temperature_c"] or margin >= config["mid_margin_c"]:
        fan_command = config["mid_fan"]
        load_scale = config["mid_load"]
        mode = "balanced_cooling"
    elif battery_state_pct <= config["battery_threshold_pct"] and core_temperature_c < config["mid_temperature_c"]:
        fan_command = config["battery_fan"]
        load_scale = config["battery_load"]
        mode = "battery_conserve"
    else:
        fan_command = config["normal_fan"]
        load_scale = 1.0
        mode = "nominal"
    return {
        "mode": mode,
        "fan_command_fraction": max(0.0, min(1.0, fan_command)),
        "workload_scale": max(0.0, min(1.0, load_scale)),
        "declared_workload_heat_w": max(0.0, workload_heat_w),
        "actuation_performed": False,
    }
