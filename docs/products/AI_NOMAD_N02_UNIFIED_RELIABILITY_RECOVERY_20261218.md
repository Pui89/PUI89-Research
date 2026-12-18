# AI NOMAD N02 — Unified Reliability, Fault and Recovery Gate

## Purpose
Unify temporal observability, sensor dropout, clock integrity, explicit sensor-health history, cross-sensor consistency, common-cause fault assessment and recovery evidence in one deterministic entry point.

## Entry point
Import assess_n02_unified_reliability from pui89_core.nomad_unified_reliability. Supply sensor_health_samples as timestamped records containing time_s and sensor_states. Optional dependency_domains enables shared-domain fault assessment. common_cause_events require dependency_domains. Existing temporal, dropout and clock configuration can be passed through as keyword options.

## Unified states
- CROSS_SENSOR_EVIDENCE_CONFLICT
- COMMON_CAUSE_OR_CORRELATED_FAULT_PATTERN
- SENSOR_FAULT_DEGRADED
- RECOVERY_PENDING
- INSUFFICIENT_HEALTH_EVIDENCE
- HEALTHY_INPUTS_GEOMETRY_ONLY_NOT_SAFETY

These are evidence-management states, not hazard classifications, safety states or product operating modes.

## Recovery policy
A sensor with a prior DEGRADED or FAILED report must provide the configured number of consecutive HEALTHY reports. Health telemetry older than the configured maximum age is downgraded to UNKNOWN. Position consistency is recalculated per frame using current health history, timestamp integrity and geometric coverage; failed, stale or unavailable sensors are excluded. The latest temporal availability and timestamp checks must also pass. When the threshold is met, the result is RECOVERY_CRITERIA_MET_MANUAL_CONFIRMATION_REQUIRED. If availability or clock checks fail, recovery is blocked. This is diagnostic only: it does not unlock wheels, reactivate cameras, open shutters, change privacy mode or restore product operation. Manual owner/service confirmation remains required.

## Evidence boundary
- Health reports, timestamps, clock models, dropout schedules, position snapshots and dependency domains are caller-supplied inputs or synthetic assumptions.
- A configured shared domain is not proof of physical wiring topology.
- Correlation does not establish root cause; declared event annotations are not physical verification.
- Healthy reports do not prove calibration, sensing performance, detection or safety.
- Detection, risk and scene risk remain UNKNOWN.
- No human annotation, pseudo-label, AI-generated ground truth, hardware telemetry or physical fault injection is used.
- Tests are authored but NOT RUN. No GitHub Actions, training, deployment or merge is performed by this change.
