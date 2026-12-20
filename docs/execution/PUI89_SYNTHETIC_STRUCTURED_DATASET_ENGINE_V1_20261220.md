# PUI89 Synthetic Structured Dataset Engine v1

**Status:** IMPLEMENTED as a dependency-free generator. Generated output must be separately audited and remains SYNTHETIC_ONLY.

## Run

```bash
python research_tools/parallel_synthetic_engine.py generate --scenarios 100 --variants 3 --seed 8901
python research_tools/parallel_synthetic_engine.py audit
```

The default run creates 3,600 records (12 topics × 100 scenario groups × 3 variants), split by scenario group into train/validation/test. Each topic receives its own JSONL file and SHA-256 entry in `manifest.json`.

## Scope and limits

The first executable slice generates structured numeric and geometry/sensor-state records. It does **not** render RGB images or videos, produce CAD meshes, reproduce calibrated real sensor physics, or represent field data. It is suitable for validating deterministic label generation, data schemas, split isolation, reproducibility, and downstream pipeline plumbing—not for claiming visual-model accuracy, real-world generalisation, safety, or Q1 novelty.

All labels are generated from known procedural state, geometry, or explicit deterministic rules. No human annotation, manual correction, or AI pseudo-labels are used. Scenario groups never cross dataset splits.

## Topic-specific coverage

- C01: procedural visual-appearance descriptors; observable appearance groups only, not biological maturity.
- C02: known 3D coordinates, object radius, camera projection and visibility.
- S01: slope/friction/roughness and robot-configuration traversability proxy.
- S02: separately controlled terrain and robot vibration sources.
- H01: identity-free occupancy count and zone state.
- H02: generated hazard events, sensor faults and modality validity.
- N01: handling-event states with generated IMU/contact features.
- N02: simplified thermal response with injected cooling degradation.
- V01: water-depth/road geometry and adverse-visibility descriptors.
- V02: asynchronous multimodal streams, injected faults and abstention targets.
- M01: generated flood depth, road-plane and rider-state hazard proxy.
- M02: simplified two-wheel stability margin and injected IMU faults.

## Audit

The audit checks per-file SHA-256, record counts, unique sample IDs, topic identity, allowed label provenance flags, evidence-class separation, presence of all three splits, and scenario-group leakage. A passing audit is a software/data-integrity result only; it is not independent physical validation.
