# AI NOMAD N02 — Synthetic-First Dataset Preparation v0.1

**Canonical topic:** N02 — Privacy-Preserving Context-Aware Travel Environment Perception  
**Status:** IMPLEMENTED (generator and protocol authored); TESTS NOT YET RUN; NO NOVELTY PASS.

## Decision

Use deterministic synthetic scenes as the default starting point for N02 engineering and controlled experiments. Do not block early work on finding large real-image datasets. Real-world data is deferred until a specific validation question cannot be answered with synthetic evidence.

This is a data-strategy decision, not a claim that synthetic-only evidence is sufficient for every Q1 paper or for real-world product validation.

## Implemented generator

Run from repository root:

```bash
python scripts/generate_nomad_n02_synthetic.py
```

Optional output directory:

```bash
python scripts/generate_nomad_n02_synthetic.py --out artifacts/n02_synthetic
```

The standard-library-only generator writes six deterministic 2D top-down SVG scene images, one JSON geometry-ground-truth file per scene, and a manifest with SHA-256 hashes. Scenarios include camera-on, simulated physical camera-off, a front occluder, a crossing object, a rear approach and multiple objects.

## Ground-truth rules

- Labels are derived only from declared scene geometry and scenario metadata.
- No human annotation, manual label correction, pseudo-labels or AI predictions are used as ground truth.
- Object positions, velocities, radii, wearer-relative sectors and geometric occlusion are explicit synthetic ground truth.
- Camera-off scenes retain known scene geometry in the simulator record; this does not mean a camera can observe those objects.
- Detection and hazard outputs remain `UNKNOWN`. The generator does not claim that a model detected an object or that a scene is safe.
- Synthetic and any future physical measured ground truth must be stored and reported separately.

## Scope and limitations

The SVGs are controlled vector illustrations, not photorealistic images, calibrated camera renderings, a complete sensor simulator, or physical measurements. The six scenes are a software fixture, not a statistically representative benchmark. They do not establish model accuracy, generalization, calibrated uncertainty, privacy leakage reduction, sensor coverage in a real device, or Q1 novelty.

The generator is an initial reproducible data-preparation tool. Before model training or scientific claims, expand scenario diversity, define train/validation/test splits by scene family and parameter seed, document all parameters, add independent integrity checks, and pre-register metrics/baselines. Training approval remains separate and requires model/data rights and resource review.

## Evidence and next gates

1. Run the new unit tests locally.
2. Generate the dataset and independently verify all file hashes.
3. Expand scenario parameters and held-out scene families without leaking near-duplicate scenes across splits.
4. Compare the geometry labels with an independent deterministic checker.
5. Complete prior-art review and novelty decision separately.
6. Add real data only if needed for a clearly defined external-validity experiment and only after file-level rights/provenance/privacy approval.

## Zero-cost and execution boundary

The generator uses Python standard library only. It performs no network access, GPU work, model training, GitHub Actions, deployment or hardware interaction. No real images or external datasets are downloaded.
