# C02 Perspective Multi-View Synthetic Geometry Generator

**Status:** IMPLEMENTED IN SOURCE; TEST EXECUTION NOT YET VERIFIED  
**Topic:** C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction

## Scope
A deterministic, standard-library-only perspective renderer creates multiple calibrated-by-construction virtual views of a known 3D target and nearby occluding objects. It writes aligned RGB PPM, ray-distance depth PGM, instance-mask PGM and per-view geometry JSON, plus a SHA-256 manifest.

Ground truth is derived from the known synthetic object geometry and camera pose. No human annotation, manual correction, pseudo-label or AI prediction is used. Camera intrinsics/extrinsics, target 3D center, camera-frame center and projected image center are recorded.

## Run
```bash
py -m pytest -q tests/test_coconut_multiview.py
py -c "from pui89_core.coconut_multiview import generate_coconut_multiview; print(generate_coconut_multiview(seed=8901, views=5, occluders=2))"
```

## Limitations and gates
This is a geometric software fixture using spherical objects and synthetic occluders, not photorealistic coconut imagery, orchard geometry, a validated camera model, calibrated sensor output, a trained localization model or physical harvesting evidence. Occlusion, perspective, depth and instance masks are generated from the declared simplified scene. Training remains unauthorized. Novelty remains HOLD until claim-level literature and patent review establishes a defensible contribution.
