# AI NOMAD N02 — Sensor Dropout and Clock-Drift Extension

## Purpose

This extension builds on the merged temporal geometry fixture and adds explicit sensor availability faults and timestamp integrity checks.

## Run

```bash
PYTHONPATH=src python -m unittest discover -s tests -p "test_nomad_faults.py" -v
```

## Fault representation

- Sensor dropout is defined by deterministic half-open acquisition-time intervals: `[start_s, end_s)`.
- Clock timestamp model: `reported = capture + offset_s + drift_ppm * 1e-6 * capture`.
- A timestamp is `CLOCK_AHEAD_INVALID` when its apparent age is earlier than the configured negative tolerance.
- A timestamp is `STALE` when apparent age exceeds the configured maximum latency.
- A dropout is marked `DROPPED_OUT`; it cannot contribute geometric opportunity.
- A sensor contributes only when its geometry covers the point, it is not dropped out, and timestamp integrity is within budget.

## Interpretation boundary

All dropout intervals, clock offsets, drift rates and tolerances are synthetic configuration values, not measured device behavior. This is not stochastic packet loss, a clock synchronization implementation, sensor hardware emulation, or a calibrated sensing model. It does not model detection, hazard classification or safety. Detection and risk remain `UNKNOWN`; no human annotation, manual label correction, pseudo-labels or AI predictions are used as ground truth. Synthetic data is not automatically authorized for training or publication. Tests are authored but NOT RUN. No Actions, training, deployment or physical validation is performed by this change.
