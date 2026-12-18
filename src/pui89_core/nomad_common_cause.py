"""Deterministic common-cause and correlated sensor-fault assessment for AI NOMAD N02.

This module detects configured shared-domain fault patterns. It does not infer
physical root cause from correlation alone and never produces hazard decisions.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any

SENSOR_STATES = {"HEALTHY", "DEGRADED", "FAILED", "UNKNOWN"}
FAULT_STATES = {"DEGRADED", "FAILED"}


def _finite_time(value: Any, field: str) -> float:
    if not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{field} must be a finite number")
    return float(value)


def _normalize_domains(
    dependency_domains: dict[str, tuple[str, ...] | list[str]],
    sensor_ids: set[str],
    min_affected_sensors: int,
) -> dict[str, list[str]]:
    if not isinstance(dependency_domains, dict) or not dependency_domains:
        raise ValueError("dependency_domains must be a non-empty mapping")
    normalized: dict[str, list[str]] = {}
    for domain, members in dependency_domains.items():
        if not isinstance(domain, str) or not domain.strip():
            raise ValueError("dependency domain names must be non-empty strings")
        values = sorted(set(members))
        if len(values) < min_affected_sensors:
            raise ValueError(f"domain {domain} must contain at least {min_affected_sensors} distinct sensors")
        unknown = set(values) - sensor_ids
        if unknown:
            raise ValueError(f"domain {domain} contains unknown sensors: {sorted(unknown)}")
        normalized[domain] = values
    return normalized


def assess_common_cause_faults(
    sensor_fault_samples: list[dict[str, Any]],
    dependency_domains: dict[str, tuple[str, ...] | list[str]],
    common_cause_events: list[dict[str, Any]] | None = None,
    min_affected_sensors: int = 2,
) -> dict[str, Any]:
    """Assess shared-domain failure patterns over timestamped sensor-health samples.

    Missing sensor telemetry defaults to UNKNOWN. DEGRADED and FAILED count as
    observed fault states. A simultaneous pattern is correlation, not root-cause
    proof. Only an explicitly supplied event in a configured shared domain is
    labeled as a declared common-cause event.
    """
    if not isinstance(min_affected_sensors, int) or min_affected_sensors < 2:
        raise ValueError("min_affected_sensors must be an integer >= 2")
    if not isinstance(sensor_fault_samples, list) or not sensor_fault_samples:
        raise ValueError("sensor_fault_samples must be a non-empty list")

    sensor_ids: set[str] = set()
    for sample in sensor_fault_samples:
        if not isinstance(sample, dict) or not isinstance(sample.get("sensor_states"), dict):
            raise ValueError("each sample must contain a sensor_states mapping")
        sensor_ids.update(sample["sensor_states"])
    if not isinstance(dependency_domains, dict) or not dependency_domains:
        raise ValueError("dependency_domains must be a non-empty mapping")
    for members in dependency_domains.values():
        if not isinstance(members, (list, tuple)):
            raise ValueError("dependency domain members must be lists or tuples")
        sensor_ids.update(members)
    if not sensor_ids:
        raise ValueError("at least one sensor ID is required")
    domains = _normalize_domains(dependency_domains, sensor_ids, min_affected_sensors)

    events = common_cause_events or []
    normalized_events = []
    for event in events:
        if not isinstance(event, dict):
            raise ValueError("each common-cause event must be a mapping")
        event_id = event.get("event_id")
        domain = event.get("domain")
        start = _finite_time(event.get("start_s"), "event.start_s")
        end = _finite_time(event.get("end_s"), "event.end_s")
        if not isinstance(event_id, str) or not event_id.strip():
            raise ValueError("event_id must be a non-empty string")
        if domain not in domains:
            raise ValueError(f"event {event_id} references an unknown dependency domain")
        if start < 0 or end <= start:
            raise ValueError(f"event {event_id} must satisfy 0 <= start_s < end_s")
        normalized_events.append({
            "event_id": event_id,
            "domain": domain,
            "start_s": start,
            "end_s": end,
            "cause_label": str(event.get("cause_label", "UNSPECIFIED_SHARED_CAUSE")),
        })

    normalized_samples = []
    seen_times = set()
    for sample in sensor_fault_samples:
        timestamp = _finite_time(sample.get("time_s"), "sample.time_s")
        if timestamp < 0 or timestamp in seen_times:
            raise ValueError("sample timestamps must be unique and >= 0")
        seen_times.add(timestamp)
        supplied = sample["sensor_states"]
        unknown_ids = set(supplied) - sensor_ids
        if unknown_ids:
            raise ValueError(f"sample contains unknown sensor IDs: {sorted(unknown_ids)}")
        states = {sid: supplied.get(sid, "UNKNOWN") for sid in sorted(sensor_ids)}
        invalid = {sid: state for sid, state in states.items() if state not in SENSOR_STATES}
        if invalid:
            raise ValueError(f"invalid sensor states: {invalid}")
        normalized_samples.append({"time_s": timestamp, "sensor_states": states})
    normalized_samples.sort(key=lambda row: row["time_s"])

    frames = []
    for sample in normalized_samples:
        now = sample["time_s"]
        domain_rows = {}
        for domain, members in sorted(domains.items()):
            affected = sorted(sid for sid in members if sample["sensor_states"][sid] in FAULT_STATES)
            unknown = sorted(sid for sid in members if sample["sensor_states"][sid] == "UNKNOWN")
            active_events = sorted(
                (event for event in normalized_events
                 if event["domain"] == domain and event["start_s"] <= now < event["end_s"]),
                key=lambda event: event["event_id"],
            )
            if len(affected) >= min_affected_sensors:
                if active_events:
                    state = "DECLARED_COMMON_CAUSE_EVENT_ACTIVE"
                    cause_status = "DECLARED_EVENT_ASSOCIATED_NOT_PHYSICALLY_VERIFIED"
                else:
                    state = "CORRELATED_FAILURE_PATTERN_CAUSE_UNCONFIRMED"
                    cause_status = "CORRELATION_ONLY_ROOT_CAUSE_UNKNOWN"
            elif active_events:
                state = "DECLARED_COMMON_CAUSE_EVENT_WITHOUT_MULTI_SENSOR_FAILURE"
                cause_status = "DECLARED_EVENT_ACTIVE_EFFECT_NOT_ESTABLISHED"
            elif affected:
                state = "SINGLE_SENSOR_FAULT_IN_SHARED_DOMAIN"
                cause_status = "NO_MULTI_SENSOR_PATTERN_OBSERVED"
            elif unknown:
                state = "INSUFFICIENT_TELEMETRY"
                cause_status = "UNKNOWN_SENSOR_STATES_PREVENT_CONCLUSION"
            else:
                state = "NO_MULTI_SENSOR_FAILURE_PATTERN"
                cause_status = "NO_FAULT_PATTERN_OBSERVED_IN_SUPPLIED_SAMPLE"
            domain_rows[domain] = {
                "state": state,
                "affected_sensor_ids": affected,
                "unknown_sensor_ids": unknown,
                "active_declared_events": [dict(event) for event in active_events],
                "cause_status": cause_status,
                "dependency_membership_source": "CALLER_CONFIGURED_HYPOTHETICAL_OR_VERIFIED_TOPOLOGY",
            }
        detected = any(
            row["state"] in {
                "DECLARED_COMMON_CAUSE_EVENT_ACTIVE",
                "CORRELATED_FAILURE_PATTERN_CAUSE_UNCONFIRMED",
            }
            for row in domain_rows.values()
        )
        frames.append({
            "time_s": now,
            "sensor_states": sample["sensor_states"],
            "dependency_domains": domain_rows,
            "overall_state": "MULTI_SENSOR_SHARED_DOMAIN_FAULT_PATTERN" if detected
                             else "NO_CONFIRMED_MULTI_SENSOR_SHARED_DOMAIN_PATTERN",
            "root_cause": "UNKNOWN",
            "detection_decision": "UNKNOWN",
            "risk_assessment": "UNKNOWN",
        })

    result = {
        "schema_version": 1,
        "data_class": "SYNTHETIC_OR_CALLER_SUPPLIED_FAULT_TELEMETRY",
        "sensor_ids": sorted(sensor_ids),
        "dependency_domains": domains,
        "common_cause_events": normalized_events,
        "minimum_affected_sensors": min_affected_sensors,
        "frames": frames,
        "interpretation_policy": {
            "degraded_and_failed_count_as_fault_states": True,
            "missing_telemetry_defaults_to_unknown": True,
            "correlation_alone_proves_root_cause": False,
            "declared_event_is_physical_verification": False,
            "root_cause_default": "UNKNOWN",
            "detection_and_risk_default": "UNKNOWN",
        },
        "limitations": [
            "Dependency domains are supplied topology assumptions; no hardware wiring or power-rail topology has been verified.",
            "Correlated failures identify a shared-domain pattern, not a causal mechanism.",
            "Declared common-cause events are scenario annotations, not measured environmental or electrical events.",
            "No thermal, vibration, voltage, current, electromagnetic interference, or battery telemetry model is implemented.",
            "No recovery dynamics, stochastic fault rates, diagnostic coverage, or physical fault injection is modeled.",
            "This module does not infer hazards, safe states, or responder actions.",
        ],
    }
    canonical = json.dumps(result, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    result["scenario_sha256"] = hashlib.sha256(canonical).hexdigest()
    return result


def build_common_cause_fault_scenarios() -> dict[str, Any]:
    """Return deterministic fixtures for shared-power, thermal, independent and unknown cases."""
    domains = {
        "SHARED_POWER_DOMAIN_ASSUMED": ["CAM_FRONT", "CAM_REAR", "PROX_RING"],
        "SHARED_COMPUTE_DOMAIN_ASSUMED": ["CAM_FRONT", "CAM_REAR"],
    }
    scenarios = {
        "shared_power_loss": {
            "samples": [
                {"time_s": 0.0, "sensor_states": {"CAM_FRONT": "HEALTHY", "CAM_REAR": "HEALTHY", "PROX_RING": "HEALTHY"}},
                {"time_s": 1.0, "sensor_states": {"CAM_FRONT": "FAILED", "CAM_REAR": "FAILED", "PROX_RING": "FAILED"}},
                {"time_s": 2.0, "sensor_states": {"CAM_FRONT": "HEALTHY", "CAM_REAR": "HEALTHY", "PROX_RING": "HEALTHY"}},
            ],
            "events": [{"event_id": "SYN_POWER_EVENT_01", "domain": "SHARED_POWER_DOMAIN_ASSUMED",
                        "start_s": 0.5, "end_s": 1.5, "cause_label": "ILLUSTRATIVE_SHARED_POWER_LOSS"}],
        },
        "thermal_cluster": {
            "samples": [
                {"time_s": 0.0, "sensor_states": {"CAM_FRONT": "HEALTHY", "CAM_REAR": "HEALTHY", "PROX_RING": "HEALTHY"}},
                {"time_s": 1.0, "sensor_states": {"CAM_FRONT": "DEGRADED", "CAM_REAR": "DEGRADED", "PROX_RING": "HEALTHY"}},
            ],
            "events": [{"event_id": "SYN_THERMAL_EVENT_01", "domain": "SHARED_COMPUTE_DOMAIN_ASSUMED",
                        "start_s": 0.5, "end_s": 1.5, "cause_label": "ILLUSTRATIVE_THERMAL_STRESS"}],
        },
        "independent_faults": {
            "domains": {
                "CAMERA_COMPUTE_ASSUMED": ["CAM_FRONT", "CAM_REAR"],
                "PROXIMITY_SUBSYSTEM_ASSUMED": ["PROX_RING", "AUX_SENSOR"],
            },
            "samples": [
                {"time_s": 1.0, "sensor_states": {
                    "CAM_FRONT": "FAILED", "CAM_REAR": "HEALTHY",
                    "PROX_RING": "FAILED", "AUX_SENSOR": "HEALTHY"}},
            ],
            "events": [],
        },
        "unknown_telemetry": {
            "samples": [
                {"time_s": 1.0, "sensor_states": {"CAM_FRONT": "UNKNOWN", "CAM_REAR": "HEALTHY"}},
            ],
            "events": [],
        },
    }
    output = {}
    for name, item in scenarios.items():
        output[name] = assess_common_cause_faults(
            item["samples"], item.get("domains", domains), item["events"]
        )
    return {
        "schema_version": 1,
        "data_class": "SYNTHETIC",
        "scenarios": output,
        "training_authorized": False,
        "physical_validation": False,
    }
