# AI HOME synthetic generator smoke test

This folder contains a **small deterministic 2D projection scaffold** for exercising the manifest and automatic-label pipeline. It is deliberately not described as a 3D/4D renderer.

## Run locally (Python standard library only)

Run the generator and both test modules from this directory:

```bash
python generate_synthetic_home_sequence.py --output ./synthetic_output --frames 12
python -m unittest -v
```

The test suite checks basic generation, invalid inputs, image-file headers,
recomputed SHA-256 values, and byte-for-byte reproducibility for identical
parameters. These are software-integrity checks, not scientific validation.

Optional MP4 encoding uses ffmpeg only if already installed; no package is downloaded:

```bash
python generate_synthetic_home_sequence.py --output ./synthetic_output --frames 24 --make-video
```

The generator writes PPM RGB frames, PGM masks, a placeholder depth image, JSONL per-frame manifests, scene parameters and SHA-256 hashes.

## Ground-truth policy

Masks are derived directly from the toy generator's deterministic geometry, never from an AI prediction or human annotation. The mould-like target is visual appearance only. Vibration and water-leak states are UNKNOWN in this first scaffold.

## Explicit limitations

- 2D illustrative wall projection only; no metric 3D scene, camera calibration or 4D reconstruction.
- Constant depth is a placeholder and must not be used as real depth ground truth.
- Crack/moisture shapes are illustrative, not physically calibrated.
- No real biological mould, building safety or structural-integrity inference.
- No pretrained models are downloaded or executed.

This is an initial code scaffold. Passing its unit tests would verify file generation and manifest consistency only, not scientific validity. Tests have not been run in the remote repository environment; no CI has been triggered.
