# AI NOMAD N02 — Evidence Reliability Gate

## Purpose

Combine the existing synthetic sensor-availability and timestamp-integrity output with explicit sensor-health inputs and optional cross-sensor position comparisons. This is an evidence-quality gate, not a hazard classifier.

## API

```python
from pui89_core.nomad_reliability import assess_n02_evidence_reliability

result = assess_n02_evidence_reliability(
    sensor_health_states={"CAM_FRONT": "HEALTHY", "PROX_RING": "HEALTHY"},
    cross_sensor_positions_m={
        "CAM_FRONT": [2.0, 0.0],
        "PROX_RING": [2.1, 0.0],
    },
    disagreement_threshold_m=0.5,
    objects=({"object_id": "EXAMPLE_TARGET", "x_m": 1.0, "y_m": 0.0,
              "vx_mps": 0.0, "vy_mps": 0.0},),
)
```

## Gate behavior

- Sensor health must be explicitly supplied as `HEALTHY`, `DEGRADED`, `FAILED`, or `UNKNOWN`; absent health evidence defaults to `UNKNOWN`.
- A sensor is eligible for measurement comparison only when health is explicitly `HEALTHY`, availability is `AVAILABLE`, timestamp integrity is `WITHIN_LATENCY_BUDGET`, and configured geometry covers the point.
- Cross-sensor consistency is evaluated only from explicitly supplied 2D positions. Fewer than two eligible measurements yields `NOT_ASSESSED_INSUFFICIENT_INDEPENDENT_MEASUREMENTS`.
- Pairwise separation above the configured threshold yields `DISAGREEMENT_DETECTED` and overall `SENSOR_EVIDENCE_CONFLICT`.
- Agreement within a configured threshold is not proof of correctness; common-cause faults can affect multiple sensors.
- No eligible evidence yields `INSUFFICIENT_EVIDENCE`; one eligible measurement yields `LIMITED_SINGLE_SENSOR_EVIDENCE`.

## Safety and ground-truth boundary

Detection and risk remain `UNKNOWN` in every output. Disagreement does not prove a hazard; agreement does not prove no hazard. No AI predictions, human annotation, manual label correction or pseudo-labels are used as ground truth. Health states and positions are caller-supplied inputs, not measured hardware telemetry. This does not implement sensor diagnostics, calibration, coordinate transforms, object association or uncertainty propagation. Optional common-cause assessment is available through `dependency_domains`, `sensor_fault_samples` and `common_cause_events`; see the dedicated common-cause fault document for its evidence limits. Synthetic data is not automatically approved for training or publication. Tests are authored but NOT RUN.
