# AI NOMAD N02 — Common-Cause and Correlated Sensor Faults

## Purpose

Add a deterministic evidence layer that identifies simultaneous sensor faults within configured shared dependency domains. It distinguishes a declared common-cause scenario from a correlated failure pattern whose root cause is not known.

## API

```python
from pui89_core.nomad_common_cause import (
    assess_common_cause_faults,
    build_common_cause_fault_scenarios,
)

domains = {
    "SHARED_POWER_DOMAIN_ASSUMED": ["CAM_FRONT", "CAM_REAR", "PROX_RING"],
    "SHARED_COMPUTE_DOMAIN_ASSUMED": ["CAM_FRONT", "CAM_REAR"],
}
result = assess_common_cause_faults(
    sensor_fault_samples=[
        {"time_s": 0.0, "sensor_states": {
            "CAM_FRONT": "HEALTHY", "CAM_REAR": "HEALTHY", "PROX_RING": "HEALTHY"}},
        {"time_s": 1.0, "sensor_states": {
            "CAM_FRONT": "FAILED", "CAM_REAR": "FAILED", "PROX_RING": "FAILED"}},
    ],
    dependency_domains=domains,
    common_cause_events=[{
        "event_id": "SYN_POWER_EVENT_01",
        "domain": "SHARED_POWER_DOMAIN_ASSUMED",
        "start_s": 0.5,
        "end_s": 1.5,
        "cause_label": "ILLUSTRATIVE_SHARED_POWER_LOSS",
    }],
)
```

## Output states

- `DECLARED_COMMON_CAUSE_EVENT_ACTIVE`: a caller-declared event overlaps a multi-sensor failure pattern in the same configured domain. This is association in a synthetic/configured scenario, not physical proof.
- `CORRELATED_FAILURE_PATTERN_CAUSE_UNCONFIRMED`: multiple sensors in one shared domain are DEGRADED/FAILED at the same sample, but no event establishes a cause.
- `DECLARED_COMMON_CAUSE_EVENT_WITHOUT_MULTI_SENSOR_FAILURE`: event is active but a multi-sensor failure effect is not observed.
- `SINGLE_SENSOR_FAULT_IN_SHARED_DOMAIN`: one sensor is DEGRADED/FAILED.
- `INSUFFICIENT_TELEMETRY`: no fault is established and one or more domain sensors have UNKNOWN telemetry.
- `NO_MULTI_SENSOR_FAILURE_PATTERN`: all domain members report HEALTHY and no multi-sensor failure is observed.

Missing sensor telemetry defaults to `UNKNOWN`. The analysis never infers a root cause from correlation alone.

## Deterministic scenario suite

The module includes synthetic fixtures for shared power loss, a thermal cluster, independent sensor faults, and unknown telemetry. Domain membership is explicitly labeled as assumed. These scenarios are useful for exercising logic, not for asserting the actual AI NOMAD wiring or hardware behavior.

## Integration with the N02 evidence gate

`assess_n02_evidence_reliability` accepts the optional paired arguments `dependency_domains` and `sensor_fault_samples`, plus optional `common_cause_events`. When supplied together, the common-cause assessment is attached under `common_cause_fault_assessment`. Supplying only one of the required pair is rejected. The base per-object detection and risk outputs remain UNKNOWN.

## Evidence and safety boundary

- Root cause, detection decision and risk assessment remain `UNKNOWN`.
- No real power, temperature, vibration, current, voltage, battery or electromagnetic telemetry is consumed.
- No hardware dependency graph has been verified; domain membership must be replaced by a measured engineering topology before product claims.
- No fault injection, sensor recovery, diagnostic coverage, stochastic failure-rate or physical validation is implemented.
- Synthetic fixtures are not automatically approved for training or publication.
- Tests are authored but NOT RUN; no GitHub Actions, training, deployment or merge is performed by this change.
