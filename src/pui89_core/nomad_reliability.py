"""Compatibility base for deterministic sensor-evidence observability.

This module provides software-level timestamp, availability and geometry
eligibility records consumed by the unified reliability wrapper. It does not
infer hazards, prove physical sensor health, establish ground truth, or validate
the current AI NOMAD N02 thermal-research scope.
"""
from __future__ import annotations

import math
from typing import Any

DEFAULT_SENSOR_IDS = ("CAM_FRONT", "CAM_REAR", "PROX_RING")


def _finite_number(value: Any, name: str, *, minimum: float | None = None) -> float:
    if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    result = float(value)
    if minimum is not None and result < minimum:
        raise ValueError(f"{name} must be >= {minimum}")
    return result


def assess_n02_evidence_reliability(
    sensor_health_states: dict[str, str] | None = None,
    cross_sensor_positions_m: dict[str, list[float] | tuple[float, float]] | None = None,
    disagreement_threshold_m: float = 0.5,
    duration_s: float = 1.0,
    time_step_s: float = 0.5,
    clock_models: dict[str, dict[str, float]] | None = None,
    sensor_latency_s: dict[str, float] | None = None,
    clock_error_budget_s: float = 0.1,
    geometry_coverage: dict[str, bool] | None = None,
    **options: Any,
) -> dict[str, Any]:
    """Build deterministic per-frame sensor eligibility, without hazard inference.

    The function intentionally treats caller-supplied health/clock/geometry
    declarations as configuration, not independently measured truth.
    """
    duration = _finite_number(duration_s, "duration_s", minimum=0.0)
    step = _finite_number(time_step_s, "time_step_s")
    if step <= 0:
        raise ValueError("time_step_s must be > 0")
    threshold = _finite_number(disagreement_threshold_m, "disagreement_threshold_m", minimum=0.0)
    clock_budget = _finite_number(clock_error_budget_s, "clock_error_budget_s", minimum=0.0)

    if sensor_health_states is not None and not isinstance(sensor_health_states, dict):
        raise ValueError("sensor_health_states must be a mapping")
    if cross_sensor_positions_m is not None and not isinstance(cross_sensor_positions_m, dict):
        raise ValueError("cross_sensor_positions_m must be a mapping")
    if clock_models is not None and not isinstance(clock_models, dict):
        raise ValueError("clock_models must be a mapping")
    if sensor_latency_s is not None and not isinstance(sensor_latency_s, dict):
        raise ValueError("sensor_latency_s must be a mapping")
    if geometry_coverage is not None and not isinstance(geometry_coverage, dict):
        raise ValueError("geometry_coverage must be a mapping")

    sensor_ids = set(DEFAULT_SENSOR_IDS)
    for mapping in (sensor_health_states, cross_sensor_positions_m, clock_models,
                    sensor_latency_s, geometry_coverage):
        if mapping:
            sensor_ids.update(str(key) for key in mapping)
    ordered_ids = sorted(sensor_ids)

    latency = {}
    for sid in ordered_ids:
        value = (sensor_latency_s or {}).get(sid, 0.0)
        latency[sid] = _finite_number(value, f"sensor_latency_s[{sid}]", minimum=0.0)

    models: dict[str, tuple[float, float]] = {}
    for sid in ordered_ids:
        model = (clock_models or {}).get(sid, {})
        if not isinstance(model, dict):
            raise ValueError(f"clock_models[{sid}] must be a mapping")
        offset = _finite_number(model.get("offset_s", 0.0), f"clock_models[{sid}].offset_s")
        drift = _finite_number(model.get("drift_ppm", 0.0), f"clock_models[{sid}].drift_ppm")
        models[sid] = (offset, drift)

    frame_count = int(math.floor(duration / step + 1e-12)) + 1
    if frame_count > 10000:
        raise ValueError("requested temporal grid exceeds 10000 frames")
    times = [round(index * step, 9) for index in range(frame_count)]
    if not times or times[-1] < duration - 1e-9:
        times.append(round(duration, 9))

    frames = []
    for now in times:
        temporal = {}
        for sid in ordered_ids:
            offset, drift = models[sid]
            clock_error = abs(offset + drift * 1e-6 * now)
            timestamp_state = (
                "WITHIN_LATENCY_BUDGET"
                if clock_error <= clock_budget + 1e-12
                else "OUTSIDE_LATENCY_BUDGET"
            )
            available = (geometry_coverage or {}).get(sid, True)
            temporal[sid] = {
                "sensor_availability": "AVAILABLE",
                "timestamp_integrity": timestamp_state,
                "clock_error_estimate_s": round(clock_error, 9),
                "clock_error_budget_s": clock_budget,
                "sensor_latency_s": latency[sid],
                "geometry_at_capture": (
                    "GEOMETRICALLY_COVERS_POINT" if available
                    else "DOES_NOT_GEOMETRICALLY_COVER_POINT"
                ),
                "configuration_source": "CALLER_SUPPLIED_OR_DEFAULT_NOT_INDEPENDENTLY_MEASURED",
            }
        obj = {
            "object_id": "SYNTHETIC_REFERENCE_OBJECT",
            "per_sensor_temporal_observability": temporal,
            "sensor_evidence_reliability": {
                "state": "INSUFFICIENT_EVIDENCE",
                "eligible_sensor_count": 0,
                "cross_sensor_consistency": {
                    "state": "NOT_ASSESSED_INSUFFICIENT_INDEPENDENT_MEASUREMENTS",
                    "measurement_sensor_ids": [],
                    "pairwise_comparisons": [],
                    "threshold_m": threshold,
                    "interpretation": "POSITION_AGREEMENT_ONLY_NOT_GROUND_TRUTH_OR_DETECTION",
                },
            },
            "risk_assessment": "UNKNOWN",
            "detection_decision": "UNKNOWN",
        }
        frames.append({
            "time_s": now,
            "objects": [obj],
            "scene_risk_assessment": "UNKNOWN",
        })

    return {
        "sensor_latency_s": latency,
        "frames": frames,
        "limitations": [
            "Sensor availability, clock models, geometry coverage and latency are caller-supplied configuration unless independently instrumented.",
            "Temporal eligibility is not proof of sensor correctness, calibration, physical ground truth or hazard detection.",
            "Cross-sensor position agreement is not independent ground truth and cannot establish safety.",
            "This compatibility helper does not implement the AI NOMAD N02 thermal degradation research method.",
        ],
        "scenario_metadata": {
            "sensor_ids": ordered_ids,
            "duration_s": duration,
            "time_step_s": step,
            "disagreement_threshold_m": threshold,
            "unused_options": sorted(options),
        },
    }
