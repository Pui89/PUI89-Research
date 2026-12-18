"""Model-agnostic sensor health, evidence decision and action safety controls.

This module is deterministic scaffolding only. It does not detect real hazards,
certify safety, or control hardware.
"""
from __future__ import annotations

from math import isfinite
from typing import Any, Mapping, Sequence

HEALTH_STATES = {"HEALTHY", "DEGRADED", "UNAVAILABLE", "UNKNOWN"}
DECISION_STATES = {
    "HAZARD_SUPPORTED",
    "NO_HAZARD_SUPPORTED",
    "UNKNOWN",
}


def assess_sensor(
    sample: Mapping[str, Any] | None,
    *,
    now: float,
    max_age_seconds: float,
    minimum: float | None = None,
    maximum: float | None = None,
) -> dict[str, Any]:
    """Assess one numeric sensor sample without inferring hazard absence."""
    if sample is None:
        return {"status": "UNAVAILABLE", "reasons": ["missing_sample"]}
    try:
        value = float(sample["value"])
        timestamp = float(sample["timestamp"])
        now_value = float(now)
        max_age = float(max_age_seconds)
    except (KeyError, TypeError, ValueError):
        return {"status": "UNKNOWN", "reasons": ["invalid_or_incomplete_sample"]}
    if not all(isfinite(x) for x in (value, timestamp, now_value, max_age)):
        return {"status": "UNKNOWN", "reasons": ["non_finite_input"]}
    if max_age < 0 or now_value < timestamp:
        return {"status": "UNKNOWN", "reasons": ["invalid_time_window"]}
    age = now_value - timestamp
    if age > max_age:
        return {"status": "DEGRADED", "reasons": ["stale_sample"], "age_seconds": age}
    if minimum is not None and value < minimum:
        return {"status": "DEGRADED", "reasons": ["below_physical_range"], "value": value}
    if maximum is not None and value > maximum:
        return {"status": "DEGRADED", "reasons": ["above_physical_range"], "value": value}
    return {"status": "HEALTHY", "reasons": [], "age_seconds": age, "value": value}


def assess_sensor_set(
    samples: Mapping[str, Mapping[str, Any] | None],
    *,
    now: float,
    max_age_seconds: float,
    ranges: Mapping[str, tuple[float | None, float | None]] | None = None,
) -> dict[str, dict[str, Any]]:
    """Return independent health states; never merge health with hazard evidence."""
    ranges = ranges or {}
    result: dict[str, dict[str, Any]] = {}
    for sensor_id, sample in samples.items():
        low, high = ranges.get(sensor_id, (None, None))
        result[sensor_id] = assess_sensor(
            sample, now=now, max_age_seconds=max_age_seconds,
            minimum=low, maximum=high,
        )
    return result


def decide_hazard(
    *,
    hazard_supported: bool | None,
    source_sensor_ids: Sequence[str],
    sensor_health: Mapping[str, Mapping[str, Any]],
    minimum_healthy_sources: int = 1,
) -> dict[str, Any]:
    """Apply explicit three-way semantics; this is not a calibrated classifier."""
    if minimum_healthy_sources < 1:
        raise ValueError("minimum_healthy_sources must be at least 1")
    healthy_sources = [
        sensor_id for sensor_id in set(source_sensor_ids)
        if sensor_health.get(sensor_id, {}).get("status") == "HEALTHY"
    ]
    if hazard_supported is True and healthy_sources:
        state = "HAZARD_SUPPORTED"
        reason = "positive_hazard_evidence_from_healthy_source"
    elif hazard_supported is False and len(healthy_sources) >= minimum_healthy_sources:
        state = "NO_HAZARD_SUPPORTED"
        reason = "sufficient_healthy_sources_without_supporting_evidence"
    else:
        state = "UNKNOWN"
        reason = "insufficient_or_unreliable_evidence"
    return {
        "decision": state,
        "reason": reason,
        "healthy_source_count": len(healthy_sources),
        "healthy_source_ids": sorted(healthy_sources),
        "is_safety_guarantee": False,
    }


def authorize_action(
    *,
    proposed_action: str,
    decision: str,
    manual_confirmation: bool = False,
    actuator_enable: bool = False,
) -> dict[str, Any]:
    """Fail-closed action gate. No actuator action is enabled by default."""
    if decision not in DECISION_STATES:
        raise ValueError("unknown decision state")
    if proposed_action in {"notify", "request_human_confirmation"}:
        return {"status": "ALLOWED", "action": proposed_action, "actuator_command": False}
    if decision == "UNKNOWN":
        return {"status": "BLOCKED", "reason": "unknown_evidence_state", "actuator_command": False}
    if not actuator_enable:
        return {"status": "BLOCKED", "reason": "actuator_control_disabled", "actuator_command": False}
    if not manual_confirmation:
        return {"status": "BLOCKED", "reason": "manual_confirmation_required", "actuator_command": False}
    return {
        "status": "REQUIRES_EXTERNAL_VERIFIED_INTERLOCK",
        "reason": "software_gate_is_not_a_hardware_safety_system",
        "actuator_command": False,
    }
