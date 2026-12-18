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
