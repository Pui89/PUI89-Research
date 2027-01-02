# Automatic Coconut Appearance-Group Classification under Visual Variations

**Topic:** C01  |  **Product:** Coconut Harvest AI  
**Document status:** MANUSCRIPT DRAFT v0.1 — research design drafted; experiments, novelty clearance and submission readiness not established.  
**Portfolio:** PUI89 six-product / twelve-topic research programme.  
**Evidence date:** 22 December 2026.

> **Submission integrity notice.** This manuscript is a structured research draft, not a completed empirical paper. No results are fabricated. The Results section is intentionally a locked placeholder until the protocol is executed and raw outputs are independently checked. Synthetic results, if later produced, must be labelled synthetic and cannot support physical-product claims.

## Abstract

**Background:** A coconut's observable exterior changes with illumination, viewpoint, shadow, specular response, occlusion and surface texture. A classifier can therefore confuse acquisition conditions with appearance groups. The study is restricted to four operational external-appearance groups; these groups are not biological maturity or harvest-readiness labels.

**Objective:** Can deterministic appearance descriptors and compact classifiers distinguish four generator-defined external-appearance groups under controlled visual variation while detecting ambiguous or unobservable cases?

**Methods:** We specify a synthetic-first, zero-cost experimental design using deterministic scene or system generation, automatic ground truth, grouped train/validation/test splits, conventional baselines, controlled ablations, uncertainty evaluation and explicit abstention. Human annotation, manual correction and pseudo-labels are prohibited.

**Expected contribution:** The potentially testable contribution is a leakage-resistant, counterfactual benchmark for four operational appearance groups with group-held-out visual conditions, calibrated uncertainty and explicit UNKNOWN handling. This is not yet a novelty claim; fruit grading and coconut-cluster perception are established adjacent areas.

**Results:** Not yet available. No experiment, model training, benchmark or physical validation is claimed in this draft.

**Conclusion:** The proposed protocol is designed to test the stated hypotheses reproducibly. Conclusions about performance, generalization, safety or practical utility must await executed experiments and independent validation.

**Keywords:** C01; Coconut Harvest AI; synthetic data; automatic ground truth; uncertainty estimation; robustness; reproducibility; abstention.

## 1. Introduction

A coconut's observable exterior changes with illumination, viewpoint, shadow, specular response, occlusion and surface texture. A classifier can therefore confuse acquisition conditions with appearance groups. The study is restricted to four operational external-appearance groups; these groups are not biological maturity or harvest-readiness labels.

The scientific question is not whether an AI model can fit a synthetic label generator. It is whether a carefully defined method can remain reliable under controlled changes that matter to the target system, expose when its evidence is inadequate, and generalize beyond the exact scenarios used to construct the training data. The study therefore separates (i) operational labels, (ii) independent evaluation references, and (iii) model predictions. These are different objects and must not be conflated.

The work is framed as a research study associated with Coconut Harvest AI; it does not imply that a physical PUI89 product or prototype exists. The intended contribution is deliberately narrower than a product-safety claim. The operating domain, sensor assumptions, coordinate frames, units and failure conditions must be declared before any experiment.

### 1.1 Research question and hypotheses

**RQ.** Can deterministic appearance descriptors and compact classifiers distinguish four generator-defined external-appearance groups under controlled visual variation while detecting ambiguous or unobservable cases?

**H1.** combining colour and texture descriptors will improve macro-F1 over colour-only rules under held-out lighting and viewpoint conditions.

**H2.** an explicit abstention rule will reduce high-confidence errors on ambiguous and out-of-distribution samples at the cost of lower coverage.

The primary outcome, analysis unit and split unit will be frozen before test-set access. If the hypotheses cannot be tested with available independent references, the relevant claim will be marked not estimable rather than approximated with model-generated labels.

### 1.2 Scope and exclusions

The potentially testable contribution is a leakage-resistant, counterfactual benchmark for four operational appearance groups with group-held-out visual conditions, calibrated uncertainty and explicit UNKNOWN handling. This is not yet a novelty claim; fruit grading and coconut-cluster perception are established adjacent areas.

The following boundary is mandatory: The target is external appearance only; biological maturity, internal quality, cultivar, harvest readiness and harvesting safety are outside scope.

## 2. Related work and research gap

The literature review must be completed as a reproducible, topic-specific search rather than a narrative assembled from search snippets. The initial literature anchors below identify adjacent work; they do not establish novelty clearance or constitute a systematic review.

[Coconut cluster detection under occlusion (adjacent task, not the same label target)](https://www.mdpi.com/2304-8158/11/23/3903); [Postharvest fruit grading technologies review (broad adjacent literature)](https://www.mdpi.com/2304-8158/15/18/3308).

### 2.1 Reproducible search protocol

Search Scopus, Web of Science Core Collection, IEEE Xplore, ACM Digital Library, ScienceDirect, SpringerLink, PubMed where relevant, Crossref and Google Scholar for discovery. Record the exact query, database, date, filters, result count, screening decisions and DOI/URL. Search patents separately using Google Patents and relevant patent databases. Search terms must combine the task, modality, physical context, ground-truth method, uncertainty/fault handling and evaluation method.

For every closest-work candidate, extract: task definition; target population/operating domain; sensors; data origin and rights; label provenance; model/method; uncertainty treatment; split design; baselines; metrics; physical validation; limitations; and the exact claim overlap. Do not claim “first”, “novel” or “unprecedented” until the claim-to-source matrix has been reviewed. The current novelty gate for this topic is **HOLD / NOT CLEARED**.

### 2.2 Proposed gap statement

The candidate gap is the lack of an evaluation package that simultaneously tests appearance-group discrimination under counterfactual visual shifts, group-held-out generalization and explicit ambiguity abstention while preserving independent ground-truth provenance and a strict boundary between simulation and physical evidence. This is a hypothesis about the literature, not a verified finding.

## 3. Materials and methods

### 3.1 Study design

A controlled synthetic-first study will be conducted. The generator will expose all causal state variables required for deterministic labeling and will produce sensor-like observations through declared forward models. Every generated sample will carry a unique scenario ID, episode/object ID, generator version, parameter vector, random seed, timestamp, coordinate frame, units and split assignment. No external dataset will be admitted until exact asset-level commercial AI-training rights, provenance, privacy, source authority and PUI89 technology-origin/control checks pass.

**Topic-specific synthetic design.** Procedurally render coconut-like surfaces with known material/appearance parameters; vary colour, texture, illumination spectrum/intensity, shadow, specular response, viewpoint, distance, blur, occlusion and background. Each scene/object identity receives a group ID so all variants remain in one split.

### 3.2 Automatic ground truth and provenance

**Permitted automatic GT.** Map generator material parameters to the four operational groups using a versioned deterministic rule table. Store raw parameters and rule version. Do not infer biological maturity, internal quality, cultivar or harvest readiness. Calibrated colour targets are reserved for separate physical checks, not used as a substitute for the synthetic labels.

The implementation must prohibit human annotation, expert-created labels, manual label correction, hand-drawn boxes/masks, clustering-derived labels, self-training labels, pseudo-labels and AI predictions treated as truth. The five permitted provenance classes are: (1) direct sensor measurement; (2) calibrated geometry; (3) deterministic versioned rules; (4) physics/simulator state; and (5) traceable metadata. A label record must include sample ID, target/value, method type, source asset or simulator reference, units, calibration state, time synchronization, formula/rule version, uncertainty, unknown reason and software version.

Operational labels and evaluation references must be stored separately. Where the operational label and evaluation reference originate from the same measurement or formula, independence is not established. Without an independent reference, report only repeatability or internal consistency—not accuracy, physical validity or safety.

### 3.3 Data partitioning and leakage prevention

The split unit will be the complete independent object identity and scene; adjacent frames, windows, augmentations or repeated measurements from the same episode must never be distributed across training and test. Train/validation/test manifests will be frozen and SHA-256 hashed. Feature normalization, vocabularies and thresholds will be learned or selected using training/validation data only. The final test set will remain sealed until the method and primary metrics are frozen.

### 3.4 Methods and baselines

Compare deterministic RGB/HSV thresholds, colour histograms, GLCM texture descriptors with SVM/Random Forest, and a compact eligible visual baseline only after model provenance/licence review. Calibrate probabilities on validation groups; abstain when image quality, class margin or distribution-distance criteria fail.

Baselines will be implemented with identical splits and input availability. Hyperparameter selection will use training/validation only. Model versions, exact source commits, dependency licenses, origin/control review, random seeds and compute conditions will be recorded. No model will be admitted solely because its weights or source code are publicly accessible.

### 3.5 Metrics and primary outcomes

Primary: macro-F1 and balanced accuracy on held-out object identities and condition combinations. Secondary: per-group precision/recall, confusion matrix, calibration error/Brier score, view-to-view prediction consistency, abstention coverage-risk curve and inference latency.

All metrics will include denominators and confidence intervals. Accuracy alone is insufficient. Report class balance, coverage, UNKNOWN rate, calibration, failure cases and condition-specific performance. Do not report metric-depth error unless the reference is metric and independently calibrated.

### 3.6 Ablation and robustness plan

Colour-only vs texture-only vs combined; RGB vs HSV; single view vs multi-view aggregation; lighting shift; occlusion/blur; calibration and abstention on/off.

Counterfactual conditions will be specified before test evaluation. Perturbations must be physically or operationally interpretable; arbitrary noise sweeps alone are not evidence of realistic robustness. Include negative and mixed-cause cases, not only clean nominal samples.

### 3.7 Statistical analysis

Pre-register macro-F1 as primary. Use paired bootstrap confidence intervals clustered by object identity and scene seed; compare paired predictions using an appropriate paired test. Correct secondary comparisons for multiplicity. Determine sample size by simulation-based precision/power before the sealed test is opened.

The analysis plan will additionally document missing-data handling, exclusion criteria, multiplicity correction, effect sizes, confidence intervals and all protocol deviations. The independent unit is the scenario/episode/object group, not an individual frame or overlapping time window. Sample-size targets will be justified by a simulation-based precision or power analysis before opening the test set.

### 3.8 Reproducibility and resource constraints

The pipeline must run locally on zero-cost, non-China-origin/control permitted resources. No paid API, paid cloud/GPU, subscription, purchase or Kaggle dependency is allowed. No GitHub Actions may be invoked without explicit authorization. Preserve source code, environment, dependency lock, generator configuration, seeds, split manifests, hashes, raw outputs, logs, model/checkpoint hashes, metrics and failure reports. If compute is insufficient, report the limitation; do not substitute unverified model-card metrics.

## 4. Results

**NOT YET RUN — no empirical results are available for this manuscript.**

The following tables are reserved and must be populated only from actual executed outputs:

| Analysis | Required output | Status |
|---|---|---|
| Dataset/generator audit | sample counts, group counts, class balance, split hashes, integrity checks | NOT YET RUN |
| Primary baseline comparison | predeclared primary metric with grouped confidence interval | NOT YET RUN |
| Ablations | component-wise effects under identical splits | NOT YET RUN |
| Robustness | condition-stratified performance and degradation curves | NOT YET RUN |
| Calibration/abstention | reliability, coverage-risk, UNKNOWN reasons | NOT YET RUN |
| Efficiency | actual CPU/GPU, RAM, latency, throughput, energy if measurable | NOT YET RUN |
| Independent validation | independent reference source and agreement/error analysis | NOT YET RUN |

No numerical result, performance improvement, statistical significance or successful validation is asserted. Synthetic proxy metrics from other PUI89 workstreams must not be copied into this paper unless the exact task, data, code, split and run artifacts are independently shown to match this protocol.

## 5. Discussion

The study is designed to test whether the proposed method improves on transparent baselines under controlled shifts and whether uncertainty/abstention prevents unsupported outputs. The central interpretation will depend on the pattern of results, not only on the primary average metric. If a model performs well on in-distribution synthetic samples but fails under held-out geometry, environmental conditions or sensor faults, the correct conclusion is limited generalization rather than success.

A positive synthetic result would establish only that the implementation behaves as measured within the declared generator and parameter envelope. It would not establish performance on real images, real sensor streams, hardware, users or products. A physical claim requires independent measured references and a controlled test setup. Where independent ground truth is unavailable, report repeatability/consistency and explicitly state that accuracy is not estimable.

The contribution must also be compared against the closest prior work. If the literature/patent review shows that the proposed distinction is not material, the topic must be narrowed, redesigned or rejected rather than defended by relabeling existing methods. Negative findings, high UNKNOWN rates and failure cases are publishable scientific information when rigorously measured.

## 6. Limitations

At this draft stage, the literature search is incomplete, no rights-cleared real dataset is admitted, no complete topic-specific training or evaluation run is evidenced, and no independent physical validation has been performed. Synthetic generators can encode simplifying assumptions, omit real-world phenomena and create shortcut correlations. Deterministic labels can also make a task artificially easy if the input features reveal the generator rule directly. These risks require feature-dependency audits, ablations, counterfactual tests and independent reference measurements.

The work does not establish product readiness, safety certification, regulatory compliance, customer validation, manufacturability or commercial performance. It must not be represented as a completed Q1 study until all evidence gates are satisfied.

## 7. Ethics, privacy, rights and data availability

No human subjects or personal data are required for the proposed synthetic experiments. If future physical data collection involves people, homes, riders or bystanders, an appropriate privacy, consent and ethics review is required before collection. The no-human-annotation rule remains in force even where human participation is otherwise ethically approved.

Every external media asset, dataset, model and software dependency must pass exact-source commercial-use/AI-training rights, provenance, privacy, redistribution and license review. Media may originate worldwide if lawful and rights-cleared. Non-media technology resources must satisfy PUI89's non-China-origin/control restriction. Unknown rights mean HOLD. Synthetic data and code produced for this study will be accompanied by generator version, seed, schema, hash manifest and a documented license decision before release.

## 8. Conclusion

This manuscript defines a falsifiable, reproducible research design for **C01**. Its scientific value depends on completing claim-level novelty screening, executing the locked protocol, reporting actual results and obtaining independent review. At present, the correct status is **MANUSCRIPT DRAFT / METHOD SPECIFIED / EXPERIMENTS NOT YET RUN / NOVELTY NOT CLEARED**.

## References

[Coconut cluster detection under occlusion (adjacent task, not the same label target)](https://www.mdpi.com/2304-8158/11/23/3903); [Postharvest fruit grading technologies review (broad adjacent literature)](https://www.mdpi.com/2304-8158/15/18/3308).

The references above are initial adjacent-work anchors only. Complete a systematic database search, verify full bibliographic metadata and DOI resolution, inspect the closest papers and patents, and build a claim-to-source matrix before submission. Do not cite search snippets as substitutes for full-paper review.

## Author checklist before submission

- [ ] Canonical title, product and scope checked against registry v1.2.
- [ ] Reproducible literature search and claim-level novelty review completed.
- [ ] All references verified from full text and DOI metadata.
- [ ] Hypotheses, primary metric and sample-size rationale preregistered.
- [ ] Rights/provenance/privacy/origin review completed for every asset and dependency.
- [ ] Generator, automatic-GT rules and independent references implemented and audited.
- [ ] Leakage-resistant splits frozen and hashed.
- [ ] Baselines, ablations, robustness, calibration and failure analysis executed.
- [ ] Results independently reproduced and reviewed.
- [ ] Journal scope, current quartile/category and all author charges verified; zero-cost publication route confirmed.
- [ ] Corresponding-author, affiliation, funding, conflict-of-interest and ethics statements verified; no affiliation or funding invented.
- [ ] All claims linked to raw evidence and all limitations retained.
