"""Deterministic sensor-dropout and clock-integrity extension for AI NOMAD N02.

Fault schedules and clock parameters are synthetic assumptions, not measured device data.
All outputs describe observability metadata only; detection and risk remain UNKNOWN.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any

from .nomad_temporal import DEFAULT_OBJECTS, simulate_temporal_observability


def simulate_fault_aware_temporal_observability(
    scenario: str = "healthy",
    duration_s: float = 3.0,
    time_step_s: float = 0.5,
    sensor_latency_s: dict[str, float] | None = None,
    max_latency_s: float = 0.25,
    dropout_intervals: dict[str, tuple[dict[str, float], ...]] | None = None,
    clock_models: dict[str, dict[str, float]] | None = None,
    future_timestamp_tolerance_s: float = 0.02,
    objects: tuple[dict[str, Any], ...] = DEFAULT_OBJECTS,
) -> dict[str, Any]:
    """Add deterministic dropout and affine clock offset/drift to N02 temporal geometry.

    A sensor clock reports:
      t_reported = t_capture + offset_s + drift_ppm * 1e-6 * t_capture

    Dropout intervals are half-open [start_s, end_s) in acquisition-time coordinates.
    """
    if not math.isfinite(future_timestamp_tolerance_s) or future_timestamp_tolerance_s < 0:
        raise ValueError("future_timestamp_tolerance_s must be finite and >= 0")

    result = simulate_temporal_observability(
        scenario=scenario,
        duration_s=duration_s,
        time_step_s=time_step_s,
        sensor_latency_s=sensor_latency_s,
        max_latency_s=max_latency_s,
        moving_occluders=(),
        objects=objects,
    )
    dropouts = dropout_intervals or {}
    clocks = clock_models or {}
    sensor_ids = set(result["sensor_latency_s"])
    if set(dropouts) - sensor_ids or set(clocks) - sensor_ids:
        raise ValueError("dropout_intervals and clock_models must use configured sensor IDs")

    normalized_dropouts: dict[str, list[dict[str, float]]] = {}
    for sensor_id, intervals in dropouts.items():
        normalized = []
        for interval in intervals:
            start, end = interval.get("start_s"), interval.get("end_s")
            if (start is None or end is None or not math.isfinite(start)
                    or not math.isfinite(end) or start < 0 or end <= start):
                raise ValueError(f"invalid dropout interval for {sensor_id}; require 0 <= start_s < end_s")
            normalized.append({"start_s": float(start), "end_s": float(end)})
        normalized_dropouts[sensor_id] = normalized

    normalized_clocks: dict[str, dict[str, float]] = {}
    for sensor_id, model in clocks.items():
        offset = model.get("offset_s", 0.0)
        drift = model.get("drift_ppm", 0.0)
        if not math.isfinite(offset) or not math.isfinite(drift):
            raise ValueError(f"clock model for {sensor_id} must be finite")
        normalized_clocks[sensor_id] = {"offset_s": float(offset), "drift_ppm": float(drift)}

    for frame in result["frames"]:
        now = frame["time_s"]
        for obj in frame["objects"]:
            rows = obj["per_sensor_temporal_observability"]
            for sensor_id, row in rows.items():
                capture = row["capture_time_s"]
                model = normalized_clocks.get(sensor_id, {"offset_s": 0.0, "drift_ppm": 0.0})
                offset = model["offset_s"]
                drift = model["drift_ppm"]
                reported = capture + offset + drift * 1e-6 * capture
                apparent_age = now - reported
                dropout = any(
                    interval["start_s"] <= capture < interval["end_s"]
                    for interval in normalized_dropouts.get(sensor_id, [])
                )
                if dropout:
                    availability = "DROPPED_OUT"
                    timestamp_state = "UNAVAILABLE"
                elif apparent_age < -future_timestamp_tolerance_s:
                    availability = "AVAILABLE"
                    timestamp_state = "CLOCK_AHEAD_INVALID"
                elif apparent_age > max_latency_s + 1e-12:
                    availability = "AVAILABLE"
                    timestamp_state = "STALE"
                else:
                    availability = "AVAILABLE"
                    timestamp_state = "WITHIN_LATENCY_BUDGET"

                geometry_ok = row["geometry_at_capture"] == "GEOMETRICALLY_COVERS_POINT"
                usable = geometry_ok and availability == "AVAILABLE" and timestamp_state == "WITHIN_LATENCY_BUDGET"
                row.update({
                    "sensor_availability": availability,
                    "clock_offset_s": offset,
                    "clock_drift_ppm": drift,
                    "sensor_reported_timestamp_s": round(reported, 9),
                    "apparent_timestamp_age_s": round(apparent_age, 9),
                    "timestamp_integrity": timestamp_state,
                    "dropout_intervals_half_open_s": normalized_dropouts.get(sensor_id, []),
                    "usable_geometric_opportunity": usable,
                    "interpretation": "FAULT_AWARE_GEOMETRY_ONLY_NOT_SENSOR_RETURN_OR_DETECTION",
                })
            contributors = sorted(
                sensor_id for sensor_id, row in rows.items()
                if row["usable_geometric_opportunity"]
            )
            obj["contributing_sensor_ids_within_latency_budget"] = contributors
            obj["temporal_observability"] = (
                "GEOMETRICALLY_COVERED_WITHIN_LATENCY_BUDGET" if contributors else "NOT_ESTABLISHED"
            )
            obj["detection_decision"] = "UNKNOWN"
            obj["risk_assessment"] = "UNKNOWN"
        frame["scene_risk_assessment"] = "UNKNOWN"

    result["fault_model"] = {
        "dropout_intervals_half_open_s": normalized_dropouts,
        "clock_models": normalized_clocks,
        "future_timestamp_tolerance_s": future_timestamp_tolerance_s,
        "clock_equation": "reported = capture + offset_s + drift_ppm * 1e-6 * capture",
        "data_class": "SYNTHETIC_ASSUMPTIONS_NOT_MEASURED_DEVICE_FAULTS",
    }
    result["limitations"].extend([
        "Dropout schedules, clock offsets, drift rates, and future timestamp tolerance are configured synthetic assumptions.",
        "No stochastic packet loss, clock synchronization protocol, oscillator temperature behavior, or hardware clock measurement is modeled.",
        "Fault-aware geometric opportunity is not sensor detection, hazard absence, or safety evidence.",
    ])
    result.pop("scenario_sha256", None)
    canonical = json.dumps(result, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    result["scenario_sha256"] = hashlib.sha256(canonical).hexdigest()
    return result
