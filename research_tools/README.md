# Lightweight Q1 Research Utilities

These tools are intentionally dependency-free and CPU-friendly.

## Founder-directed synthetic-only 12-topic generator

The PUI89-authored analytical generator creates synthetic records for C01–M02, with deterministic latent-state labels, noisy sensor-like observations, scenario-group IDs and SHA-256 manifests. It does not ingest external datasets or claim physical validation.

```bash
python research_tools/generate_synthetic_12topic_v1.py --n 1000 --seed 89 --noise-fraction 0.02 --workers 12
python -m unittest discover -s research_tools -p 'test_generate_synthetic_12topic_v1.py' -v
```

Source implemented; local execution and tests remain NOT YET VERIFIED.

## Dataset leakage audit

Prepare a CSV manifest with required columns `sample_id,split` and optional columns `sha256,group_id,source_id`.

Example:

```csv
sample_id,split,sha256,group_id,source_id
img-001,train,abc123,orchard-a/tree-01,session-01
img-002,train,def456,orchard-a/tree-01,session-01
img-003,test,987xyz,orchard-b/tree-02,session-09
```

Run:

```bash
python research_tools/leakage_audit.py data_manifest.csv --output leakage_report.json
```

Exit codes: 0 = passed, 1 = leakage or manifest errors, 2 = fatal input/schema error.

The audit checks duplicate sample IDs and whether identical hashes, groups or source IDs cross dataset splits. It cannot prove that a dataset is leakage-free: choose grouping keys that reflect the true independent sampling unit (e.g. orchard/tree/capture session, site/time, building/layout, route/vehicle/rider). It does not inspect image pixels or infer hidden near-duplicates.

## Tests

```bash
python -m unittest discover -s research_tools -p 'test_*.py'
```

No third-party package is required.


## Media intake hard gate

The bounded media intake script uses the `PUI89_COMMERCIAL_USE_ONLY` manifest policy. Every asset must explicitly declare commercial permission, an allow-listed exact licence identifier, origin country, rights holder, HTTPS source page and licence evidence. China-origin media is eligible for intake; media origin/capture location is not a technology-origin exclusion. Non-commercial/research-only, unknown and incomplete rights records remain rejected or held. China-origin or China-controlled models, weights, compute, hardware, sensors, robots and technology dependencies remain excluded under the separate technology-sourcing policy. A metadata pass is only a candidate gate: a human must still review the exact asset's terms and provenance before training or product use.

Run its dependency-free unit tests with:

```bash
python -m unittest discover -s scripts -p 'test_internal_media_intake.py'
```


### Download safety gate

The intake command is metadata-only by default and makes no network requests. Downloading requires both the explicit `--download-approved` command-line flag and a complete `pui89_human_review` record for the exact asset (`status=APPROVED`, named reviewer, timezone-aware review timestamp, HTTPS evidence URL, and scope `COMMERCIAL_ML_TRAINING_AND_PRODUCT_USE`). ShareAlike and unknown licences remain on hold. A metadata pass or a review record does not replace final file-level verification before training.

Example metadata-only run:

```bash
python scripts/internal_media_intake.py --manifest datasets/sources/internal_media_manifest.json --out intake
```

Do not add approval records or pass `--download-approved` until the Founder-authorized review is complete.


## Single-image 3D engineering research baseline (synthetic-only)

A dependency-free CPU-first prototype is available in `single_image_3d.py`.

It currently provides:
- deterministic analytic box-CAD ground truth (synthetic geometry only);
- explicit visible/occluded-axis metadata and UNKNOWN handling;
- dimensional MAE/RMSE/bias and optional false-accept accounting;
- conservative image metadata/scale evidence gate (does not inspect image pixels);\n- coplanar reference-scale calibration and in-plane span estimation with first-order uncertainty (not full camera calibration);
- grouped split-leakage audit by CAD family, hash and source ID;
- empirical predicted-error-bound coverage summary;\n- six-product research-scope policy that blocks safety-critical release and out-of-scope claims;
- source-rights gate and inspection records that never promote predictions to ground truth.

Run tests:

```bash
python -m unittest discover -s research_tools -p 'test_single_image_3d.py' -v
```

Run the synthetic demonstration:

```bash
python research_tools/single_image_3d_demo.py
```

**Critical limitation:** this is not an Image-to-3D neural network, image parser, CAD importer, camera calibration system or certified measurement instrument. It does not download data, install dependencies, train weights, or infer hidden geometry. The image gate accepts caller-supplied metadata only. Thresholds are placeholders pending task-specific calibration. Physical accuracy remains unvalidated.


## Synthetic CAD image benchmark generator

The prototype now includes a deterministic orthographic box renderer and a dataset generator. It writes PPM images, CAD-derived JSON labels, SHA-256 hashes, and a JSONL manifest. Multiple views from one CAD family stay in one split.

```bash
python research_tools/generate_synthetic_box_dataset.py --out /tmp/pui89_box_data --families 30 --views-per-family 3 --seed 8901
python -m unittest discover -s research_tools -p 'test_single_image_3d.py' -v
```

The generator uses only the Python standard library. It creates simple box primitives, not arbitrary CAD parts or photorealistic smartphone imagery. Run the split-leakage audit on the resulting manifest before any model experiment. Do not treat synthetic results as physical metrology evidence.

## Section 1 multimodal + physics/geometry synthetic generator v2.1

The v2.1 extension adds synchronized procedural RGB frames, semantic PGM masks, normalized inverse-depth proxy maps, topic-specific analytic time-series signals, and per-frame deterministic labels for all 12 Section 1 topics. Latent scenario state is written separately from the model-facing index.

```bash
python research_tools/generate_section1_physics_v21.py --scenarios 10 --frames 20 --fps 10 --seed 89
python -m unittest research_tools.test_generate_section1_physics_v21 -v
```

Source and tests are implemented on the research branch. Execution and generated outputs remain NOT YET VERIFIED. RGB is procedural, depth is an 8-bit inverse-depth proxy (not metric depth), and analytic dynamics are not calibrated physical simulation. See [v2.1 technical specification](../docs/q1-publication/PUI89_SECTION1_PHYSICS_GEOMETRY_LAYER_V21_20261221.md).


### Section 1 cross-topic integrity audit v1.0

Run the structural audit after generating the complete physics_v21 portfolio:

\`\`\`bash
python research_tools/audit_section1_physics_v21.py build/section1/physics_v21 --report build/section1/physics_v21_audit.json
python -m unittest research_tools.test_generate_section1_physics_v21 research_tools.test_audit_section1_physics_v21 -v
\`\`\`

The auditor checks 12-topic coverage, expected scenario/frame counts, PPM/PGM dimensions and payload sizes, semantic/depth ranges, signal row counts and finite values, frame timestamps, deterministic label recomputation, model-index/latent-audit separation, H02 leak cross-modal consistency, and the generator's ordered rendered-modality SHA-256 digest. Exit code 1 indicates structural failure; 0 means no structural failures (NOT a scientific or physical validation pass).

The report deliberately marks statistical feature-target leakage as NOT_TESTABLE: structural checks cannot establish independence or detect every correlated/proxy feature. Inspect all NOT_TESTABLE findings before model training. No generated data, test execution, training, or validation is claimed until actually run and recorded.
