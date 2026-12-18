# AI NOMAD N02 Temporal Observability Extension

This extension evaluates the existing 2D geometry fixture with timestamp age and moving circular occluders.

## Run

From the repository root:

```bash
PYTHONPATH=src python -m unittest discover -s tests -p "test_nomad_temporal.py" -v
```

Example use:

```python
from pui89_core.nomad_temporal import simulate_temporal_observability

result = simulate_temporal_observability(
    scenario="camera_shutter_closed",
    sensor_latency_s={"PROX_RING": 0.2},
    max_latency_s=0.25,
)
```

## What is represented

- Each sensor has a configured timestamp latency; its acquisition time is `max(0, current_time - latency)`.
- Object and moving-occluder positions are evaluated at the acquisition timestamp.
- Per-sensor output records timestamp age, whether it exceeds the configured latency budget, geometric coverage reason, and whether a geometric opportunity remains within that budget.
- Current object position and wearer-relative sector are separately recorded as deterministic trajectory ground truth.
- Camera shutter and sensor availability continue to follow the existing scenario configuration.

## Evidence boundary

This is a deterministic 2D temporal geometry model, not a sensor simulator. Latency values are user-supplied assumptions, not measured device latency. It does not model sensor noise, clock drift, packet loss, sensor returns, camera image formation, perception, detection probability, or physical calibration. A geometric opportunity within a latency budget is not a detection and does not establish hazard absence or safety. Detection and risk remain `UNKNOWN`. No human annotation, manual label correction, pseudo-labels, or AI predictions are used as ground truth. Synthetic output is not automatically training-authorized. Tests are authored but have not been run by this change.
