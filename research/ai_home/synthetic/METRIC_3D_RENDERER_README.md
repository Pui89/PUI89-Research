# AI HOME metric 3D synthetic wall renderer

This is a dependency-free, analytic **single-plane 3D scene renderer**. It is
separate from the earlier 2D toy projection scaffold.

## Run locally

```bash
python generate_metric_3d_wall_sequence.py --output ./metric3d_output --frames 8
python -m unittest -v
```

## What is implemented

- Metric world frame in metres and a planar wall at a defined Z coordinate.
- Pinhole camera rays intersect the wall plane for every pixel.
- Camera translation and yaw change over time, creating a multi-view sequence.
- Per-pixel depth is computed from ray/plane intersection and stored as
  16-bit big-endian millimetres in PGM (maxval 65535).
- Crack and moisture masks are generated from analytic world-space geometry.
- Per-frame camera pose, intrinsics, geometry parameters, event records and
  SHA-256 manifest are emitted.
- No human annotation, pseudo-labels, AI-generated labels, external assets,
  third-party package or pretrained model is used.

## Important limits

This is a controlled planar 3D renderer, not a general 3D reconstruction
algorithm or complete 4D system. The time dimension represents known
synthetic scene changes and moving camera poses. It has no room geometry,
occlusion, realistic material physics, biological mould, water-leak or
vibration simulation. Metric depth is exact for this renderer's plane
intersection, not calibrated real-world sensor ground truth.

The included tests check file integrity and basic geometric invariants only.
They do not establish scientific validity, model performance, novelty, or
real-home safety.
