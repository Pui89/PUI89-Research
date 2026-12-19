# AI NOMAD N02 — Synthetic Simulator v0.2

**Status:** IMPLEMENTED ON BRANCH; local execution/tests not yet recorded.  
**Scope:** Motion-compensated, luggage-body-relative 2D environmental attribution under bounded timestamp uncertainty and a declared per-frame energy budget.

## Files
- `research_tools/nomad_n02_simulator_v02.py` — deterministic generator and JSONL/manifest writer.
- `research_tools/test_nomad_n02_simulator_v02.py` — standard-library unit tests.

## Run locally (no network/dependencies)
From the repository root:

```bash
python research_tools/nomad_n02_simulator_v02.py --out artifacts/nomad_n02_v02
python -m unittest discover -s research_tools -p 'test_nomad_n02_simulator_v02.py' -v
```

## Implemented
- Analytic 2D luggage pose and object trajectories.
- Transform from world coordinates into the luggage-body frame.
- Synthetic capture timestamp offset/drift and bounded timestamp uncertainty.
- Front-camera coverage checked against its declared 120-degree angular FOV (not coarse sector membership).
- Timestamp uncertainty evaluated over deterministic samples spanning the full bounded interval (maximum 10 ms step), with OBSERVED / DEGRADED / UNKNOWN states.
- Zero-energy operation yields no selected sensors and UNKNOWN attribution.
- Explicit sensor dropout handling and configurable sensor-unavailable states; all unavailable sensors yield UNKNOWN attribution.
- Deterministic sensor selection under a per-frame energy budget.
- JSONL records, scenario-level summaries and SHA-256 manifest.
- Ground truth only from analytic geometry and scripted simulator state.

## Interpretation and limits
- The luggage trajectory, object motion, sensor FOV/range, timestamp error and sensor costs are declared synthetic assumptions.
- Interval checking uses bounded-step numerical sampling; it is not a formal continuous-time proof and could miss transitions shorter than the sampling resolution.
- Energy is a modeled cost, not measured battery consumption.
- This is a 2D kinematic research fixture, not calibrated camera/IMU/UWB/depth simulation.
- The model does not estimate real hazards; `hazard_detection` remains `UNKNOWN`.
- Coverage/attribution states do not imply safety or detection performance.
- No human annotation, manual correction, pseudo-labels or AI predictions are used as ground truth.
- Synthetic output is NOT authorized for model training by this change.
- Novelty remains HOLD; implementation does not establish patentability or Q1 readiness.

## Evidence status
- Code: IMPLEMENTED on the feature branch.
- Tests: AUTHORED, including angular-FOV boundary, zero-energy, interval-sampling, all-sensors-unavailable and invalid sensor-configuration cases; execution status NOT YET VERIFIED in this repository runtime.
- Dataset: generated only when the user runs the local command; no dataset download.
- Training/model evaluation: NOT RUN.
- Measured energy/physical validation: NOT RUN.
- G1 novelty: HOLD.
