"""Synthetic-first motion-compensated ambient-temperature attribution prototype.

Exploratory research code only; not a safety detector or validated physical model.
Uses the Python standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import List, Optional, Sequence


@dataclass(frozen=True)
class SyntheticSequence:
    time_s: List[float]
    ambient_temp_c: List[float]
    self_heat_c: List[float]
    motion_speed_mps: List[float]
    motor_power_w: List[float]
    sensor_temp_c: List[Optional[float]]


@dataclass(frozen=True)
class AttributionResult:
    ambient_estimate_c: List[Optional[float]]
    self_heat_estimate_c: List[Optional[float]]
    status: List[str]
    external_change: List[Optional[bool]]
    internal_heating: List[Optional[bool]]


def _sensor_alpha(dt_s: float, tau0_s: float, airflow_gain: float, speed_mps: float) -> float:
    tau_eff = tau0_s / (1.0 + airflow_gain * max(0.0, speed_mps))
    return dt_s / (tau_eff + dt_s)


def generate_synthetic_sequence(
    n: int = 900,
    dt_s: float = 1.0,
    seed: int = 89,
    noise_std_c: float = 0.04,
    sensor_dropout: bool = False,
) -> SyntheticSequence:
    """Generate deterministic synthetic ambient, self-heat, motion and sensor data."""
    if n < 10 or dt_s <= 0 or noise_std_c < 0:
        raise ValueError("n must be >= 10, dt_s > 0 and noise_std_c >= 0")

    rng = random.Random(seed)
    time_s: List[float] = []
    ambient: List[float] = []
    self_heat: List[float] = []
    speed: List[float] = []
    power: List[float] = []
    sensor: List[Optional[float]] = []

    tau_heat_s = 90.0
    heat_gain_c_per_w = 0.055
    heat_state = 0.0
    sensor_state = 22.0
    tau_sensor_s = 8.0
    airflow_gain = 1.4

    for k in range(n):
        t = k * dt_s
        ext = 4.0 if 220 <= t < 430 else (-3.0 if 560 <= t < 650 else 0.0)
        amb = 22.0 + 0.35 * math.sin(t / 95.0) + ext
        v = 0.12 + 1.05 * (0.5 + 0.5 * math.sin(t / 31.0))
        p = 8.0 if 130 <= t < 500 else 1.5

        heat_target = heat_gain_c_per_w * p
        heat_alpha = dt_s / (tau_heat_s + dt_s)
        heat_state += heat_alpha * (heat_target - heat_state)

        a = _sensor_alpha(dt_s, tau_sensor_s, airflow_gain, v)
        sensor_state += a * ((amb + heat_state) - sensor_state)
        measured: Optional[float] = sensor_state + rng.gauss(0.0, noise_std_c)
        if sensor_dropout and 300 <= k < 315:
            measured = None

        time_s.append(t)
        ambient.append(amb)
        self_heat.append(heat_state)
        speed.append(v)
        power.append(p)
        sensor.append(measured)

    return SyntheticSequence(time_s, ambient, self_heat, speed, power, sensor)


def attribute_environment(
    sequence: SyntheticSequence,
    dt_s: float = 1.0,
    tau_sensor_s: float = 8.0,
    airflow_gain: float = 1.4,
    tau_heat_s: float = 90.0,
    heat_gain_c_per_w: float = 0.055,
    baseline_temp_c: float = 22.0,
    event_threshold_c: float = 2.0,
    min_alpha: float = 0.06,
) -> AttributionResult:
    """Estimate ambient temperature; abstain on missing/ill-conditioned samples."""
    n = len(sequence.time_s)
    fields = (sequence.motion_speed_mps, sequence.motor_power_w, sequence.sensor_temp_c)
    if any(len(x) != n for x in fields):
        raise ValueError("all sequence fields must have equal lengths")
    if dt_s <= 0 or tau_sensor_s <= 0 or tau_heat_s <= 0 or min_alpha <= 0:
        raise ValueError("time constants and min_alpha must be positive")

    ambient_hat: List[Optional[float]] = [None] * n
    heat_hat: List[Optional[float]] = [None] * n
    status = ["UNKNOWN"] * n
    ext_event: List[Optional[bool]] = [None] * n
    internal_event: List[Optional[bool]] = [None] * n

    heat_state = 0.0
    previous_measurement: Optional[float] = None
    for i in range(n):
        p = max(0.0, sequence.motor_power_w[i])
        heat_target = heat_gain_c_per_w * p
        heat_alpha = dt_s / (tau_heat_s + dt_s)
        heat_state += heat_alpha * (heat_target - heat_state)
        heat_hat[i] = heat_state

        measured = sequence.sensor_temp_c[i]
        if measured is None:
            previous_measurement = None
            continue

        a = _sensor_alpha(dt_s, tau_sensor_s, airflow_gain, sequence.motion_speed_mps[i])
        if previous_measurement is None or a < min_alpha:
            previous_measurement = measured
            continue

        effective_temp = (measured - (1.0 - a) * previous_measurement) / a
        estimate = effective_temp - heat_state
        ambient_hat[i] = estimate
        status[i] = "ESTIMATED"
        ext_event[i] = estimate >= baseline_temp_c + event_threshold_c
        internal_event[i] = heat_state >= event_threshold_c
        previous_measurement = measured

    return AttributionResult(ambient_hat, heat_hat, status, ext_event, internal_event)


def _mae(predicted: Sequence[Optional[float]], truth: Sequence[float]) -> float:
    pairs = [(p, t) for p, t in zip(predicted, truth) if p is not None]
    if not pairs:
        return float("nan")
    return sum(abs(p - t) for p, t in pairs) / len(pairs)


def binary_metrics(predicted: Sequence[Optional[bool]], truth: Sequence[bool]) -> dict:
    tp = fp = tn = fn = 0
    for p, t in zip(predicted, truth):
        if p is None:
            continue
        if p and t:
            tp += 1
        elif p and not t:
            fp += 1
        elif not p and t:
            fn += 1
        else:
            tn += 1
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    coverage = (tp + fp + tn + fn) / len(truth) if truth else 0.0
    return {"tp": tp, "fp": fp, "tn": tn, "fn": fn,
            "precision": precision, "recall": recall, "f1": f1,
            "coverage": coverage}


def run_benchmark(seed: int = 89) -> dict:
    """Compare raw thresholding with compensated attribution on synthetic data."""
    seq = generate_synthetic_sequence(seed=seed, sensor_dropout=True)
    result = attribute_environment(seq)
    truth_event = [x >= 24.0 for x in seq.ambient_temp_c]
    raw_event = [None if x is None else x >= 24.0 for x in seq.sensor_temp_c]
    return {
        "seed": seed,
        "samples": len(seq.time_s),
        "raw_sensor_ambient_mae_c": _mae(seq.sensor_temp_c, seq.ambient_temp_c),
        "compensated_ambient_mae_c": _mae(result.ambient_estimate_c, seq.ambient_temp_c),
        "raw_threshold_metrics": binary_metrics(raw_event, truth_event),
        "compensated_threshold_metrics": binary_metrics(result.external_change, truth_event),
        "unknown_samples": sum(s == "UNKNOWN" for s in result.status),
        "status": "SYNTHETIC_EXPLORATORY_ONLY",
    }
