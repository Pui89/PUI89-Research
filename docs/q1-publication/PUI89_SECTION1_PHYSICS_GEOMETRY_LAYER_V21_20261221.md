# Section 1 — Physics & Geometry Layer v2.1

**Status: IMPLEMENTED in source on the research branch. Runtime tests and generated outputs are NOT YET VERIFIED.**

## What v2.1 adds

The v2.1 extension uses the v2 procedural scene generator and adds a shared scenario clock, topic-specific analytic trajectories, image-aligned semantic masks, normalized inverse-depth proxy maps, time-series signals, and per-frame deterministic labels.

For every topic C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01, and M02, it creates:
- RGB frame sequence: PPM P6.
- Semantic segmentation sequence: PGM P5, IDs 0 background, 1 object, 2 water.
- Depth-like sequence: PGM P5, 8-bit normalized inverse-depth proxy.
- Time-aligned sensor/physics CSV with per-frame timestamp and label.
- Model index JSONL without latent state.
- Separate latent audit JSONL with seed and scenario state.
- Portfolio manifest with SHA-256 over rendered RGB, mask, and depth bytes.

## Run

```bash
python research_tools/generate_section1_physics_v21.py --scenarios 10 --frames 20 --fps 10 --seed 89
python -m unittest research_tools.test_generate_section1_physics_v21 -v
```

Default output: `build/section1/physics_v21`. The generator uses only the Python standard library.

## Important modality and scientific limitations

- RGB is a simple procedural raster scene, not photorealistic rendering.
- Segmentation IDs are exact only for the generator's simplified geometric shapes.
- The depth map is an 8-bit normalized inverse-depth proxy, **not metric depth**, calibrated stereo, or LiDAR.
- Analytic trajectories are topic-specific simplified models. They are not coupled multibody simulation, validated thermal-fluid simulation, or hardware-calibrated sensor forward models.
- Signals are sampled on a shared frame clock. V02 explicitly models a radar timestamp offset, but this is not a complete asynchronous middleware/replay system.
- Per-frame labels are deterministic from scenario state and analytic outputs. They are not human labels or AI pseudo-labels.
- Latent audit files must never be concatenated into model inputs. Perform feature-target leakage checks before training.
- Physical validation, model training, statistical validity, novelty, and Q1 readiness are not established by generator output.


## v2.1.1 corrective refinement

- H02 now has an explicit `leak_present` latent variable independent of `obstacle`; the humidity/leak proxy and deterministic event label are driven by the leak state, not by an obstacle surrogate.
- The test suite now includes an H02 independence check and checks that segmentation values remain within the declared semantic IDs and depth proxy values remain in the valid 8-bit range.
- The inherited v2 renderer still draws obstacle geometry separately. H02 leak visual appearance is not yet rendered as a physically distinct wet-surface pattern; this remains a known modality-consistency gap.

This implementation is a reproducible synthetic research prototype. Mark TESTED only after the supplied tests are actually executed in a supported Python environment.


## v2.1.2 modality-consistency refinement

- H02 leak state is now rendered as a distinct wet-surface region in RGB and semantic mask (ID 2), with the same region represented in the depth proxy.
- The legacy v2 H02 sensor proxy and scenario label now use `leak_present`, rather than incorrectly using the independent obstacle variable.
- Segmentation/depth overlap priority now follows the RGB renderer's draw order for water and obstacle geometry.
- Tests now assert a leak scenario's RGB wet-surface pixel and corresponding semantic water-mask pixel, in addition to deterministic leak/obstacle independence, modality file counts, reproducibility, valid semantic IDs, and depth range.

**Remaining limitations:** this is still a small procedural raster renderer. A few visual cues (e.g. sensor-fault markers and terrain appearance) are not represented as separate semantic classes; depth remains a relative proxy. The test suite has been authored and committed but has **NOT YET BEEN EXECUTED** in this environment. Dataset generation and all model/physical validation remain **NOT YET VERIFIED**.


## v1.0 cross-topic automated integrity audit

A dependency-free auditor and regression test suite are now implemented:

- \`research_tools/audit_section1_physics_v21.py\`
- \`research_tools/test_audit_section1_physics_v21.py\`

The audit checks all 12 topic folders; scenario pairing between model and latent indexes; expected frame and signal counts; PPM/PGM headers, dimensions and payload lengths; semantic IDs and depth-proxy ranges; finite signal values; exact frame-clock timestamps; deterministic per-frame label recomputation; model-index exclusion of latent fields; H02 leak RGB/mask/depth agreement; and recomputation of the generator's ordered rendered-modality SHA-256 digest.

Run only after generating data:

\`\`\`bash
python research_tools/audit_section1_physics_v21.py build/section1/physics_v21 --report build/section1/physics_v21_audit.json
python -m unittest research_tools.test_generate_section1_physics_v21 research_tools.test_audit_section1_physics_v21 -v
\`\`\`

**Interpretation:** FAIL means a structural integrity check failed. CONDITIONAL means structural checks passed but at least one item is explicitly NOT_TESTABLE. In particular, statistical feature-target leakage cannot be proven absent by this structural audit; correlated/proxy features require a separate scientific review and controlled ablation. A clean audit is not evidence of model performance, physical validity, novelty, or Q1 readiness.

**Execution status:** auditor and tests are committed as source. They have NOT YET BEEN EXECUTED. Dataset generation and audit results are NOT YET VERIFIED.
