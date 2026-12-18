"""Unified reliability, fault correlation, timestamp and recovery gate for AI NOMAD N02."""
from __future__ import annotations
import hashlib
import json
import math
from typing import Any
from .nomad_reliability import assess_n02_evidence_reliability
from .nomad_common_cause import assess_common_cause_faults

VALID_HEALTH_STATES = {"HEALTHY", "DEGRADED", "FAILED", "UNKNOWN"}

def _normalize_health_samples(samples: list[dict[str, Any]], sensor_ids: set[str]) -> list[dict[str, Any]]:
    if not isinstance(samples, list) or not samples:
        raise ValueError("sensor_health_samples must be a non-empty list")
    rows, seen = [], set()
    for sample in samples:
        if not isinstance(sample, dict) or not isinstance(sample.get("sensor_states"), dict):
            raise ValueError("each health sample must contain sensor_states")
        timestamp = sample.get("time_s")
        if not isinstance(timestamp, (int, float)) or isinstance(timestamp, bool):
            raise ValueError("health sample time_s must be numeric")
        if not math.isfinite(timestamp) or timestamp < 0 or timestamp in seen:
            raise ValueError("health sample timestamps must be unique and >= 0")
        seen.add(timestamp)
        supplied = sample["sensor_states"]
        unknown_ids = set(supplied) - sensor_ids
        if unknown_ids:
            raise ValueError(f"unknown sensor IDs in health samples: {sorted(unknown_ids)}")
        invalid = {sid: state for sid, state in supplied.items() if state not in VALID_HEALTH_STATES}
        if invalid:
            raise ValueError(f"invalid sensor health states: {invalid}")
        rows.append({"time_s": float(timestamp),
                     "sensor_states": {sid: supplied.get(sid, "UNKNOWN") for sid in sorted(sensor_ids)}})
    return sorted(rows, key=lambda row: row["time_s"])

def _health_at_time(sensor_id: str, now: float, samples: list[dict[str, Any]],
                    recovery_min_healthy_samples: int, max_health_sample_age_s: float) -> dict[str, Any]:
    history = [row for row in samples if row["time_s"] <= now + 1e-12]
    if not history:
        return {"reported_health": "UNKNOWN", "recovery_state": "NOT_ASSESSED_NO_HEALTH_SAMPLE",
                "consecutive_healthy_samples": 0, "last_fault_time_s": None}
    raw_current = history[-1]["sensor_states"][sensor_id]
    sample_age = max(0.0, now - history[-1]["time_s"])
    current = raw_current if sample_age <= max_health_sample_age_s else "UNKNOWN"
    last_fault = None
    for row in history:
        if row["sensor_states"][sensor_id] in {"DEGRADED", "FAILED"}:
            last_fault = row["time_s"]
    streak = 0
    if current == "HEALTHY":
        for row in reversed(history):
            if row["sensor_states"][sensor_id] == "HEALTHY":
                streak += 1
            else:
                break
    if current == "FAILED":
        recovery = "FAULTED_FAILED"
    elif current == "DEGRADED":
        recovery = "FAULTED_DEGRADED"
    elif current == "UNKNOWN":
        recovery = "STALE_HEALTH_TELEMETRY" if raw_current != "UNKNOWN" else "UNKNOWN_HEALTH"
    elif last_fault is None:
        recovery = "HEALTHY_NO_PRIOR_FAULT_IN_SUPPLIED_HISTORY"
    elif streak < recovery_min_healthy_samples:
        recovery = "RECOVERY_PENDING"
    else:
        recovery = "RECOVERY_CRITERIA_MET_MANUAL_CONFIRMATION_REQUIRED"
    return {"reported_health": current, "recovery_state": recovery,
            "consecutive_healthy_samples": streak, "last_fault_time_s": last_fault,
            "latest_health_sample_time_s": history[-1]["time_s"],
            "health_sample_age_s": sample_age,
            "raw_reported_health_before_freshness_check": raw_current,
            "max_health_sample_age_s": max_health_sample_age_s,
            "recovery_min_healthy_samples": recovery_min_healthy_samples}

def assess_n02_unified_reliability(
    sensor_health_samples: list[dict[str, Any]],
    dependency_domains: dict[str, list[str] | tuple[str, ...]] | None = None,
    common_cause_events: list[dict[str, Any]] | None = None,
    recovery_min_healthy_samples: int = 3,
    max_health_sample_age_s: float = 1.0,
    sensor_health_states: dict[str, str] | None = None,
    cross_sensor_positions_m: dict[str, list[float] | tuple[float, float]] | None = None,
    disagreement_threshold_m: float = 0.5,
    **temporal_options: Any,
) -> dict[str, Any]:
    """Combine temporal evidence, health history, disagreement, shared faults and recovery."""
    if not isinstance(recovery_min_healthy_samples, int) or isinstance(recovery_min_healthy_samples, bool) or recovery_min_healthy_samples < 1:
        raise ValueError("recovery_min_healthy_samples must be an integer >= 1")
    if not isinstance(max_health_sample_age_s, (int, float)) or isinstance(max_health_sample_age_s, bool) or not math.isfinite(max_health_sample_age_s) or max_health_sample_age_s < 0:
        raise ValueError("max_health_sample_age_s must be finite and >= 0")
    if common_cause_events is not None and dependency_domains is None:
        raise ValueError("common_cause_events require dependency_domains")
    base = assess_n02_evidence_reliability(
        sensor_health_states=sensor_health_states,
        cross_sensor_positions_m=cross_sensor_positions_m,
        disagreement_threshold_m=disagreement_threshold_m,
        **temporal_options,
    )
    sensor_ids = set(base["sensor_latency_s"])
    health_samples = _normalize_health_samples(sensor_health_samples, sensor_ids)
    common_cause = None
    if dependency_domains is not None:
        common_cause = assess_common_cause_faults(
            sensor_fault_samples=health_samples,
            dependency_domains=dependency_domains,
            common_cause_events=common_cause_events,
        )
    for frame in base["frames"]:
        now = frame["time_s"]
        per_sensor = frame["objects"][0]["per_sensor_temporal_observability"]
        health_by_sensor = {}
        for sensor_id, temporal in per_sensor.items():
            health = _health_at_time(sensor_id, now, health_samples, recovery_min_healthy_samples, max_health_sample_age_s)
            temporal_ok = (temporal["sensor_availability"] == "AVAILABLE"
                           and temporal["timestamp_integrity"] == "WITHIN_LATENCY_BUDGET")
            if health["recovery_state"] == "RECOVERY_CRITERIA_MET_MANUAL_CONFIRMATION_REQUIRED" and not temporal_ok:
                health["recovery_state"] = "RECOVERY_BLOCKED_BY_AVAILABILITY_OR_CLOCK"
            health["temporal_availability_and_clock_valid"] = temporal_ok
            if temporal["sensor_availability"] != "AVAILABLE":
                health["temporal_state"] = "SENSOR_UNAVAILABLE_OR_DROPPED"
            elif temporal["timestamp_integrity"] == "CLOCK_AHEAD_INVALID":
                health["temporal_state"] = "CLOCK_AHEAD_INVALID"
            elif temporal["timestamp_integrity"] == "STALE":
                health["temporal_state"] = "STALE_TIMESTAMP"
            elif temporal["timestamp_integrity"] != "WITHIN_LATENCY_BUDGET":
                health["temporal_state"] = "TIMESTAMP_UNAVAILABLE_OR_INVALID"
            else:
                health["temporal_state"] = "TEMPORAL_CHECKS_PASS"
            health_by_sensor[sensor_id] = health
        # Re-evaluate caller-supplied position consistency against this frame's
        # time-varying health, timestamp and geometric coverage evidence.
        positions = cross_sensor_positions_m or {}
        object_states = []
        for obj in frame["objects"]:
            temporal_rows = obj["per_sensor_temporal_observability"]
            eligible_positions = {}
            for sid, point in positions.items():
                row = temporal_rows.get(sid)
                health_ok = health_by_sensor.get(sid, {}).get("reported_health") == "HEALTHY"
                temporal_ok = bool(row) and row["sensor_availability"] == "AVAILABLE" and row["timestamp_integrity"] == "WITHIN_LATENCY_BUDGET"
                geometry_ok = bool(row) and row["geometry_at_capture"] == "GEOMETRICALLY_COVERS_POINT"
                if health_ok and temporal_ok and geometry_ok:
                    if len(point) != 2 or any(not math.isfinite(value) for value in point):
                        raise ValueError(f"cross_sensor_positions_m[{sid}] must contain two finite coordinates")
                    eligible_positions[sid] = (float(point[0]), float(point[1]))
            ids = sorted(eligible_positions)
            pairs = []
            for index, first in enumerate(ids):
                for second in ids[index + 1:]:
                    separation = math.hypot(
                        eligible_positions[first][0] - eligible_positions[second][0],
                        eligible_positions[first][1] - eligible_positions[second][1],
                    )
                    pairs.append({"sensor_a": first, "sensor_b": second,
                                  "separation_m": round(separation, 9),
                                  "exceeds_threshold": separation > disagreement_threshold_m})
            if len(ids) < 2:
                consistency_state = "NOT_ASSESSED_INSUFFICIENT_INDEPENDENT_MEASUREMENTS"
            elif any(pair["exceeds_threshold"] for pair in pairs):
                consistency_state = "DISAGREEMENT_DETECTED"
            else:
                consistency_state = "NO_DISAGREEMENT_WITHIN_CONFIGURED_THRESHOLD"
            obj["sensor_evidence_reliability"]["cross_sensor_consistency"] = {
                "state": consistency_state, "measurement_sensor_ids": ids,
                "pairwise_comparisons": pairs, "threshold_m": disagreement_threshold_m,
                "interpretation": "POSITION_AGREEMENT_ONLY_NOT_GROUND_TRUTH_OR_DETECTION",
            }
            obj["sensor_evidence_reliability"]["eligible_sensor_count"] = len(ids)
            if consistency_state == "DISAGREEMENT_DETECTED":
                obj["sensor_evidence_reliability"]["state"] = "SENSOR_EVIDENCE_CONFLICT"
            elif len(ids) >= 2:
                obj["sensor_evidence_reliability"]["state"] = "MULTI_SENSOR_EVIDENCE_WITHIN_CONFIGURED_TOLERANCE"
            elif len(ids) == 1:
                obj["sensor_evidence_reliability"]["state"] = "LIMITED_SINGLE_SENSOR_EVIDENCE"
            else:
                obj["sensor_evidence_reliability"]["state"] = "INSUFFICIENT_EVIDENCE"
            object_states.append(obj["sensor_evidence_reliability"]["state"])
        any_conflict = "SENSOR_EVIDENCE_CONFLICT" in object_states
        recovery_pending = any(item["recovery_state"] in {
            "RECOVERY_PENDING", "RECOVERY_BLOCKED_BY_AVAILABILITY_OR_CLOCK"} for item in health_by_sensor.values())
        faulted = any(item["reported_health"] in {"DEGRADED", "FAILED"} for item in health_by_sensor.values())
        unknown = any(item["reported_health"] == "UNKNOWN" for item in health_by_sensor.values())
        temporal_degraded = any(item["temporal_state"] != "TEMPORAL_CHECKS_PASS"
                                for item in health_by_sensor.values())
        geometric_observability_established = all(
            bool(obj["contributing_sensor_ids_within_latency_budget"])
            for obj in frame["objects"]
        )
        cc_frame = None
        if common_cause is not None:
            eligible = [row for row in common_cause["frames"] if row["time_s"] <= now + 1e-12]
            if eligible and now - eligible[-1]["time_s"] <= max_health_sample_age_s + 1e-12:
                cc_frame = eligible[-1]
        cc_pattern = bool(cc_frame) and any(item["state"] in {
            "DECLARED_COMMON_CAUSE_EVENT_ACTIVE", "CORRELATED_FAILURE_PATTERN_CAUSE_UNCONFIRMED"}
            for item in cc_frame["dependency_domains"].values())
        if any_conflict:
            overall = "CROSS_SENSOR_EVIDENCE_CONFLICT"
        elif cc_pattern:
            overall = "COMMON_CAUSE_OR_CORRELATED_FAULT_PATTERN"
        elif temporal_degraded:
            overall = "TEMPORAL_AVAILABILITY_OR_CLOCK_DEGRADED"
        elif not geometric_observability_established:
            overall = "GEOMETRIC_OBSERVABILITY_NOT_ESTABLISHED"
        elif faulted:
            overall = "SENSOR_FAULT_DEGRADED"
        elif recovery_pending:
            overall = "RECOVERY_PENDING"
        elif unknown:
            overall = "INSUFFICIENT_HEALTH_EVIDENCE"
        elif all(item["reported_health"] == "HEALTHY" for item in health_by_sensor.values()):
            overall = "HEALTHY_INPUTS_GEOMETRY_ONLY_NOT_SAFETY"
        else:
            overall = "UNKNOWN"
        frame["unified_reliability"] = {
            "state": overall, "per_sensor": health_by_sensor,
            "cross_sensor_evidence_states": object_states,
            "geometric_observability": "ESTABLISHED_FOR_ALL_MODELED_OBJECTS" if geometric_observability_established else "NOT_ESTABLISHED_FOR_ALL_MODELED_OBJECTS",
            "common_cause_assessment_time_s": cc_frame["time_s"] if cc_frame else None,
            "common_cause_assessment": cc_frame["dependency_domains"] if cc_frame else None,
            "recovery_policy": "DIAGNOSTIC_ONLY_MANUAL_CONFIRMATION_REQUIRED_NO_AUTOMATIC_REENABLE",
            "risk_assessment": "UNKNOWN", "detection_decision": "UNKNOWN",
        }
        frame["scene_risk_assessment"] = "UNKNOWN"
        for obj in frame["objects"]:
            obj["risk_assessment"] = "UNKNOWN"
            obj["detection_decision"] = "UNKNOWN"
    base["unified_reliability_policy"] = {
        "health_history_source": "CALLER_SUPPLIED_TIME_SERIES",
        "missing_health_state": "UNKNOWN",
        "recovery_requires_consecutive_healthy_samples": recovery_min_healthy_samples,
        "maximum_health_sample_age_s": max_health_sample_age_s,
        "recovery_is_not_automatic_reactivation": True,
        "common_cause_domain_source": "CALLER_CONFIGURED_NOT_HARDWARE_VERIFIED" if dependency_domains is not None else "NOT_SUPPLIED",
        "root_cause_from_correlation": False,
        "detection_and_risk_from_reliability_gate": "ALWAYS_UNKNOWN",
    }
    if common_cause is not None:
        base["common_cause_fault_assessment"] = common_cause
    base["limitations"].extend([
        "Health histories and recovery samples are caller-supplied states, not onboard diagnostic measurements.",
        "Recovery criteria count consecutive HEALTHY reports only; they do not prove repair, calibration, or functional performance.",
        "Meeting the recovery threshold requires manual service/owner confirmation; no hardware or privacy interlock is changed.",
        "Common-cause topology and event annotations are not physical root-cause evidence.",
        "Unified states are evidence-management labels, not hazard classifications or safety guarantees.",
    ])
    base.pop("scenario_sha256", None)
    canonical = json.dumps(base, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    base["scenario_sha256"] = hashlib.sha256(canonical).hexdigest()
    return base
