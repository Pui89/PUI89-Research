> **FOUNDER DECISION — RETIRED 2027-01-02:** This topic is removed from the active research portfolio and journal-submission plan. This file is preserved as historical research/evidence only. Do not schedule new experiments, advance gates, count it among active topics, or submit it. Existing results and limitations remain part of the audit trail.

# C01 Full-Paper Manuscript Draft v0.1

**Canonical topic:** C01 — Automatic Coconut Appearance-Group Classification under Visual Variations  
**Product:** Coconut Harvest AI  
**Manuscript status:** ARCHIVED — NOT FOR JOURNAL SUBMISSION (Founder decision 2027-01-02).
**Evidence status:** Protocol documented; dataset generation, implementation, training, testing and validation are NOT YET VERIFIED.  
**Version date:** 25 December 2026  
**Author details:** [Author names, affiliations, corresponding-author details and contribution statements to be confirmed by the human author.]  
**Target journal:** NOT SELECTED. Journal quartile, scope, fees, licence and submission requirements must be checked at the time of submission.

> **Research-integrity notice.** This is a structured full-paper draft based on the canonical topic registry and documented protocol. It does not report completed experiments. Bracketed fields are unresolved research decisions or evidence slots. No results, performance values, novelty, dataset size, model training or validation are claimed. Do not submit until all mandatory evidence gates are closed.

---

## Title

**Automatic Coconut Appearance-Group Classification under Visual Variations: A Synthetic-First, Deterministic-Ground-Truth Research Protocol**

## Abstract

Reliable visual classification of coconut external appearance is a potential component of agricultural monitoring and robotic perception, but field imagery varies with illumination, viewpoint, surface appearance, occlusion and background. This paper specifies a synthetic-first research framework for classifying four operational groups of observable coconut appearance while keeping the target strictly separate from biological maturity, internal quality, cultivar, harvest readiness and harvesting safety. The proposed workflow generates parameterized coconut-like visual scenes and assigns labels through versioned deterministic rules applied to generator-controlled appearance parameters. It is designed to avoid human annotation, manual label correction and model-generated pseudo-labels. The evaluation plan compares deterministic colour and texture baselines with classical machine-learning classifiers and, only if justified by the available evidence and compute budget, a compact visual model. Data splits are to be grouped by independently generated object identities and held-out parameter combinations to reduce leakage. Performance will be assessed using macro-F1, per-group precision and recall, confusion matrices, view-consistency measures, calibration and abstention coverage, with separate reporting across lighting, viewpoint, blur, occlusion and background conditions. At the current stage, the class taxonomy, generator implementation, dataset, trained models and experimental results have not been verified. Accordingly, this manuscript reports a reproducible study design rather than empirical findings. The work can support a defensible evaluation only after the class rules, synthetic-to-real limitations, implementation and locked test protocol are independently checked.

**Keywords:** coconut; agricultural computer vision; appearance classification; synthetic data; automatic ground truth; domain variation; reproducibility; uncertainty estimation

---

## 1. Introduction

### 1.1 Background

Computer vision for agricultural systems must operate under variation in object appearance and acquisition conditions. In orchard and plantation environments, the same target may be observed from different viewpoints and distances, under changing illumination, against complex foliage and with partial occlusion. These variations can change measured colour, texture and apparent shape even when the underlying object has not changed. A classifier intended to describe visible appearance therefore needs a target definition that is observable, operational and distinct from biological or operational conclusions that cannot be established from an image alone.

Coconut perception has been studied in the context of robotic harvesting. Divyanth et al. developed an attention-guided Faster R-CNN system to detect coconut clusters and distinguish non-occluded from leaf-occluded bunches. Their study used field-acquired RGB images and reported detection metrics for those two occlusion classes. This is important adjacent work, but its target is cluster detection and occlusion condition rather than the four-group external-appearance classification defined by the present canonical topic. The distinction must not be overstated: the existence of a different class definition does not itself establish scientific novelty.

### 1.2 Problem definition

This study addresses the following bounded problem:

Given an image or image sequence containing a visible coconut-like object, estimate one of four predefined operational groups of external appearance, or return an UNKNOWN/abstain state when the available visual evidence is insufficient or outside the declared operating conditions.

The target is limited to visible external appearance. It does not estimate biological maturity, internal quality, cultivar, harvest readiness, cutting position, reachability, or harvesting safety. These properties require different evidence and, where relevant, independent physical or biological measurements.

The four class names, decision rules and boundary conditions are not yet frozen in the available evidence. They are therefore represented below as G1–G4 and must be defined and approved before any data generation or model training. No class semantics should be inferred from colour alone without an explicit operational basis.

### 1.3 Research questions

- **RQ1:** Under controlled synthetic imaging variation, can deterministic colour and texture descriptors distinguish the four approved external-appearance groups?
- **RQ2:** How does performance change under held-out illumination, viewpoint, distance, blur, occlusion and background conditions?
- **RQ3:** Does combining colour and texture information improve group-level performance over either feature family alone?
- **RQ4:** Can a predeclared abstention rule reduce unsupported predictions on unobservable or out-of-distribution samples, and what coverage–risk trade-off does it produce?
- **RQ5:** To what extent do conclusions obtained from synthetic images remain valid when evaluated on a separately rights-approved real-image set with independent reference labels?

RQ5 is conditional. It cannot be answered until lawful real-image sources and independent reference measurements are available. Synthetic labels must not be represented as real-world biological truth.

### 1.4 Hypotheses

- **H1:** A combined colour–texture baseline will outperform at least one single-feature baseline on the locked synthetic test set.
- **H2:** Performance will degrade under at least some held-out appearance or imaging shifts compared with in-distribution evaluation.
- **H3:** An abstention mechanism will reduce error among retained predictions at the cost of lower prediction coverage.
- **H4:** Synthetic-only performance will not, by itself, establish real-world generalization.

These are hypotheses to test, not findings.

### 1.5 Contributions intended for evaluation

The intended contributions are:

1. A versioned, operationally bounded four-group appearance taxonomy for coconut external appearance.
2. A procedural synthetic-image generation and deterministic label-assignment protocol with traceable parameter provenance.
3. A leakage-resistant evaluation design using object-identity and parameter-combination grouping.
4. A comparative evaluation of colour, texture and combined-feature baselines, with optional compact visual learning only where justified.
5. An explicit UNKNOWN/abstention policy and condition-wise reporting of uncertainty and coverage.

These contributions remain proposed until supported by implementation and experimental evidence.

---

## 2. Related Work

### 2.1 Coconut perception under occlusion

Divyanth et al. (2022) studied coconut-cluster detection under occlusion using an attention-guided Faster R-CNN architecture. Their work distinguished non-occluded clusters from leaf-occluded clusters and used a field-acquired image dataset. The article reports a 900-image acquisition set expanded by augmentation and evaluates detection using mean average precision and weighted mean intersection over union. This work is directly relevant to coconut visual perception and demonstrates that occlusion is an important task condition. The present C01 scope differs in its prediction target: four operational groups of observable external appearance rather than object detection and occlusion-category recognition.

The comparison must be extended to additional coconut appearance, quality-assessment and agricultural visual-classification studies before a novelty statement is written. A single related paper is not a sufficient prior-art review.

### 2.2 Synthetic data and automatic ground truth

Procedural synthetic data can provide known scene parameters and geometric or rendering-derived annotations. However, automatically generated labels are valid only for the property actually encoded by the generator and label rules. They do not automatically represent real biological states or field distributions. Recent work on synthetic dataset generation for image-based 3D detection reviews automated generation pipelines and highlights the importance of scene generation and annotation consistency. For C01, the critical methodological issue is therefore not simply producing many images, but demonstrating that each class is defined independently of model predictions and that the generator does not create a trivial visual shortcut.

### 2.3 Research gap to be tested

The current discovery evidence identifies coconut-cluster detection under occlusion as close domain work, but does not yet establish whether four-group external-appearance classification under controlled visual variation has already been studied with equivalent class definitions, automatic synthetic ground truth, held-out object identities and explicit abstention. This is a search question, not a novelty claim. A complete search must include scholarly indexes, citation chaining, agricultural imaging literature, relevant datasets and patent claims.

---

## 3. Materials and Methods

### 3.1 Study design

A controlled computational experiment is proposed. The workflow consists of:

1. Freeze the operational definitions of G1–G4 and the UNKNOWN state.
2. Implement a parameterized coconut-like object and scene generator.
3. Generate images while recording all scene, material, camera and rendering parameters.
4. Assign labels using deterministic rules that depend only on approved generator parameters.
5. validate label-rule consistency and perform shortcut/leakage audits.
6. Split data by independent object identity and held-out parameter combinations.
7. Train and tune baselines using training and validation partitions only.
8. Evaluate once on a locked test partition.
9. Report condition-wise metrics, failures, uncertainty, abstention and computational resource use.
10. If a lawful real-image evaluation set becomes available, evaluate it separately without changing the synthetic test results or treating synthetic labels as real-world ground truth.

No human annotation, manual label correction, pseudo-labeling, clustering-derived ground truth or model prediction as ground truth is permitted.

### 3.2 Four-group taxonomy and deterministic label rules

**Status: BLOCKED — taxonomy not yet approved.**

Before implementation, the research owner must provide for each group:

- a unique class ID and operational name;
- an observable external-appearance definition;
- measurable generator parameters that instantiate the group;
- deterministic inclusion and exclusion rules;
- boundary cases and UNKNOWN conditions;
- evidence explaining why the four groups are useful for the stated task;
- confirmation that the groups do not imply maturity, quality, cultivar or harvest readiness.

The approved mapping will be recorded as a versioned configuration file. A label is generated by a deterministic function:

\[
y = f_{v}(\theta_{\mathrm{appearance}})
\]

where \(\theta_{\mathrm{appearance}}\) is the generator-controlled appearance parameter vector and \(f_v\) is the approved, versioned rule set. The label function must not read model outputs, learned embeddings, evaluation metrics or test-set statistics.

If a generated sample does not satisfy exactly one approved class rule, it must be marked UNKNOWN or rejected by a predeclared generator-validity rule. It must not be force-assigned to the nearest class.

### 3.3 Synthetic scene and image generation

The proposed generator will vary the following factors independently and in controlled combinations:

- **Object appearance:** base colour, spatial colour variation, surface texture, roughness and specular response, subject to the approved G1–G4 rules.
- **Illumination:** light direction, intensity, colour temperature, shadow direction and contrast.
- **Viewpoint:** azimuth, elevation, camera distance and camera orientation.
- **Image formation:** resolution, blur, sensor noise and compression settings.
- **Occlusion:** controlled leaf-like occluder geometry and visible fraction.
- **Background:** foliage-like geometry, sky, trunk and neutral backgrounds with controlled complexity.

The generator must record the random seed, object identity, geometry version, material parameters, camera intrinsics and extrinsics, renderer and software versions, configuration hash and output SHA-256. Parameter ranges are to be declared in a machine-readable configuration before generation. They are not supplied here because no approved range table or executed generator evidence has been retrieved.

The image-generation tool and version must be selected only after license, commercial-use, offline operation and hardware feasibility checks. A renderer's ability to generate an image does not establish that its material parameters are physically calibrated to real coconut surfaces.

### 3.4 Dataset partitions and leakage prevention

Random image-level splitting is prohibited where multiple views or augmentations originate from the same object or base scene. All derived images from one object identity and base scene must remain in one partition.

The split design will use:

- training: object identities and parameter combinations available for model fitting;
- validation: separate object identities for model selection and threshold calibration;
- locked test: unseen object identities and predeclared held-out parameter combinations.

A second stress-test partition should isolate specific shifts, such as unseen illumination combinations, viewpoint ranges, occlusion levels and backgrounds. The split manifest must be generated before model fitting, versioned and hashed. No test data may be used for hyperparameter selection, feature selection, threshold tuning or taxonomy changes.

### 3.5 Feature extraction and baseline models

The minimum baseline set is:

1. **Deterministic colour baseline:** predeclared RGB/HSV summaries and colour-distribution descriptors.
2. **Texture baseline:** predeclared grey-level co-occurrence matrix (GLCM) or equivalent texture descriptors with fixed extraction settings.
3. **Classical combined-feature model:** a support vector machine or random forest trained on the concatenated approved colour and texture descriptors.
4. **Optional compact visual model:** only if the baseline study and available compute justify it; model architecture, parameter count, input resolution and training configuration must be frozen and recorded before the locked test.

All preprocessing parameters must be learned from the training set only where applicable. Normalization, feature selection and class weighting must be fitted without test-set access. The use of a learned model is not mandatory if classical baselines adequately answer the research questions.

### 3.6 Abstention and uncertainty

The classifier should be allowed to return UNKNOWN when:

- the object is too small or blurred for the declared operating envelope;
- occlusion leaves insufficient visible evidence;
- the input falls outside validated parameter or feature ranges;
- class scores are insufficiently separated under a predeclared rule;
- required image-quality or calibration checks fail.

The abstention rule and thresholds must be selected using the validation partition only. The test report must include both selective performance and coverage. A high score after abstaining on difficult samples must not be reported without the associated coverage.

### 3.7 Metrics

The primary metrics are:

- macro-F1 across G1–G4;
- per-class precision, recall and F1;
- confusion matrix;
- balanced accuracy;
- calibration error or an explicitly justified calibration measure;
- prediction coverage and selective risk under abstention;
- condition-wise performance by illumination, viewpoint, blur, occlusion and background.

View consistency will be evaluated by rendering the same object identity across multiple views and measuring the proportion of view pairs receiving the same class prediction, with UNKNOWN handled separately. This metric must not replace class accuracy.

Confidence intervals should be computed over independent object identities or scenes rather than treating correlated images as independent samples. The statistical unit and resampling method must be declared before analysis.

### 3.8 Ablation and negative-control experiments

The planned ablations are:

- colour-only versus texture-only versus combined features;
- RGB versus HSV colour representation;
- with and without declared temporal or multi-view aggregation, if such input is included;
- controlled illumination shift;
- controlled viewpoint shift;
- increasing occlusion;
- increasing blur and image noise;
- abstention enabled versus disabled.

Negative controls must test for generator shortcuts. Examples include predicting from background-only crops, checking whether class labels correlate with unintended scene IDs or renderer settings, and testing whether object identity or file ordering leaks class information. If a negative control performs unexpectedly well, the generator or split design must be revised before the main result is accepted.

### 3.9 Reproducibility and provenance

For each dataset sample, record at minimum:

- sample ID and object/scene group ID;
- class ID or UNKNOWN;
- generator and configuration versions;
- random seed;
- appearance/material parameters;
- camera and rendering parameters;
- software and hardware versions;
- partition assignment;
- label-rule version;
- output file SHA-256.

The experiment record must include code revision, environment specification, command line, run date, random seeds, model configuration, checkpoint hash, logs and metric outputs. Repeated runs should quantify variability where stochastic training is used.

### 3.10 Rights, ethics and data governance

This draft proposes synthetic-first data generation. Any later real-image source must be reviewed per file for lawful access, provenance, commercial-use rights, AI-training rights, privacy and applicable terms. Public availability or a downloadable link is not equivalent to permission for every intended use. Each approved source file must be hashed and recorded with its licence and provenance.

No identifiable person is required for the target task. If people, private property or sensitive contextual information appear in real imagery, privacy and lawful-processing review is required before use.

### 3.11 Software and compute

The implementation is intended to be reproducible using free and open-source software in local/offline operation where feasible. Exact software versions, licences and hardware requirements remain to be recorded after implementation. No paid API, paid cloud GPU, paid service, Kaggle dependency or hosted compute is part of the proposed protocol.

### 3.12 Generative-AI disclosure

Generative AI may have assisted with drafting and organizing this manuscript. It has not been used as a source of experimental ground truth, and no AI-generated prediction is authorized to define a class label. The final author must verify the accuracy of all text, citations, methods, software statements and disclosures and revise this statement to match the actual tools and use before submission.

---

## 4. Results

**Status: NOT YET VERIFIED — no experiment results are available for this manuscript.**

This section is intentionally not populated with fabricated values. It must be completed only after the generator, dataset, baselines, training and locked evaluation have been executed and independently checked.

### 4.1 Dataset-generation audit

Report the number of valid and rejected samples by class, object identity, scene, parameter range and partition. Include class balance, generator failures, duplicate detection, file integrity and SHA-256 manifest verification.

**Required evidence:** [dataset manifest], [generator version/commit], [configuration hash], [validation report], [duplicate/leakage audit].

### 4.2 Primary classification results

| Model | Macro-F1 | Balanced accuracy | G1 F1 | G2 F1 | G3 F1 | G4 F1 | Calibration | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Colour baseline | NOT RUN | NOT RUN | — | — | — | — | — | — |
| Texture baseline | NOT RUN | NOT RUN | — | — | — | — | — | — |
| Combined classical model | NOT RUN | NOT RUN | — | — | — | — | — | — |
| Optional compact visual model | NOT RUN | NOT RUN | — | — | — | — | — | — |

### 4.3 Condition-wise robustness

| Condition | Evaluation strata | Required report | Status |
|---|---|---|---|
| Illumination | predeclared intensity/direction/colour strata | per-class metrics and confidence intervals | NOT RUN |
| Viewpoint | held-out azimuth/elevation/distance | per-class metrics and view consistency | NOT RUN |
| Occlusion | visible-fraction strata | per-class metrics and UNKNOWN coverage | NOT RUN |
| Blur/noise | predeclared severity levels | per-class metrics and failure examples | NOT RUN |
| Background | held-out scene/background groups | per-class metrics and shortcut audit | NOT RUN |

### 4.4 Ablations, negative controls and failure analysis

**Status: NOT RUN.** Report every planned ablation and negative control, including results that contradict the hypotheses. Include representative false predictions only when generated from the locked evaluation and with reproducible sample IDs.

### 4.5 Resource use

Report wall-clock time, peak RAM, peak GPU memory if used, CPU/GPU model, storage footprint, energy measurement method if available, and failed or interrupted runs. Do not extrapolate performance from unexecuted configurations.

---

## 5. Discussion

The discussion must be written after the results are available. It should address each research question and hypothesis without converting synthetic performance into claims about field performance.

The interpretation must distinguish:

1. **Generator validity:** whether the generator and deterministic rules faithfully instantiate the operational taxonomy.
2. **Synthetic benchmark performance:** whether models distinguish the generated classes under the tested conditions.
3. **Robustness within the declared synthetic envelope:** whether performance persists under held-out parameter combinations.
4. **Real-image transfer:** whether a separately rights-approved and independently referenced real-image evaluation supports any transfer claim.
5. **Operational usefulness:** whether the output is suitable for a downstream workflow, which requires separate human-factors and product-level validation.

A positive result on the synthetic benchmark would support only the first three claims to the extent actually tested. It would not establish biological maturity, internal quality, cultivar, harvest readiness, safe harvesting or commercial product performance.

### 5.1 Comparison with prior work

The completed discussion should compare the final task definition, class taxonomy, image acquisition, ground-truth source, model family, split strategy and metrics against the closest coconut perception studies. Divyanth et al. (2022) is a direct domain comparator for coconut cluster detection and occlusion classification, but not a direct performance baseline unless the datasets and task definitions can be made comparable without invalid assumptions.

### 5.2 Limitations

Expected limitations requiring explicit treatment include:

- synthetic-to-real appearance gap;
- uncertain physical calibration of procedural materials;
- incomplete representation of cultivar, age, weathering and field conditions;
- possible class ambiguity at group boundaries;
- limited evidence if the real-image evaluation set is unavailable;
- dependence of automatic labels on the correctness of the approved rule system;
- risk of generator shortcuts and leakage;
- resource limits affecting model scale and number of repeated runs.

### 5.3 Threats to validity

- **Construct validity:** do G1–G4 measure the intended observable appearance construct?
- **Internal validity:** do generator parameters, labels and split procedures introduce shortcuts or leakage?
- **External validity:** do the synthetic scenes represent the intended field operating envelope?
- **Conclusion validity:** are sample units independent and are uncertainty intervals appropriate?
- **Reproducibility:** can another researcher regenerate the same samples and reproduce the reported metrics?

---

## 6. Conclusions

This manuscript defines a synthetic-first and deterministic-ground-truth protocol for a bounded coconut external-appearance classification task. Its central requirement is an approved operational definition of four appearance groups, separated from biological and harvesting claims. The proposed evaluation combines interpretable colour and texture baselines, grouped data splits, controlled visual shifts, leakage checks and explicit abstention. At present, the work is a research design and manuscript draft; no empirical results, novelty clearance, real-world generalization or product validation are claimed. The next scientifically necessary step is to freeze the four-group taxonomy and implement an auditable generator before creating a dataset or training any classifier.

---

## Data and Code Availability

**Current status:** No verified C01 dataset, trained model, complete generator or reproducibility package is attached to this draft. Availability statements must be updated only after artifacts exist, are checked and have a lawful release licence.

## Funding

No funding statement has been verified. The author must declare all actual financial and in-kind support, or state that no external funding was received if accurate.

## Conflicts of Interest

To be completed and confirmed by the author before submission.

## Author Contributions

To be completed by the human author(s) using the target journal's required taxonomy. Do not assign contributions to an individual without confirmation.

## Acknowledgements

To be completed if applicable. Do not include unverified institutional or personal endorsements.

## References

1. Divyanth, L. G.; Soni, P.; Pareek, C. M.; Machavaram, R.; Nadimi, M.; Paliwal, J. Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting. *Foods* **2022**, *11*(23), 3903. https://doi.org/10.3390/foods11233903. Open-access article; licence stated by publisher as CC BY 4.0.  
2. Schulz, P.; Hempel, T.; Jung, M.; et al. Automating synthetic dataset generation for image-based 3D detection: a literature review. *Artificial Intelligence Review* (2025; volume 59, article 8, 2026). https://doi.org/10.1007/s10462-025-11431-3. Bibliographic details and exact author list to be verified against the publisher record before submission.

**Reference-screening note:** This is not a complete reference list. All citations must be checked against publisher records and the full texts. Add relevant primary research on coconut external appearance, fruit grading, colour/texture invariance, synthetic agricultural imagery, uncertainty calibration and domain generalization after systematic screening. Do not cite search snippets as substitutes for reading the source.

---

## Pre-submission completion gate

| Gate | Required evidence | Current status |
|---|---|---|
| Canonical topic alignment | C01 registry title, scope and boundary | PASS — aligned to registry |
| Four-group taxonomy | Approved class names, measurable definitions and deterministic rules | BLOCKED |
| Systematic related-work search | Search strings, databases, dates, inclusion/exclusion, screened full texts | NOT YET VERIFIED |
| Novelty assessment | Claim-level closest-prior-art and patent-family comparison | HOLD |
| Generator | Versioned code, configuration, deterministic rerun | NOT YET VERIFIED |
| Automatic GT | Rule audit, ambiguity handling, leakage/shortcut tests | NOT YET VERIFIED |
| Dataset | Manifest, grouped splits, rights/provenance, SHA-256 | NOT YET VERIFIED |
| Baselines | Reproducible code and frozen configurations | NOT YET VERIFIED |
| Training | Run logs, seeds, checkpoints and hashes | NOT YET VERIFIED |
| Testing | Locked test, metrics, confidence intervals, ablations, negative controls | NOT YET VERIFIED |
| Real-image transfer | Per-file rights approval and independent reference data | NOT YET VERIFIED |
| Journal suitability | Current quartile/category, scope, licence and zero mandatory fees | NOT YET VERIFIED |
| Author declarations | Authorship, funding, conflicts, AI disclosure | NOT YET VERIFIED |

**Release rule:** This file may be described as a full-paper working draft. It must not be described as a completed empirical paper or submission-ready manuscript until every applicable gate above has evidence and all placeholders are resolved.
