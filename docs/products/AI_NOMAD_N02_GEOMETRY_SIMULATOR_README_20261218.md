# AI NOMAD N02 Geometry-Only Synthetic Fixture

This module is a deterministic, dependency-free 2D geometry simulator for the first N02 observability benchmark. It samples four wearer-relative sectors, models illustrative camera fields of view and an idealized proximity ring, supports shutter/power/fault/occlusion scenarios, and writes JSONL plus a SHA-256 manifest.

## Run locally

From the repository root, run the standard-library test suite:

```bash
PYTHONPATH=src python -m unittest discover -s tests -p "test_nomad_geometry.py" -v
```

Generate the synthetic fixture:

```bash
PYTHONPATH=src python -m pui89_core.nomad_geometry --out artifacts/nomad_n02_geometry
```

Optional single scenario:

```bash
PYTHONPATH=src python -m pui89_core.nomad_geometry --scenario camera_shutter_closed --out artifacts/nomad_n02_shutter
```

## Important limits

- This is a 2D geometric sampling fixture, not a calibrated physical sensor simulator.
- Coverage means modeled observation opportunity, not detection probability or safety.
- Each sector reports per-sensor coverage fractions, uncovered sample count, and overlap sample count; these quantify modeled geometric contribution only, not independent sensor reliability.
- Camera FOV/range and sensor layout are illustrative, not measured hardware specifications.
- Hazard ground truth is deterministic scene geometry; hazard decisions stay UNKNOWN because no perception model is evaluated.
- No human annotations, manual corrections, pseudo-labels, model predictions as ground truth, or external dependencies.
- Generated records are synthetic and are not automatically approved for model training.
- No physical validation or Q1 novelty is established by this implementation.


## Deterministic moving-object scenarios

The motion extension adds three reproducible constant-velocity scenarios:

- `approaching_front`: an object approaches from the front.
- `crossing_front_to_left`: an object crosses the front/left sector boundary.
- `approaching_from_rear`: an object approaches from behind.

Each frame records time, wearer-relative position, velocity, range, bearing, sector assignment, radial velocity, and whether the object is inside the configured analysis radius. Sector transitions are emitted as geometry-derived events. This is kinematic ground truth only: it does not claim that any sensor detects the object. Every detection decision remains `UNKNOWN`.

Generate both the static coverage fixture and selected motion records:

```bash
PYTHONPATH=src python -m pui89_core.nomad_geometry --out artifacts/nomad_n02_geometry --motion-scenario approaching_front --motion-scenario crossing_front_to_left --motion-scenario approaching_from_rear
```

Run the standard-library tests:

```bash
PYTHONPATH=src python -m unittest discover -s tests -p "test_nomad_geometry.py" -v
```

Motion assumptions are deliberately limited to point objects with constant velocity. Acceleration, collision dynamics, body dimensions, real sensor timing, detection probability, and physical calibration are not modeled. The generated synthetic data is not automatically training-approved.


## Multi-object kinematics and geometric contact proxy

Two deterministic scenes contain three moving objects each:

- `mixed_multi_object`: front and rear approaches plus a left-sector approach.
- `multi_object_crossing`: crossing trajectories and a second front approach.

At each time step, the simulator reports position, velocity, bearing, distance, wearer-relative sector, radial velocity, and closest approach within the remaining horizon. A constant-velocity circle-contact equation estimates geometric contact time using an explicitly illustrative combined radius. Objects receive a deterministic **kinematic review order** (predicted contact time first, then distance); this is not a calibrated risk score.

All per-object `risk_assessment`, `detection_decision`, and scene-level risk outputs remain `UNKNOWN`. Predicted geometric contact is not proof of object detection, future path, collision, or injury. The assumed radius is not a human safety threshold.

Generate multi-object records:

```bash
PYTHONPATH=src python -m pui89_core.nomad_geometry --out artifacts/nomad_n02_geometry --multi-object-scenario mixed_multi_object --multi-object-scenario multi_object_crossing
```

Run tests:

```bash
PYTHONPATH=src python -m unittest discover -s tests -p "test_nomad_geometry.py" -v
```

This remains a synthetic 2D kinematic fixture. No perception, calibrated risk assessment, sensor reliability, or physical validation is implemented.


## Multi-object scenes under camera privacy and sensor faults

Multi-object kinematics can now be paired with a static sensor-geometry mode using `--multi-object-sensor-mode`:

- `healthy`: illustrative front/rear cameras and proximity ring available.
- `camera_shutter_closed`: camera observations are removed while the proximity ring remains eligible.
- `camera_power_cut`: same modeled camera unavailability, with camera power explicitly cut.
- `proximity_sensor_failed`: proximity ring is unavailable while cameras remain eligible.
- `correlated_power_failure`: camera power is cut and the proximity sensor is failed, leaving no eligible sensors.

The simulator attaches a four-sector observability summary to each frame and each object. The object's sector is assigned from kinematic ground truth; its observability label is looked up from the selected static sensor-mode geometry. Detection and risk decisions remain `UNKNOWN` in every mode.

Example:

```bash
PYTHONPATH=src python -m pui89_core.nomad_geometry --out artifacts/nomad_n02_camera_off --multi-object-scenario mixed_multi_object --multi-object-scenario multi_object_crossing --multi-object-sensor-mode camera_shutter_closed
```

**Interpretation limit:** this joins a static 2D coverage map to moving-object sector assignments. It does not simulate per-object sensor returns, timestamps, occlusion changes over time, detection, sensor noise, or dynamic sensor faults. `OBSERVABLE` means only that the configured geometric sampling model reaches the selected sector at the configured coverage threshold; it is not proof that a moving object can be detected or that the sector is safe. Synthetic records remain training-unapproved and physically unvalidated.


## Per-object dynamic geometric observability

The multi-object simulator now evaluates each moving object's current 2D position at every frame against each configured sensor's availability, range, field of view, and the scenario's static circular occluders. Each object record contains:

- `point_observability.state`: `GEOMETRICALLY_COVERED`, `NOT_GEOMETRICALLY_COVERED`, or `NO_AVAILABLE_SENSOR`.
- `contributing_sensor_ids`: sensors whose configured geometry covers that point.
- `per_sensor_geometry`: per-sensor reason: `SENSOR_UNAVAILABLE`, `OUT_OF_RANGE`, `OUTSIDE_FOV`, `OCCLUDED`, or `GEOMETRICALLY_COVERS_POINT`.

Example:

```bash
PYTHONPATH=src python -m pui89_core.nomad_geometry --out artifacts/nomad_n02_dynamic_observability --multi-object-scenario mixed_multi_object --multi-object-scenario multi_object_crossing --multi-object-sensor-mode camera_shutter_closed
```

**Evidence boundary:** this is a deterministic 2D geometric opportunity check at each timestamp. It is not a simulated sensor return, does not include noise, temporal latency, moving occluders, camera image formation, or detection. Sector-level sampled coverage remains a separate static area summary. All detection and risk decisions remain `UNKNOWN`; no training authorization or physical validation is implied.
