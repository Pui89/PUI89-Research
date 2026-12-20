# C01 — Synthetic Data and Automatic Ground-Truth Specification

**Canonical ID:** C01  
**Product:** Coconut Harvest AI  
**Canonical working title:** Automatic Coconut Appearance-Group Classification under Visual Variations  
**Version:** 1.0  
**Date:** 2026-12-20  
**Status:** DOCUMENTED / PROPOSED — design specification only. No generator, dataset, model, training, test, novelty clearance or physical validation is claimed.

## 1. Research boundary

C01 classifies **four operational groups of observable external coconut appearance** under controlled visual variations.

C01 does not infer or claim:
- biological maturity, ripeness, harvest readiness or harvesting safety;
- internal flesh/water quality, cultivar, genetics or disease;
- fruit age, provenance or any unobserved biological property.

The four group IDs are opaque operational labels: `G0`, `G1`, `G2`, and `G3`. They must not be renamed with biological or agronomic meanings. Before dataset generation, the Founder must approve a visual reference definition for each group using observable external appearance only. Until that approval exists, the taxonomy is **PROPOSED / NOT YET FROZEN**.

## 2. Falsifiable research question

Under a declared synthetic appearance domain, can a classifier identify the four operational appearance groups while remaining stable under nuisance changes in illumination, viewpoint, scale, background, surface texture rendering and partial occlusion?

Primary hypothesis: a model trained with controlled, physically plausible appearance variation will improve macro-F1 and worst-group recall on held-out combinations of nuisance factors over a simple image-only baseline, without relying on background or rendering shortcuts.

This is a synthetic-domain hypothesis. It does not establish performance on real orchard imagery.

## 3. Minimum synthetic scene specification

Use a parameterized 3D scene with a coconut-shaped object and a calibrated virtual camera. A lightweight free/local renderer may be selected at implementation time; no renderer is mandated by this document.

### 3.1 Class-defining appearance parameters

Each sample receives one group ID from the scene configuration. The group-conditioned appearance profile must be represented explicitly in the generator configuration, including the applicable:
- base surface colour in a declared colour space;
- colour variation range and spatial distribution;
- surface reflectance/roughness range;
- visible fibre/texture density and scale;
- deterministic surface-marking or pattern parameters, where included.

The four group profiles must be specified as non-overlapping or explicitly bounded parameter distributions before generation. Do not derive group labels from a model prediction or from an undocumented visual heuristic. Do not use these profiles to imply maturity or cultivar.

### 3.2 Nuisance and scene parameters

Randomize independently where physically plausible:
- illumination intensity, direction, colour temperature and shadow softness;
- camera azimuth, elevation, distance, focal length and exposure;
- object rotation, projected scale and image position;
- neutral orchard/background geometry, soil/leaf clutter and background colour;
- partial occlusion fraction and occluder type;
- renderer sampling/noise and compression, if included.

Keep class-defining parameters and nuisance parameters separately recorded. Prevent nuisance variables from becoming proxies for group ID: every group must appear across the supported nuisance-factor ranges and scene contexts.

### 3.3 Exclusions

Do not generate labels from tree location, bunch position, cultivar metadata, harvest date, internal anatomy, human judgement or any inferred biological stage. Avoid synthetic features that encode the group through a fixed background, camera angle, lighting preset, object pose or file naming pattern.

## 4. Automatic ground-truth derivation

Ground truth is the group ID explicitly assigned by the deterministic scene configuration **before rendering**.

For every sample, persist:
- `sample_id` and `group_id` (`G0`–`G3`);
- generator and scene-schema version;
- complete class-defining parameter record;
- nuisance-factor record and camera calibration;
- random seed and deterministic scene/configuration hash;
- renderer/version and render settings;
- image file SHA-256 after generation;
- generation timestamp and evidence class (`SYNTHETIC`).

The label pipeline must read the scene configuration, not inspect the rendered image to guess the label. If the configuration is missing, invalid, contradictory or outside the frozen group definitions, assign `UNKNOWN` and exclude it from supervised group scoring while retaining it in an audit log.

No human annotation, manual label correction or AI pseudo-labeling is permitted. AI predictions are never ground truth.

## 5. Counterfactual and quality controls

Generate paired counterfactuals from the same class-defining object parameters while changing one nuisance factor at a time (for example, illumination or viewpoint). The expected group label must remain unchanged.

Required checks before model training:
1. **Configuration validity:** every group configuration satisfies its approved parameter bounds.
2. **Label consistency:** the persisted label exactly matches the pre-render scene configuration.
3. **Coverage:** all four groups span the declared nuisance ranges; report per-factor and joint coverage.
4. **Shortcut audit:** test whether background, lighting, camera, seed, filename or renderer metadata alone predicts group above a predeclared leakage threshold.
5. **Counterfactual invariance:** paired nuisance-only changes preserve the group label.
6. **Physical plausibility:** review parameter bounds against documented external-material appearance and rendering assumptions; unsupported bounds remain explicitly provisional.
7. **Integrity:** verify file hashes and generator/configuration hashes.
8. **Split leakage:** keep base object instances, parameter seeds and counterfactual families within one split.

A failed or unrun check is `NOT YET VERIFIED`, not PASS.

## 6. Dataset split design

Use grouped splits by base object/appearance-parameter family and generation seed, not random image-level splitting. Keep all counterfactual variants of one base object in the same split.

Recommended initial allocation: 70% train, 15% validation and 15% test by grouped base-scene families. Freeze the split manifest before training. The test set must include held-out combinations of nuisance factors; report both in-distribution and factor-combination stress results separately.

These percentages are a proposed starting configuration, not a claim that data have been generated.

## 7. Baselines and evaluation

### Baselines
- majority-class and class-prior baseline;
- simple colour/texture feature baseline with a conventional classifier;
- compact image classifier selected only after model licence, commercial-use and AI-training rights screening.

### Primary metrics
- macro-F1 (primary);
- balanced accuracy;
- per-group precision, recall and F1;
- confusion matrix;
- calibration (Brier score and/or expected calibration error);
- selective risk versus coverage when the model can abstain.

### Robustness and ablations
- performance by illumination, viewpoint, occlusion, scale and background strata;
- worst-group recall and worst-condition macro-F1;
- counterfactual prediction consistency;
- ablations removing colour, texture, background/context and nuisance augmentation;
- shortcut-only probes using background, illumination, camera metadata and seed-related fields.

Pre-register the primary metric, minimum acceptable baseline improvement, worst-group floor, calibration tolerance and rejection criteria before final evaluation. Threshold values remain **NOT YET SET** until the generator domain and study design are approved; do not invent PASS thresholds after seeing test results.

## 8. Model and resource gates

- Use only free/local tooling and models whose exact licence permits the intended commercial use and AI training.
- Apply PUI89 origin/control restrictions to models, weights, compute, hardware, cloud and platform dependencies.
- No paid API, paid cloud/GPU, paid dataset, Kaggle or purchase.
- Dataset files may be synthetic, but any external textures, HDRIs, materials, code or pretrained weights still require file-level provenance and rights screening.
- Keep the initial pipeline small: scene generator → deterministic labels → integrity/quality checks → baseline → independent evaluation. No dashboard, hosted service, API or MCP is required.

## 9. Implementation sequence and evidence gates

| Step | Deliverable | Status at specification time |
|---|---|---|
| C01-G0 | Founder-approved four-group visual reference definitions | NOT YET APPROVED |
| C01-G1 | Versioned parameter schema and group-conditioned profiles | PROPOSED |
| C01-G2 | Minimal synthetic scene generator | NOT IMPLEMENTED |
| C01-G3 | Deterministic metadata-to-label exporter | NOT IMPLEMENTED |
| C01-G4 | Hash, coverage, counterfactual, shortcut and split-leakage checks | NOT IMPLEMENTED |
| C01-G5 | Baselines and frozen evaluation protocol | NOT IMPLEMENTED |
| C01-G6 | Synthetic dataset generation and retained manifests | NOT RUN |
| C01-G7 | Training and independent synthetic evaluation | NOT RUN |
| C01-G8 | Real-image transfer study, only after file-level rights approval | NOT STARTED |

Advancement is evidence-based. Documentation does not count as implementation, dataset generation, training, testing or validation.

## 10. Required output artifacts for the future implementation

- versioned generator configuration/schema;
- source code and exact dependency versions;
- deterministic label manifest;
- generation log and fixed-seed record;
- SHA-256 manifest for generated files;
- group/factor coverage report;
- counterfactual consistency report;
- shortcut/leakage report;
- frozen grouped split manifest;
- baseline and evaluation configuration;
- retained test outputs, failure cases and limitations.

## 11. Current decision

**Decision: CONDITIONAL / HOLD for generator implementation.**

The research scope and automatic-GT mechanism are documented. The critical unresolved dependency is Founder approval of the four operational visual group definitions. Do not generate a labelled training dataset until G0 is approved. No novelty, real-world performance or product-readiness claim is made.
