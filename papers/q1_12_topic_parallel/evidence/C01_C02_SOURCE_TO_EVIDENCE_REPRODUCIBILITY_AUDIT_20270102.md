# C01/C02 Source-to-Evidence Reproducibility Audit

**Date:** 2027-01-02  
**Reviewed baseline:** \`1e52c97970a57a4b3f9b9958df65853e8d0b4b79\`  
**Audit type:** Static source inspection; no code was executed in this audit.  
**Status:** Findings require remediation before clean-checkout reproducibility can be claimed.

## 1. C01 — tracked generator does not match the cited 6,000-image benchmark

### Files inspected
- \`src/pui89_core/c01_appearance.py\`
- \`tests/test_c01_appearance.py\`
- \`papers/q1_12_topic_parallel/evidence/C01_IMAGE_BENCHMARK_EVIDENCE_20270101.md\`
- \`papers/q1_12_topic_parallel/C01.md\`

### Direct source findings

1. The tracked \`src/pui89_core/c01_appearance.py\` identifies itself as a **schematic synthetic** generator. It renders a 96×96 ellipse with simple shading, random grain and a lower-edge leaf/branch overlay. This is not a physically based coconut mesh or a photorealistic orchard renderer.
2. Yaw and elevation only change the ellipse radii through cosine scaling. They do not render a 3D coconut under a camera pose, so the code does not model true viewpoint projection, surface self-occlusion or view-dependent geometry.
3. The occluder is a simple lower-edge overlay, not a parameterized leaf/frond geometry or a 3D occlusion scene.
4. The four labels are computed from a weighted score of hue, saturation, brightness and texture. The same synthetic variables are the source of the rendered appearance. This is a generator-defined task, not an independently validated natural coconut taxonomy.
5. The generator assigns \`family_id = i // 4\`, but calls \`_scene(seed, i)\` independently for every record. Thus the four rows in a family are not generated from one shared object with controlled multi-view camera changes. The family grouping alone does not prove that records are views of the same physical/synthetic object.
6. The tracked generator defaults to 256 samples per seed and emits PPM/PGM files. It does not itself implement the benchmark evidence's reported balanced 6,000-image, 1,200-object-group, five-view, 3,600/1,200/1,200 split pipeline.

### Source/evidence traceability gap

The 1 January evidence record names renderer \`pui89-c01-balanced-procedural-renderer-1.2\` and validation script \`validate_c01_v12.py\`. A recursive tree inspection of the audited baseline did not find that renderer or validation script. The tracked C01 code found was \`src/pui89_core/c01_appearance.py\` and its tests. Therefore, the 6,000-image benchmark results are documented in the repository, but the exact versioned generator and independent validation source needed to reproduce those exact results from a clean checkout were not found.

This is a **reproducibility HOLD**, not proof that the archived run did not occur. The benchmark may have been executed from a workflow artifact or an uncommitted/removed script; its exact provenance must be recovered before the results can be treated as independently reproducible.

### Required C01 actions

- Recover the exact v1.2 renderer, dataset-generation command, configuration, validator and metric scripts from the immutable workflow artifact/commit that generated the evidence.
- Commit those exact source files with a version tag and tests, or re-run the benchmark using a committed reproducible implementation.
- Reconcile the v1.2 benchmark with \`src/pui89_core/c01_appearance.py\`; explicitly mark the latter as legacy schematic if it is not the benchmark source.
- Fix family generation so each object identity has shared object-level material/geometry parameters and multiple camera/view nuisance observations. Do not merely assign adjacent sample IDs to one family.
- Replace the simple ellipse/strip renderer with a documented renderer capable of meaningful geometry, surface and occluder variation, or narrow the scientific claims to the actual schematic image generator.
- Validate that each view in an object group depicts the same underlying object and that all views remain in one split.
- Keep the four operational groups explicitly generator-defined until an independent agronomic/visual taxonomy review supports them.

## 2. C02 — the current topic generator is a restricted known-correspondence pinhole benchmark

### Files inspected
- \`src/pui89_core/topic_generators.py\` (C02 scenario generation and group-ID logic)
- \`research_tools/c02_group_conformal_baseline.py\`
- \`papers/q1_12_topic_parallel/evidence/C02_SYNTHETIC_5SEED_EVIDENCE_20270101.md\`
- \`papers/q1_12_topic_parallel/evidence/C02_GROUP_CONFORMAL_COMPARISON_20270101.md\`
- \`papers/q1_12_topic_parallel/C02.md\`

### Direct source findings

1. The C02 scenario generator defines four lateral pinhole views with fixed known intrinsics (fx=fy=800 px, principal point 640×360 px) and fixed known lateral offsets (-0.45, -0.15, 0.15, 0.45 m).
2. Target coordinates are generated directly in the camera coordinate frame. Visible-view pixels are projected from known geometry and perturbed by Gaussian pixel noise with sigma 0.35 px.
3. Occlusion is represented as a per-view Bernoulli mask. The generator has no image detector, instance segmentation, depth camera, realistic leaf/branch geometry, correspondence matching or camera-pose estimation.
4. The model receives projected pixel coordinates, the known intrinsics, known camera offsets and an explicit occlusion mask. This is a structured geometric observation benchmark with known correspondences and fixed calibration, not an end-to-end image-based 3D localization system.
5. The generator computes a projection residual from the injected noise variables and uses the resulting residual threshold as part of the KNOWN/UNKNOWN label eligibility rule. This is simulator-side evidence availability; it must not be re-described as an observed deployment-time reprojection residual unless the implementation actually estimates it from available observations.
6. The group-max conformal script uses the same structured observations and fixed calibration. Its documentation correctly says it is a synthetic comparator, not a reproduction of the cited visibility-aware conformal method.
7. The evidence reports that group-level nominal 95% coverage was not reached in every seed (two seeds below 95%) and that the group-max method increases mean radius. These negative results must remain visible in the manuscript.

### Required C02 actions

- Freeze the claim boundary as structured multi-view geometry unless a detector, matching and camera-calibration pipeline is actually implemented and validated.
- Add controlled outlier correspondence, missing-view, calibration drift, camera pose error and depth-noise experiments if the final scope includes them.
- Keep simulator-only projection residuals and latent geometry out of model inputs; document precisely how UNKNOWN is assigned.
- Add fair baselines for robust triangulation and uncertainty calibration; compare on identical observations and scenario groups.
- Improve scenario grouping using latent scene/object identity and camera-trajectory IDs rather than relying only on quantized observed pixels/masks.
- Increase independent scene groups if group-level uncertainty claims are retained; report finite-sample limitations.
- Do not claim guaranteed 95% group-conditional coverage based on current results.
- Obtain appropriate physical/analog camera evidence before claiming field-ready localization or robotic deployment.

## 3. Manuscript traceability and word counts at audited HEAD

| File | Word count (repository text, whitespace split) | Status at audited HEAD |
|---|---:|---|
| \`papers/q1_12_topic_parallel/C01.md\` | 3,936 | Evidence-bearing working draft; NOT submission-ready |
| \`papers/q1_12_topic_parallel/C02.md\` | 4,797 | Evidence-bearing working draft; NOT submission-ready |
| \`papers/q1_12_topic_parallel/C03.md\` | Not present | No independent manuscript found |

These counts are raw whitespace-token counts, not a journal-compliant word-count report. They exclude no special sections and should not be represented as publisher word counts.

## 4. Verification boundary

This document records static source inspection only. No Python tests, generator runs, model training, statistical re-analysis or artifact extraction were executed here. Do not infer a PASS from this audit. The findings are remediation requirements for the next authorized Coconut experimental stage after H02 → N01 gates pass.
