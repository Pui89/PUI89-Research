# Paper 01 — Coconut external appearance classification

**Document type:** Expanded manuscript protocol / draft  
**Evidence status:** PROPOSED. No experiment results, trained model, novelty clearance or independent validation are claimed.  
**Canonical anchor:** C01 — Coconut Harvest AI.

## Title

**Thai:** การจำแนกลักษณะปรากฏภายนอกของผลมะพร้าวด้วยภาพสังเคราะห์และการสร้างข้อมูลอ้างอิงความจริงจากแบบจำลองอย่างเป็นระบบ

**English:** Synthetic-Image-Based Classification of Coconut External Appearance with Deterministic Simulator-Grounded Labels

## Abstract

**Background:** Automated classification of visible coconut appearance can be confounded by illumination, viewpoint, surface variation, occlusion and rendering conditions. Labels inferred from images alone may be ambiguous and difficult to reproduce.

**Objective:** Specify a synthetic-only pipeline for generating coconut appearance images with labels derived from explicit simulator parameters and a versioned operational taxonomy.

**Methods:** A parameterized fruit and scene generator will vary geometry, appearance parameters, camera pose, illumination, background and occlusion. Deterministic rules will map declared generating parameters to operational appearance groups. Every image will be linked to scene state, seed, generator version, label-rule version and cryptographic hashes. Data partitions will be grouped by independent scene/object parameter families to reduce leakage.

**Evaluation:** Planned evaluation includes fixed non-learning baselines, eligible learned baselines after rights review, per-class precision/recall/F1, macro-F1, balanced accuracy, confusion matrices, calibration, abstention coverage and robustness under held-out rendering conditions. Repeated seeds and uncertainty intervals will be reported.

**Results:** Not available. No data-generation run, trained model, metric or statistical comparison is claimed in this draft.

**Conclusion:** The protocol is intended to make synthetic appearance labels auditable and repeatable. Any conclusions will be limited to the declared synthetic domain unless independent real-world evidence is later approved and collected.

## Keywords

Coconut; synthetic images; deterministic ground truth; procedural rendering; appearance classification; domain shift; reproducibility; uncertainty.

## 1. Introduction

External appearance inspection is a visual task in which surface colour, texture, shape cues and visible defects may be affected by imaging conditions. A classifier can exploit incidental cues such as background, illumination or renderer signatures rather than stable object attributes. Synthetic data can support controlled experiments, but only when the generation process and label semantics are explicit.

The present work is restricted to observable external-appearance groups. It does not infer biological maturity, internal quality, cultivar, harvest readiness or safety. Those properties require separate operational definitions and independent reference evidence.

The study asks whether a parameterized generator can create repeatable images with deterministic labels and whether baseline classifiers remain stable under controlled, held-out visual changes.

## 2. Literature review and research gap

The review must cover: (i) coconut and agricultural-product visual inspection; (ii) fruit appearance taxonomies and inter-class ambiguity; (iii) procedural/synthetic image generation; (iv) domain randomization and synthetic-to-real limitations; (v) label provenance and simulator-grounded annotation; and (vi) leakage-resistant evaluation and calibration.

**Search protocol to execute:** search scholarly databases and publisher repositories using combinations of “coconut external appearance classification”, “coconut image analysis”, “fruit surface defect classification”, “synthetic agricultural images”, “procedural fruit rendering”, “simulator ground truth”, “domain randomization agriculture”, and “dataset leakage”. Record database, exact query, date, filters, result count, deduplication, inclusion/exclusion decisions and full-text availability. Appraise the closest work at claim level.

**Research gap status:** NOT ESTABLISHED. The potential contribution is a traceable mapping from controlled appearance parameters to an operational taxonomy and a leakage-resistant synthetic evaluation protocol. This is not a novelty claim until compared with closest prior art.

## 3. Objectives and research questions

1. Define an operational taxonomy of observable external appearance groups with explicit boundary and UNKNOWN rules.
2. Implement a parameterized synthetic image generator whose labels are determined from known scene state.
3. Evaluate repeatability and classification robustness across held-out objects, scenes, seeds and visual conditions.
4. Quantify failure modes and the limits of synthetic-only conclusions.

Hypotheses, if used, must be preregistered after the taxonomy and baselines are frozen. No hypotheses are declared confirmed in this draft.

## 4. Materials and methods

### 4.1 Study design

A controlled synthetic experiment will be conducted. Freeze the taxonomy, generator configuration, random-seed policy, split manifest, baselines, metrics and analysis plan before confirmatory runs. Keep exploratory runs separate from the locked test set.

### 4.2 Appearance taxonomy

Define each class using measurable generator parameters and operational visual criteria. Document inclusions, exclusions, borderline states and UNKNOWN conditions. Do not label biological maturity or internal properties from visual appearance. Store taxonomy version and rule ID with every sample.

### 4.3 Synthetic scene and image generation

Parameterize fruit geometry and pose; surface colour/texture/material parameters; camera intrinsics and extrinsics; distance and viewpoint; illumination direction/intensity/colour; shadows and reflections; background; blur/noise; and partial occlusion. Use deterministic seeds and preserve the full parameter record.

The renderer output is an observation. The source of truth is the generating state and deterministic taxonomy rule. Reject or mark UNKNOWN any sample whose declared state does not map unambiguously to a class.

### 4.4 Automatic ground truth and provenance

Each record should include sample_id, scene_id, object_id, seed, generator_version, renderer_version, taxonomy_version, parameter values, camera calibration, image dimensions, label, rule_id, split_id, configuration hash and SHA-256 for image and metadata. Validate schema, uniqueness, hash integrity, deterministic regeneration and label-rule consistency.

### 4.5 Dataset split and leakage control

Split by object identity, scene family, orchard configuration and/or generation-seed groups—not by adjacent frames or near-duplicate images. Freeze split manifests before training. Audit duplicate and near-duplicate content, parameter overlap and class balance. Keep a final test partition untouched during model selection.

### 4.6 Baselines and candidate methods

Begin with transparent colour/texture rules and classical feature-based baselines such as HSV statistics and GLCM features with SVM or Random Forest. A learned image model may be included only after software/model license, provenance, compute and origin review. Baselines and model versions must be fixed before confirmatory evaluation.

### 4.7 Equipment, computer and software

No experiment equipment or execution environment is asserted as already used. Before a run, record:
- Host computer make/model, CPU, RAM, GPU and VRAM, storage, operating system and driver versions.
- Camera/rendering setup and any physical calibration target only if actually used.
- Simulator/renderer name and exact version; Python/runtime version; package lockfile; image-processing and ML library versions.
- Training configuration, precision, batch size, worker count, random seeds, hardware utilization and runtime.
- License, provenance and country-of-origin review for software, model weights, assets and dependencies. Exclude China-origin models, weights, compute/cloud, hardware, sensors and platform dependencies.

The initial design is compatible with a local, zero-cost workflow. Actual tools and versions must be filled from execution logs, not assumed.

### 4.8 Evaluation metrics

Report per-class precision, recall and F1; macro-F1; balanced accuracy; confusion matrix; calibration error and reliability diagrams; abstention/UNKNOWN coverage; performance by lighting, viewpoint, distance, occlusion and held-out parameter family; and uncertainty intervals across independent seeds. Define metric formulas and decision thresholds before testing.

### 4.9 Statistical analysis

Predeclare the independent experimental unit, seed count, paired/unpaired comparisons, confidence-interval method, multiple-comparison handling and missing-run policy. Avoid treating correlated frames as independent samples. Report effect sizes and uncertainty, not only point estimates.

## 5. Experimental results

**Status: NOT RUN / NOT AVAILABLE.** Populate this section only from immutable run outputs. Required tables include dataset composition by split/class/condition, baseline metrics, per-condition metrics, ablations, calibration and failure analysis. Every table must link to configuration, seed and raw metric files. No placeholder numbers should be presented as results.

## 6. Figures and tables

Planned figures (to be generated from actual assets/scripts):
1. Study workflow: parameterized fruit/scene → renderer → deterministic taxonomy rules → image/metadata pair → split audit → classifier → evaluation.
2. Example synthetic images across the approved appearance groups and controlled nuisance conditions. Label as illustrative until generated by the released pipeline.
3. Dataset split and parameter-coverage visualization.
4. Confusion matrix and per-class performance, only after test execution.
5. Robustness curves across illumination, viewpoint and occlusion, only after execution.

Planned tables: taxonomy/rules; generator parameters/ranges; software/hardware environment; split manifest summary; baseline and ablation results; failure/UNKNOWN cases. No synthetic chart values are to be invented.

## 7. Discussion

Discussion must distinguish label determinism from label validity: deterministic rules guarantee reproducibility of the declared taxonomy, not biological truth. Discuss shortcut learning, renderer bias, class-boundary ambiguity, distribution coverage, calibration, uncertainty and domain shift. Compare claims with appraised literature only after the review is complete. Do not infer real-world coconut performance from synthetic test scores.

## 8. Limitations

Synthetic-only results are conditional on the modeled geometry, materials, renderer and parameter ranges. They do not establish performance on real coconut images, biological validity, internal quality, harvest readiness or field generalization. Unmodeled appearance factors and rendering artifacts may dominate results.

## 9. Conclusion

**Pending experiments.** The intended contribution is a reproducible, simulator-grounded synthetic-image and label-generation protocol for external-appearance classification. Final conclusions require implementation, locked evaluation, statistical analysis and independent review.

## 10. Declarations

- **Author(s)/affiliation(s):** To be confirmed by the actual contributors; do not invent.
- **Author contributions:** To be completed using verified contributions.
- **Funding:** State actual funding or “No external funding” only after author confirmation.
- **Competing interests:** Author declaration required.
- **Ethics/permissions:** Confirm that generated assets and dependencies have appropriate rights; no human/animal study is claimed.
- **Data availability:** Generator, configuration, manifests and outputs to be released only when implemented and rights-cleared.
- **Code availability:** Repository paths and exact commit to be inserted after code is committed and tested.
- **Acknowledgements:** Include only with permission.

## 11. References

**Pending source-level literature review.** Add complete bibliographic records with DOI/URL and appraisal notes after verification. No unverified references are included.

## 12. Supplementary materials

Planned: taxonomy specification; generator schema; seed/split manifests; rights/provenance manifest; environment lockfile; run commands; raw logs; metric scripts; SHA-256 manifest; and reproducibility checklist.
