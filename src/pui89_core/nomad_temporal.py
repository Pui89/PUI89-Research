"""Temporal 2D observability extension for AI NOMAD N02.

Models timestamp age and moving circular occluders at sensor acquisition time.
This is deterministic geometry only: no sensor returns, noise, detection, or safety.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any

from .nomad_geometry import (
    _point_sensor_geometry,
    _sector_for_bearing,
    build_scenario,
)

DEFAULT_OBJECTS = (
    {"object_id": "TEMPORAL_FRONT_01", "x_m": 3.0, "y_m": 0.0,
     "vx_mps": -0.4, "vy_mps": 0.0},
)
DEFAULT_MOVING_OCCLUDERS = (
    {"occluder_id": "CROSSING_PANEL_01", "x_m": 1.2, "y_m": -1.0,
     "vx_mps": 0.0, "vy_mps": 0.5, "radius_m": 0.35},
)


def _validate_vector(name: str, values: list[float], length: int) -> None:
    if len(values) != length or any(not math.isfinite(v) for v in values):
        raise ValueError(f"{name} must contain {length} finite values")


def simulate_temporal_observability(
    scenario: str = "healthy",
    duration_s: float = 3.0,
    time_step_s: float = 0.5,
    sensor_latency_s: dict[str, float] | None = None,
    max_latency_s: float = 0.25,
    objects: tuple[dict[str, Any], ...] = DEFAULT_OBJECTS,
    moving_occluders: tuple[dict[str, Any], ...] = DEFAULT_MOVING_OCCLUDERS,
) -> dict[str, Any]:
    """Evaluate geometric coverage at acquisition time and report timestamp staleness.

    A frame at t uses sensor acquisition time t-latency. Object and occluder
    positions are both evaluated at that acquisition time. Current object GT
    is also emitted so temporal displacement is measurable without pretending
    the stale observation is a current detection.
    """
    if not math.isfinite(duration_s) or duration_s <= 0:
        raise ValueError("duration_s must be finite and > 0")
    if not math.isfinite(time_step_s) or time_step_s <= 0 or time_step_s > duration_s:
        raise ValueError("time_step_s must be finite, > 0, and <= duration_s")
    if not math.isfinite(max_latency_s) or max_latency_s < 0:
        raise ValueError("max_latency_s must be finite and >= 0")
    if not objects:
        raise ValueError("at least one object is required")
    for obj in objects:
        for key in ("x_m", "y_m", "vx_mps", "vy_mps"):
            if key not in obj or not math.isfinite(obj[key]):
                raise ValueError(f"object {obj.get('object_id', '<unknown>')} requires finite {key}")
    for occ in moving_occluders:
        for key in ("x_m", "y_m", "vx_mps", "vy_mps", "radius_m"):
            if key not in occ or not math.isfinite(occ[key]):
                raise ValueError(f"occluder {occ.get('occluder_id', '<unknown>')} requires finite {key}")
        if occ["radius_m"] <= 0:
            raise ValueError("moving occluder radius_m must be > 0")

    scene = build_scenario(scenario)
    latencies = sensor_latency_s or {}
    known_ids = {s["sensor_id"] for s in scene["sensors"]}
    if set(latencies) - known_ids:
        raise ValueError("sensor_latency_s contains an unknown sensor_id")
    for sensor_id, latency in latencies.items():
        if not math.isfinite(latency) or latency < 0:
            raise ValueError(f"latency for {sensor_id} must be finite and >= 0")

    steps = int(math.floor(duration_s / time_step_s + 1e-9))
    times = [round(i * time_step_s, 9) for i in range(steps + 1)]
    if times[-1] < duration_s - 1e-9:
        times.append(round(duration_s, 9))

    frames = []
    for now in times:
        object_rows = []
        for obj in objects:
            current = (obj["x_m"] + obj["vx_mps"] * now,
                       obj["y_m"] + obj["vy_mps"] * now)
            per_sensor = {}
            for sensor in scene["sensors"]:
                sid = sensor["sensor_id"]
                latency = latencies.get(sid, 0.0)
                capture_time = max(0.0, now - latency)
                age = now - capture_time
                observed = (obj["x_m"] + obj["vx_mps"] * capture_time,
                            obj["y_m"] + obj["vy_mps"] * capture_time)
                occluders_at_capture = [
                    {"x_m": occ["x_m"] + occ["vx_mps"] * capture_time,
                     "y_m": occ["y_m"] + occ["vy_mps"] * capture_time,
                     "radius_m": occ["radius_m"]}
                    for occ in moving_occluders
                ]
                geometry = _point_sensor_geometry(
                    sensor, observed, scene["privacy_state"], occluders_at_capture
                )
                if age > max_latency_s + 1e-12:
                    timestamp_state = "STALE"
                else:
                    timestamp_state = "WITHIN_LATENCY_BUDGET"
                usable = geometry == "GEOMETRICALLY_COVERS_POINT" and timestamp_state == "WITHIN_LATENCY_BUDGET"
                per_sensor[sid] = {
                    "capture_time_s": round(capture_time, 9),
                    "timestamp_age_s": round(age, 9),
                    "timestamp_state": timestamp_state,
                    "geometry_at_capture": geometry,
                    "usable_geometric_opportunity": usable,
                    "interpretation": "GEOMETRY_ONLY_NOT_SENSOR_RETURN_OR_DETECTION",
                }
            contributors = sorted(
                sid for sid, row in per_sensor.items()
                if row["usable_geometric_opportunity"]
            )
            current_distance = math.hypot(*current)
            bearing = math.degrees(math.atan2(current[1], current[0])) % 360.0
            object_rows.append({
                "object_id": obj["object_id"],
                "current_ground_truth_position_m": [round(current[0], 6), round(current[1], 6)],
                "current_ground_truth_sector": _sector_for_bearing(bearing),
                "current_ground_truth_distance_m": round(current_distance, 6),
                "per_sensor_temporal_observability": per_sensor,
                "contributing_sensor_ids_within_latency_budget": contributors,
                "temporal_observability": "GEOMETRICALLY_COVERED_WITHIN_LATENCY_BUDGET" if contributors else "NOT_ESTABLISHED",
                "detection_decision": "UNKNOWN",
                "risk_assessment": "UNKNOWN",
            })
        frames.append({"time_s": now, "objects": object_rows,
                       "scene_risk_assessment": "UNKNOWN"})

    result = {
        "schema_version": 1,
        "data_class": "SYNTHETIC",
        "scenario_id": scenario,
        "duration_s": duration_s,
        "time_step_s": time_step_s,
        "max_latency_s": max_latency_s,
        "sensor_latency_s": {s["sensor_id"]: latencies.get(s["sensor_id"], 0.0) for s in scene["sensors"]},
        "moving_occluders": [dict(item) for item in moving_occluders],
        "frames": frames,
        "ground_truth_policy": {
            "source": "deterministic_trajectory_sensor_configuration_and_moving_occluder_geometry",
            "human_annotation": False,
            "manual_label_correction": False,
            "pseudo_labels": False,
            "ai_predictions_used_as_ground_truth": False,
        },
        "limitations": [
            "2D constant-velocity point-object and circular-occluder geometry only.",
            "Latency is a configured timestamp age, not measured device/network latency.",
            "Sensor samples are not simulated; no noise, dropout process, clock drift, or detection model is included.",
            "Occluders are evaluated at acquisition time; no image formation or physical calibration is modeled.",
            "Geometric opportunity is not evidence of detection, hazard absence, or safety.",
            "All detection and risk decisions remain UNKNOWN; synthetic records are not training-authorized.",
        ],
    }
    canonical = json.dumps(result, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    result["scenario_sha256"] = hashlib.sha256(canonical).hexdigest()
    return result
