"""Deterministic fault-injection and recovery benchmark for AI NOMAD N02.

Scenario outcomes are derived from declared synthetic fault schedules and geometry.
No ML model, human annotation, pseudo-label or physical hardware is used.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any

from .nomad_unified_reliability import assess_n02_unified_reliability

SENSOR_IDS = ("CAM_FRONT", "CAM_REAR", "PROX_RING")
CAMERA_DOMAIN = {"CAMERA_POWER_DOMAIN_ASSUMED": ["CAM_FRONT", "CAM_REAR"]}
DEFAULT_OBJECT = ({
    "object_id": "BENCHMARK_TARGET_01",
    "x_m": 3.0, "y_m": 0.0, "vx_mps": -0.1, "vy_mps": 0.0,
},)


def _sample(time_s: float, states: dict[str, str]) -> dict[str, Any]:
    return {"time_s": float(time_s), "sensor_states": dict(states)}


def _healthy_samples(times: list[float]) -> list[dict[str, Any]]:
    healthy = {sensor_id: "HEALTHY" for sensor_id in SENSOR_IDS}
    return [_sample(time_s, healthy) for time_s in times]


def _first_sensor_rows(frame: dict[str, Any]) -> dict[str, Any]:
    return frame["objects"][0]["per_sensor_temporal_observability"]


def _scenario_specs(times: list[float]) -> list[dict[str, Any]]:
    healthy = _healthy_samples(times)
    faulted_pair = [
        _sample(times[0], {sid: "HEALTHY" for sid in SENSOR_IDS}),
        *[
            _sample(t, {
                "CAM_FRONT": "FAILED" if t >= times[1] else "HEALTHY",
                "CAM_REAR": "FAILED" if t >= times[1] else "HEALTHY",
                "PROX_RING": "HEALTHY",
            }) for t in times[1:]
        ],
    ]
    recovery = [
        _sample(times[0], {"CAM_FRONT": "FAILED", "CAM_REAR": "HEALTHY", "PROX_RING": "HEALTHY"}),
        *[_sample(t, {sid: "HEALTHY" for sid in SENSOR_IDS}) for t in times[1:]],
    ]
    return [
        {"scenario_id": "nominal", "scenario": "healthy", "health": healthy,
         "expected": "NOMINAL_HEALTHY_INPUTS"},
        {"scenario_id": "physical_camera_shutter", "scenario": "camera_shutter_closed", "health": healthy,
         "expected": "CAMERA_GEOMETRY_UNAVAILABLE"},
        {"scenario_id": "physical_camera_power_cut", "scenario": "camera_power_cut", "health": healthy,
         "expected": "CAMERA_GEOMETRY_UNAVAILABLE"},
        {"scenario_id": "sensor_dropout", "scenario": "healthy", "health": healthy,
         "dropout_intervals": {"CAM_FRONT": ({"start_s": times[1], "end_s": times[-1] + 0.01},)},
         "expected": "DROPOUT_SURFACED"},
        {"scenario_id": "clock_ahead", "scenario": "healthy", "health": healthy,
         "clock_models": {"CAM_FRONT": {"offset_s": 1.0, "drift_ppm": 0.0}},
         "expected": "CLOCK_AHEAD_SURFACED"},
        {"scenario_id": "stale_clock", "scenario": "healthy", "health": healthy,
         "clock_models": {"CAM_FRONT": {"offset_s": -1.0, "drift_ppm": 0.0}},
         "expected": "STALE_TIMESTAMP_SURFACED"},
        {"scenario_id": "correlated_camera_fault", "scenario": "healthy", "health": faulted_pair,
         "dependency_domains": CAMERA_DOMAIN, "expected": "COMMON_CAUSE_PATTERN_SURFACED"},
        {"scenario_id": "recovery_after_sensor_failure", "scenario": "healthy", "health": recovery,
         "expected": "RECOVERY_REQUIRES_MANUAL_CONFIRMATION"},
        {"scenario_id": "cross_sensor_disagreement", "scenario": "healthy", "health": healthy,
         "objects": ({"object_id": "NEAR_TARGET", "x_m": 1.0, "y_m": 0.0,
                      "vx_mps": 0.0, "vy_mps": 0.0},),
         "cross_sensor_positions_m": {"CAM_FRONT": [1.0, 0.0], "PROX_RING": [1.4, 0.0]},
         "disagreement_threshold_m": 0.1, "expected": "MEASUREMENT_CONFLICT_SURFACED"},
        {"scenario_id": "stale_health_telemetry", "scenario": "healthy",
         "health": [_sample(times[0], {sid: "HEALTHY" for sid in SENSOR_IDS})],
         "max_health_sample_age_s": 0.1, "expected": "STALE_HEALTH_BECOMES_UNKNOWN"},
    ]


def _evaluate_expected(spec: dict[str, Any], result: dict[str, Any]) -> dict[str, bool]:
    frames = result["frames"]
    all_rows = [_first_sensor_rows(frame) for frame in frames]
    all_sensor_rows = [row for rows in all_rows for row in rows.values()]
    states = [frame["unified_reliability"]["state"] for frame in frames]
    recovery_states = [
        item["recovery_state"]
        for frame in frames
        for item in frame["unified_reliability"]["per_sensor"].values()
    ]
    expected = spec["expected"]
    if expected == "NOMINAL_HEALTHY_INPUTS":
        return {"all_frames_have_healthy_inputs": all(state == "HEALTHY_INPUTS_GEOMETRY_ONLY_NOT_SAFETY" for state in states)}
    if expected == "CAMERA_GEOMETRY_UNAVAILABLE":
        return {
            "camera_geometry_not_claimed": all(
                rows[sid]["geometry_at_capture"] != "GEOMETRICALLY_COVERS_POINT"
                for rows in all_rows for sid in ("CAM_FRONT", "CAM_REAR")
            ),
            "overall_observability_not_established": all(
                state == "GEOMETRIC_OBSERVABILITY_NOT_ESTABLISHED" for state in states
            ),
        }
    if expected == "DROPOUT_SURFACED":
        return {
            "dropout_status_present": any(row["sensor_availability"] == "DROPPED_OUT" for row in all_sensor_rows),
            "unified_temporal_degradation_present": "TEMPORAL_AVAILABILITY_OR_CLOCK_DEGRADED" in states,
        }
    if expected == "CLOCK_AHEAD_SURFACED":
        return {
            "clock_ahead_status_present": any(row["timestamp_integrity"] == "CLOCK_AHEAD_INVALID" for row in all_sensor_rows),
            "unified_temporal_degradation_present": "TEMPORAL_AVAILABILITY_OR_CLOCK_DEGRADED" in states,
        }
    if expected == "STALE_TIMESTAMP_SURFACED":
        return {
            "stale_timestamp_present": any(row["timestamp_integrity"] == "STALE" for row in all_sensor_rows),
            "unified_temporal_degradation_present": "TEMPORAL_AVAILABILITY_OR_CLOCK_DEGRADED" in states,
        }
    if expected == "COMMON_CAUSE_PATTERN_SURFACED":
        return {"common_cause_state_present": "COMMON_CAUSE_OR_CORRELATED_FAULT_PATTERN" in states}
    if expected == "RECOVERY_REQUIRES_MANUAL_CONFIRMATION":
        return {"manual_confirmation_required": "RECOVERY_CRITERIA_MET_MANUAL_CONFIRMATION_REQUIRED" in recovery_states}
    if expected == "MEASUREMENT_CONFLICT_SURFACED":
        return {
            "cross_sensor_conflict_present": "CROSS_SENSOR_EVIDENCE_CONFLICT" in states,
            "risk_remains_unknown": all(frame["scene_risk_assessment"] == "UNKNOWN" for frame in frames),
        }
    if expected == "STALE_HEALTH_BECOMES_UNKNOWN":
        return {"stale_health_unknown": all(
            item["reported_health"] == "UNKNOWN"
            for item in frames[-1]["unified_reliability"]["per_sensor"].values()
        )}
    raise ValueError(f"unknown expected benchmark outcome: {expected}")


def run_n02_fault_injection_benchmark(
    duration_s: float = 1.5,
    time_step_s: float = 0.5,
    max_latency_s: float = 0.25,
    recovery_min_healthy_samples: int = 3,
) -> dict[str, Any]:
    """Run deterministic fault/recovery scenarios and return reproducible checks."""
    for name, value in (("duration_s", duration_s), ("time_step_s", time_step_s),
                        ("max_latency_s", max_latency_s)):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value):
            raise ValueError(f"{name} must be finite")
    if duration_s <= 0 or time_step_s <= 0 or time_step_s > duration_s or max_latency_s < 0:
        raise ValueError("require duration_s > 0, 0 < time_step_s <= duration_s and max_latency_s >= 0")
    if not isinstance(recovery_min_healthy_samples, int) or isinstance(recovery_min_healthy_samples, bool) or recovery_min_healthy_samples < 1:
        raise ValueError("recovery_min_healthy_samples must be an integer >= 1")

    steps = int(math.floor(duration_s / time_step_s + 1e-9))
    times = [round(i * time_step_s, 9) for i in range(steps + 1)]
    if times[-1] < duration_s - 1e-9:
        times.append(round(duration_s, 9))
    cases = []
    for spec in _scenario_specs(times):
        options = {
            "sensor_health_samples": spec["health"],
            "duration_s": duration_s,
            "time_step_s": time_step_s,
            "max_latency_s": max_latency_s,
            "recovery_min_healthy_samples": recovery_min_healthy_samples,
            "max_health_sample_age_s": spec.get("max_health_sample_age_s", 1.0),
            "objects": spec.get("objects", DEFAULT_OBJECT),
        }
        for key in ("dropout_intervals", "clock_models", "dependency_domains",
                    "cross_sensor_positions_m", "disagreement_threshold_m"):
            if key in spec:
                options[key] = spec[key]
        result = assess_n02_unified_reliability(scenario=spec["scenario"], **options)
        checks = _evaluate_expected(spec, result)
        passed = bool(checks) and all(checks.values())
        cases.append({
            "scenario_id": spec["scenario_id"],
            "injected_fault_or_condition": spec["expected"],
            "status": "PASS" if passed else "FAIL",
            "checks": checks,
            "frame_states": [frame["unified_reliability"]["state"] for frame in result["frames"]],
            "frame_evidence": [{
                "time_s": frame["time_s"],
                "unified_state": frame["unified_reliability"]["state"],
                "geometric_observability": frame["unified_reliability"]["geometric_observability"],
                "per_sensor": {
                    sid: {
                        "health": item["reported_health"],
                        "recovery_state": item["recovery_state"],
                        "temporal_state": item["temporal_state"],
                        "availability": _first_sensor_rows(frame)[sid]["sensor_availability"],
                        "timestamp_integrity": _first_sensor_rows(frame)[sid]["timestamp_integrity"],
                        "geometry_at_capture": _first_sensor_rows(frame)[sid]["geometry_at_capture"],
                    }
                    for sid, item in frame["unified_reliability"]["per_sensor"].items()
                },
                "scene_risk": frame["scene_risk_assessment"],
            } for frame in result["frames"]],
            "risk_and_detection_policy": "UNKNOWN",
            "scenario_sha256": result["scenario_sha256"],
        })
    summary = {
        "schema_version": 1,
        "benchmark_id": "AI_NOMAD_N02_FAULT_INJECTION_RECOVERY_V1",
        "data_class": "SYNTHETIC",
        "scenario_count": len(cases),
        "passed_scenarios": sum(case["status"] == "PASS" for case in cases),
        "failed_scenarios": sum(case["status"] == "FAIL" for case in cases),
        "overall_status": "PASS" if all(case["status"] == "PASS" for case in cases) else "FAIL",
        "configuration": {
            "duration_s": duration_s, "time_step_s": time_step_s,
            "max_latency_s": max_latency_s,
            "recovery_min_healthy_samples": recovery_min_healthy_samples,
        },
        "cases": cases,
        "ground_truth_policy": {
            "source": "declared_fault_injection_schedule_and_deterministic_2d_geometry",
            "human_annotation": False,
            "manual_label_correction": False,
            "pseudo_labels": False,
            "ai_predictions_used_as_ground_truth": False,
            "training_authorized": False,
        },
        "limitations": [
            "Synthetic deterministic schedules only; no stochastic fault rates or physical fault injection.",
            "Health reports, clock offsets, dropout intervals and shared dependency domains are configured assumptions.",
            "2D geometry and idealized sensors are not calibrated hardware models.",
            "Benchmark checks evidence-state behavior, not hazard-detection accuracy or product safety.",
            "A PASS is limited to these software fixtures and does not imply physical validation.",
        ],
    }
    canonical = json.dumps(summary, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    summary["benchmark_sha256"] = hashlib.sha256(canonical).hexdigest()
    return summary
