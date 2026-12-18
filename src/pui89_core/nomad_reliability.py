"""Evidence-gated sensor health and cross-sensor consistency for AI NOMAD N02.

This module combines explicitly supplied health/measurement evidence with the
existing synthetic geometry and timestamp fault fixture. It does not infer
sensor health from geometry and never converts agreement into hazard detection.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any

from .nomad_faults import simulate_fault_aware_temporal_observability
from .nomad_temporal import DEFAULT_OBJECTS
from .nomad_common_cause import assess_common_cause_faults

HEALTH_STATES = {"HEALTHY", "DEGRADED", "FAILED", "UNKNOWN"}


def _validate_position(sensor_id: str, position: list[float] | tuple[float, float]) -> tuple[float, float]:
    if len(position) != 2 or any(not math.isfinite(v) for v in position):
        raise ValueError(f"cross_sensor_positions_m[{sensor_id}] must contain two finite coordinates")
    return float(position[0]), float(position[1])


def _pairwise_disagreement(positions: dict[str, tuple[float, float]], threshold_m: float) -> dict[str, Any]:
    ids = sorted(positions)
    pairs = []
    for index, first in enumerate(ids):
        for second in ids[index + 1:]:
            distance = math.hypot(
                positions[first][0] - positions[second][0],
                positions[first][1] - positions[second][1],
            )
            pairs.append({
                "sensor_a": first,
                "sensor_b": second,
                "separation_m": round(distance, 9),
                "exceeds_threshold": distance > threshold_m,
            })
    if len(ids) < 2:
        state = "NOT_ASSESSED_INSUFFICIENT_INDEPENDENT_MEASUREMENTS"
    elif any(pair["exceeds_threshold"] for pair in pairs):
        state = "DISAGREEMENT_DETECTED"
    else:
        state = "NO_DISAGREEMENT_WITHIN_CONFIGURED_THRESHOLD"
    return {
        "state": state,
        "measurement_sensor_ids": ids,
        "pairwise_comparisons": pairs,
        "threshold_m": threshold_m,
        "interpretation": "POSITION_AGREEMENT_ONLY_NOT_GROUND_TRUTH_OR_DETECTION",
    }


def assess_n02_evidence_reliability(
    scenario: str = "healthy",
    duration_s: float = 3.0,
    time_step_s: float = 0.5,
    sensor_latency_s: dict[str, float] | None = None,
    max_latency_s: float = 0.25,
    dropout_intervals: dict[str, tuple[dict[str, float], ...]] | None = None,
    clock_models: dict[str, dict[str, float]] | None = None,
    future_timestamp_tolerance_s: float = 0.02,
    sensor_health_states: dict[str, str] | None = None,
    cross_sensor_positions_m: dict[str, list[float] | tuple[float, float]] | None = None,
    disagreement_threshold_m: float = 0.5,
    objects: tuple[dict[str, Any], ...] = DEFAULT_OBJECTS,
    dependency_domains: dict[str, tuple[str, ...] | list[str]] | None = None,
    sensor_fault_samples: list[dict[str, Any]] | None = None,
    common_cause_events: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Build a conservative evidence gate for each synthetic frame/object.

    Sensor health defaults to UNKNOWN. Cross-sensor consistency is assessed
    only from explicitly supplied independent position measurements; geometry
    alone is never treated as a measurement. Position samples are a single
    supplied snapshot reused for each frame and are marked as caller-provided.
    """
    if not math.isfinite(disagreement_threshold_m) or disagreement_threshold_m < 0:
        raise ValueError("disagreement_threshold_m must be finite and >= 0")

    result = simulate_fault_aware_temporal_observability(
        scenario=scenario,
        duration_s=duration_s,
        time_step_s=time_step_s,
        sensor_latency_s=sensor_latency_s,
        max_latency_s=max_latency_s,
        dropout_intervals=dropout_intervals,
        clock_models=clock_models,
        future_timestamp_tolerance_s=future_timestamp_tolerance_s,
        objects=objects,
    )
    sensor_ids = set(result["sensor_latency_s"])
    health = sensor_health_states or {}
    positions_raw = cross_sensor_positions_m or {}
    if set(health) - sensor_ids or set(positions_raw) - sensor_ids:
        raise ValueError("health and measurement inputs must use configured sensor IDs")
    invalid_health = {sid: state for sid, state in health.items() if state not in HEALTH_STATES}
    if invalid_health:
        raise ValueError(f"invalid sensor health states: {invalid_health}")
    positions = {sid: _validate_position(sid, point) for sid, point in positions_raw.items()}

    for frame in result["frames"]:
        for obj in frame["objects"]:
            per_sensor = obj["per_sensor_temporal_observability"]
            usable_positions: dict[str, tuple[float, float]] = {}
            sensor_assessments = {}
            for sensor_id, row in per_sensor.items():
                health_state = health.get(sensor_id, "UNKNOWN")
                checks = {
                    "health": health_state,
                    "availability": row["sensor_availability"],
                    "timestamp_integrity": row["timestamp_integrity"],
                    "geometric_coverage": row["geometry_at_capture"],
                }
                reasons = []
                if health_state != "HEALTHY":
                    reasons.append("HEALTH_NOT_CONFIRMED_HEALTHY")
                if row["sensor_availability"] != "AVAILABLE":
                    reasons.append("SENSOR_NOT_AVAILABLE")
                if row["timestamp_integrity"] != "WITHIN_LATENCY_BUDGET":
                    reasons.append("TIMESTAMP_NOT_VALID_WITHIN_BUDGET")
                if row["geometry_at_capture"] != "GEOMETRICALLY_COVERS_POINT":
                    reasons.append("GEOMETRIC_COVERAGE_NOT_ESTABLISHED")
                eligible = not reasons
                if eligible and sensor_id in positions:
                    usable_positions[sensor_id] = positions[sensor_id]
                sensor_assessments[sensor_id] = {
                    "input_checks": checks,
                    "eligible_for_supplied_measurement_comparison": eligible and sensor_id in positions,
                    "measurement_supplied": sensor_id in positions,
                    "exclusion_reasons": reasons + (
                        [] if sensor_id in positions else ["NO_INDEPENDENT_POSITION_MEASUREMENT_SUPPLIED"]
                    ),
                }

            consistency = _pairwise_disagreement(usable_positions, disagreement_threshold_m)
            eligible_count = sum(
                item["eligible_for_supplied_measurement_comparison"]
                for item in sensor_assessments.values()
            )
            if consistency["state"] == "DISAGREEMENT_DETECTED":
                overall = "SENSOR_EVIDENCE_CONFLICT"
            elif eligible_count >= 2 and consistency["state"] == "NO_DISAGREEMENT_WITHIN_CONFIGURED_THRESHOLD":
                overall = "MULTI_SENSOR_EVIDENCE_WITHIN_CONFIGURED_TOLERANCE"
            elif eligible_count == 1:
                overall = "LIMITED_SINGLE_SENSOR_EVIDENCE"
            else:
                overall = "INSUFFICIENT_EVIDENCE"

            obj["sensor_evidence_reliability"] = {
                "state": overall,
                "per_sensor": sensor_assessments,
                "cross_sensor_consistency": consistency,
                "eligible_sensor_count": eligible_count,
                "health_input_policy": "UNSPECIFIED_SENSOR_HEALTH_DEFAULTS_TO_UNKNOWN",
                "measurement_input_policy": "ONLY_EXPLICIT_CALLER_SUPPLIED_POSITIONS_ARE_COMPARED",
                "interpretation": "EVIDENCE_QUALITY_GATE_ONLY_NOT_HAZARD_CLASSIFICATION",
            }
            # Agreement is not detection; disagreement does not establish a hazard.
            obj["detection_decision"] = "UNKNOWN"
            obj["risk_assessment"] = "UNKNOWN"
        frame["scene_risk_assessment"] = "UNKNOWN"

    if (dependency_domains is None) != (sensor_fault_samples is None):
        raise ValueError("dependency_domains and sensor_fault_samples must be supplied together")
    if common_cause_events is not None and dependency_domains is None:
        raise ValueError("common_cause_events require dependency_domains and sensor_fault_samples")
    if dependency_domains is not None and sensor_fault_samples is not None:
        result["common_cause_fault_assessment"] = assess_common_cause_faults(
            sensor_fault_samples=sensor_fault_samples,
            dependency_domains=dependency_domains,
            common_cause_events=common_cause_events,
        )

    result["evidence_reliability_policy"] = {
        "sensor_health_states": {sid: health.get(sid, "UNKNOWN") for sid in sorted(sensor_ids)},
        "cross_sensor_positions_m": {sid: list(positions[sid]) for sid in sorted(positions)},
        "disagreement_threshold_m": disagreement_threshold_m,
        "unprovided_health": "UNKNOWN",
        "unprovided_measurements": "NOT_ASSESSED",
        "no_ai_prediction_as_ground_truth": True,
        "no_human_annotation_or_pseudo_labels": True,
    }
    result["limitations"].extend([
        "Sensor health states are caller-supplied assumptions; no health diagnostic algorithm or physical sensor telemetry is implemented.",
        "Cross-sensor comparison uses only explicitly supplied 2D position snapshots; no association, calibration, coordinate transform, or measurement uncertainty model is included.",
        "A lack of disagreement is not proof of correctness; sensors may share common-cause errors.",
        "Evidence gate states are not calibrated confidence, detection, hazard classification, or safety guarantees.",
    ])
    result.pop("scenario_sha256", None)
    canonical = json.dumps(result, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    result["scenario_sha256"] = hashlib.sha256(canonical).hexdigest()
    return result
