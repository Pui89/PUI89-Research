"""Predeclared, CPU-only N02 residual detector diagnostics.

These simple baselines operate on episode residual traces. They are diagnostic
references only: thresholds are uncalibrated synthetic assumptions, not
hardware limits, and their scores do not unblock N02.
"""
from __future__ import annotations

from collections import Counter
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


def _detector_flags(series: list[float]) -> dict[str, bool]:
    fixed = any(value >= FIXED_THRESHOLD_C for value in series)
    ewma = 0.0
    ewma_alarm = False
    cusum = 0.0
    cusum_alarm = False
    for value in series:
        ewma = EWMA_ALPHA * value + (1.0 - EWMA_ALPHA) * ewma
        ewma_alarm = ewma_alarm or ewma >= EWMA_THRESHOLD_C
        cusum = max(0.0, cusum + value - CUSUM_ALLOWANCE_C)
        cusum_alarm = cusum_alarm or cusum >= CUSUM_THRESHOLD_C
    return {"fixed_threshold": fixed, "ewma": ewma_alarm, "cusum": cusum_alarm}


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


def evaluate_n02_residual_baselines(rows: list[dict[str, Any]]) -> dict[str, Any]:
    pairs: dict[str, list[tuple[bool, bool]]] = {
        "fixed_threshold": [], "ewma": [], "cusum": []
    }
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
        for name, predicted in _detector_flags(series).items():
            pairs[name].append((actual, predicted))
    return {
        "status": "DIAGNOSTIC_ONLY_NOT_A_COMPLETE_N02_EXPERIMENT",
        "method": "max_abs_core_or_heatsink_residual_per_sample",
        "thresholds": {
            "fixed_threshold_c": FIXED_THRESHOLD_C,
            "ewma_alpha": EWMA_ALPHA,
            "ewma_threshold_c": EWMA_THRESHOLD_C,
            "cusum_allowance_c": CUSUM_ALLOWANCE_C,
            "cusum_threshold_c": CUSUM_THRESHOLD_C,
            "calibrated_to_hardware": False,
            "tuned_on_test_data": False,
        },
        "skipped_unknown_episodes": skipped_unknown,
        "detectors": {name: _binary_metrics(values) for name, values in pairs.items()},
        "limitations": [
            "Synthetic two-node RC assumptions only; no external thermal calibration.",
            "No workload/ambient transient OOD or parameter-shift stress matrix.",
            "No paired controller simulation, thermal-limit safety proof, or energy/throughput trade-off experiment.",
            "Thresholds are fixed diagnostic values, not selected or validated operating limits.",
        ],
        "training_authorized": False,
        "release_gate": "HOLD",
    }


def rule_based_fan_load_policy(
    core_temperature_c: float,
    ambient_temperature_c: float,
    workload_heat_w: float,
    battery_state_pct: float,
) -> dict[str, float | str]:
    """Return a transparent rule proposal; does not actuate or simulate hardware."""
    margin = core_temperature_c - ambient_temperature_c
    if core_temperature_c >= 55.0 or margin >= 25.0:
        fan_command = 1.0
        load_scale = 0.50
        mode = "thermal_protect"
    elif core_temperature_c >= 45.0 or margin >= 18.0:
        fan_command = 0.75
        load_scale = 0.75
        mode = "balanced_cooling"
    elif battery_state_pct <= 20.0 and core_temperature_c < 45.0:
        fan_command = 0.35
        load_scale = 0.80
        mode = "battery_conserve"
    else:
        fan_command = 0.50
        load_scale = 1.0
        mode = "nominal"
    return {
        "mode": mode,
        "fan_command_fraction": fan_command,
        "workload_scale": load_scale,
        "declared_workload_heat_w": max(0.0, workload_heat_w),
        "actuation_performed": False,
    }
