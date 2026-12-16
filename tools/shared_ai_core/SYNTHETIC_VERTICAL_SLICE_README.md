# PUI89 Synthetic Vertical Slice — Stages 01–03

A zero-dependency, offline-first reference implementation for the first three
Shared AI Core stages. Uses only the Python standard library.

## What it generates

- RGB frame sequence as PPM images (not an encoded MP4)
- Depth maps as PGM images
- Per-frame 3D scene geometry and simulator state (JSON)
- Deterministic geometry-sampled LiDAR-like points (CSV)
- Idealized IMU simulator signals (JSONL)
- Ground-truth labels projected directly from scene geometry (JSONL)
- Dataset manifest with per-file SHA-256 and byte sizes

No external assets, pretrained models, model predictions, human annotations or
pseudo-labels are used.

## Run

From the repository root:

\`\`\`bash
python -m tools.shared_ai_core.synthetic_vertical_slice generate --out ./artifacts/pui89_synth_demo --frames 5 --seed 89
python -m tools.shared_ai_core.synthetic_vertical_slice validate --dataset ./artifacts/pui89_synth_demo
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
\`\`\`

The output directory must be empty or absent. The generator never overwrites
existing files.

## Scope and limitations

This is a small procedural software smoke-test fixture, not a photorealistic
simulator or calibrated sensor model. The LiDAR-like point samples are derived
from object geometry; IMU values are idealized; the frame sequence is not an
encoded video. A validation PASS checks internal manifest hashes, file layout,
monotonic timestamps and deterministic label-to-geometry consistency. It does
not establish legal rights for real-world datasets, physical sensor accuracy,
sim-to-real transfer, model performance, safety or training authorization.

The generated manifest always records \`training_authorized: false\`. A separate
rights/privacy/provenance review and dataset admission gate are required before
any real dataset or model training can be approved.
