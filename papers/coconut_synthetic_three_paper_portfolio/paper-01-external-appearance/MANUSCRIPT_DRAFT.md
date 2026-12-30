# Paper 01 — Coconut external appearance classification

**Status: Public research draft. Experiments and results are not yet verified.**

## Title
**Thai:** การจำแนกลักษณะปรากฏภายนอกของผลมะพร้าวด้วยภาพสังเคราะห์และการสร้างข้อมูลอ้างอิงความจริงจากแบบจำลองอย่างเป็นระบบ

**English:** Synthetic-Image-Based Classification of Coconut External Appearance with Deterministic Simulator-Grounded Labels

## Structured abstract draft
**Background:** Image classification of coconut external appearance can be affected by illumination, viewpoint, occlusion, and surface variation.

**Objective:** Propose a synthetic-only pipeline for generating coconut-fruit appearance images and deterministic labels from explicit simulator state and a documented appearance taxonomy.

**Methods:** A parameterized fruit model and renderer will generate controlled variation in shape, size, surface appearance, orientation, lighting, camera pose, and occlusion. Labels and auxiliary attributes will be assigned from generating parameters and checked against scene metadata. The taxonomy and class boundaries must be fixed before confirmatory experiments.

**Evaluation:** Planned measures include per-class precision/recall/F1, macro-F1, balanced accuracy, confusion matrices, calibration, robustness under controlled rendering shifts, and scene/seed-held-out testing.

**Contribution sought:** A traceable image-generation and evaluation protocol in which labels are grounded in known simulator state. No novelty or performance improvement is asserted before literature review and experiments.

## Research questions
1. Can a parameterized scene generator produce repeatable images with labels deterministically derived from known simulator state?
2. How does classification performance change under held-out shape, surface, illumination, viewpoint, and occlusion conditions?
3. Which visual factors contribute most to classification errors under controlled ablation?
4. What synthetic-domain generalization limits remain without real-world validation?

## Proposed method
Define operational class criteria and boundary cases before data generation. Do not infer internal quality or biological properties from appearance unless a separately validated model supports that inference.

Each sample should retain sample and scene IDs; generator/taxonomy versions; seed; fruit parameters; camera intrinsics/extrinsics; coordinate frame; lighting and occlusion settings; labels; renderer version; configuration hash; and image/metadata SHA-256.

Ground truth is computed from known generating state and fixed taxonomy rules. The rendered image is an observation, not the source of truth. Ambiguous states must be marked UNKNOWN or excluded under a predeclared rule.

Partition by scene/tree/model family and seed rather than randomly splitting near-identical frames. Freeze split manifests before model fitting. Pre-register baselines, candidate models, metrics, and ablations after checking licenses, provenance, compute needs, and PUI89 origin restrictions.

## Evaluation plan
Report macro-F1, per-class precision/recall/F1, balanced accuracy, confusion matrix, calibration error, and uncertainty intervals. Include independent seeds and held-out scenes. Test illumination, camera pose, occlusion, texture variation, and unseen parameter combinations. Record failed runs and deviations.

## Reproducibility
Release generator source, configuration schema, taxonomy, split manifests, environment specification, run logs, metric scripts, and SHA-256 manifests when available and legally releasable. Record rendering nondeterminism separately.

## Limitations
Synthetic-only evaluation measures performance within the modeled domain. It does not establish performance on real coconut images, biological validity of the taxonomy, harvest readiness, or field generalization.

## Results
**Not yet available.** No sample counts, model scores, confidence intervals, ablation outcomes, or statistical significance claims are reported.

## Conclusion
To be written after protocol freeze and execution of the planned experiments.

## References
To be completed after a documented literature search and full-text appraisal. No references are fabricated in this draft.
