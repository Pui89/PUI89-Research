# AI NOMAD N02 — Fault-Injection & Recovery Benchmark v1

## Purpose
Provide a deterministic software benchmark for the N02 unified evidence pipeline. The benchmark injects explicit synthetic sensor-health faults, physical camera privacy states, sensor dropout, clock offset/staleness, correlated camera faults, cross-sensor position disagreement, stale health telemetry and recovery sequences.

## Run
From the repository root, with the project import path available:

```bash
python -c "from pui89_core.nomad_fault_injection import run_n02_fault_injection_benchmark; import json; print(json.dumps(run_n02_fault_injection_benchmark(), indent=2))"
```

The function returns per-scenario checks, frame-level unified states, per-scenario SHA-256 values, an overall benchmark status and a benchmark SHA-256.

## Scenarios
1. Nominal healthy input reports.
2. Physical camera shutter closed.
3. Physical camera power cut.
4. Front-camera dropout interval.
5. Clock-ahead timestamp fault.
6. Stale timestamp fault.
7. Correlated front/rear camera failure in a configured shared domain.
8. Recovery after a failed sensor, requiring consecutive HEALTHY reports and manual confirmation.
9. Cross-sensor position disagreement using only eligible synthetic geometry/measurement inputs.
10. Stale health telemetry downgraded to UNKNOWN.

## Unified evidence states added
- `TEMPORAL_AVAILABILITY_OR_CLOCK_DEGRADED` surfaces dropout, invalid/future timestamps and stale timestamps even when a sensor's health report still says HEALTHY.
- `GEOMETRIC_OBSERVABILITY_NOT_ESTABLISHED` is emitted when no modeled sensor provides a valid geometric opportunity for every modeled object in the frame, including privacy states where cameras are unavailable and remaining sensors do not cover the target.

## Interpretation
A benchmark PASS means only that the declared software checks behaved as expected for these deterministic fixtures. It is not model accuracy, detection performance, a calibrated sensor test, hardware fault injection, cybersecurity certification, or product safety evidence. A FAIL identifies a software behavior that needs investigation; it must not be hidden or manually relabeled.

## Ground-truth and data policy
Scenario conditions come from declared synthetic fault schedules and deterministic 2D geometry. No human annotation, manual label correction, pseudo-labels or AI predictions as ground truth are used. The benchmark is synthetic and NOT training-authorized. Keep synthetic evidence separate from future physical sensor measurements.

## Safety boundaries
- Hazard detection, risk, root cause and scene risk remain UNKNOWN.
- A camera shutter or power-cut scenario represents loss of camera observability, not proof that remaining sensors can safely cover the environment.
- Common-domain correlation is not proof of physical root cause.
- Recovery thresholds do not automatically reactivate cameras, open shutters, unlock wheels or change privacy state. Manual owner/service confirmation remains required.
- No GitHub Actions, training, deployment or physical tests are part of this change.

## Status
Implementation and tests are authored in this PR. Tests have NOT YET BEEN RUN in the target repository runtime.
