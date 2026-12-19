# AI NOMAD N02 — Synthetic Simulator v0.2

**Status:** IMPLEMENTED; local execution/tests not yet recorded.  
**Research topic:** Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage.

## Files
- `research_tools/nomad_n02_simulator_v02.py` — deterministic generator and JSONL/manifest writer.
- `research_tools/test_nomad_n02_simulator_v02.py` — standard-library simulator and integrity tests.
- `research_tools/validate_nomad_n02_dataset_v02.py` — independent JSONL/manifest integrity validator.
- `research_tools/test_nomad_n02_validator_hardening.py` — adversarial-input tests for malformed manifests, UTF-8, and nested record shapes.

## Run locally (no network or third-party dependencies)

From the repository root:

```bash
python research_tools/nomad_n02_simulator_v02.py --out artifacts/nomad_n02_v02
python research_tools/validate_nomad_n02_dataset_v02.py --data artifacts/nomad_n02_v02/nomad_n02_v02.jsonl --manifest artifacts/nomad_n02_v02/manifest.json
python -m unittest discover -s research_tools -p 'test_nomad_n02_simulator_v02.py' -v
python -m unittest discover -s research_tools -p 'test_nomad_n02_validator_hardening.py' -v
```

## Implemented
- Analytic 2D luggage pose and object trajectories, transformed into the luggage-body frame.
- Synthetic capture timestamp offset/drift and bounded timestamp uncertainty.
- Front-camera coverage checked against its declared 120-degree angular FOV.
- Full bounded timestamp interval sampled at deterministic steps no larger than 10 ms.
- Explicit `OBSERVED`, `DEGRADED`, `NOT_COVERED` sensor evidence and `UNKNOWN` states for dropout/unavailable sensors.
- Configurable unavailable sensors; all selected sensors unavailable yields UNKNOWN attribution.
- Zero-energy operation selects no sensors and yields UNKNOWN attribution.
- Deterministic sensor selection under a declared per-frame energy budget.
- JSONL scenario records, scenario summaries, and SHA-256 manifest.
- Independent validator checks file hash/size, manifest declarations, JSONL syntax, record/frame structure, state enums, UNKNOWN hazard-detection policy, synthetic-only ground-truth flags, and modeled energy-budget consistency.
- Validator fails closed on malformed UTF-8, malformed/non-object manifests, invalid nested records, non-object frames/evidence, and boolean-as-number energy fields.
- Ground truth only from deterministic analytic geometry and scripted simulator state.

## Interpretation and limits
- This is a 2D analytic research fixture, not a calibrated camera/IMU/UWB/depth simulator.
- Sensor fields of view, ranges and energy costs are illustrative assumptions.
- Bounded-step interval sampling is not a formal continuous-time proof and may miss transitions shorter than its sampling resolution.
- Energy is modeled, not measured on hardware.
- No perception model is evaluated; `hazard_detection` remains `UNKNOWN`.
- Attribution and coverage states do not imply safety or detection performance.
- No human annotation, manual correction, pseudo-labels or AI predictions are used as ground truth.
- Synthetic output is not authorized for model training by this change.

## Evidence status
- Simulator and validator hardening: IMPLEMENTED on feature branch.
- Simulator and adversarial tests: AUTHORED; execution status NOT YET VERIFIED. Do not mark TESTED until local commands actually pass.
- Validator scope is artifact integrity and declared invariants only; it is not a physical, sensor-realism, hazard-detection, safety, novelty, or training-rights validation.
- Dataset: not generated in this repository runtime; generation occurs only when the local command is run.
- Training/model evaluation: NOT RUN and NOT AUTHORIZED.
- Measured energy/physical validation: NOT RUN.
- G1 novelty: HOLD; implementation does not establish novelty, patentability or Q1 readiness.
