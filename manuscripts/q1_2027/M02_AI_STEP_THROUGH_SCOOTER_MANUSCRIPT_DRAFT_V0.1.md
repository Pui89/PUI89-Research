# Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults

**Topic:** M02  |  **Product:** AI Step-Through Scooter  
**Document status:** MANUSCRIPT DRAFT v0.1 — research design drafted; experiments, novelty clearance and submission readiness not established.  
**Portfolio:** PUI89 six-product / twelve-topic research programme.  
**Evidence date:** 22 December 2026.

> **Submission integrity notice.** This manuscript is a structured research draft, not a completed empirical paper. No results are fabricated. The Results section is intentionally a locked placeholder until the protocol is executed and raw outputs are independently checked. Synthetic results, if later produced, must be labelled synthetic and cannot support physical-product claims.

## Abstract

**Background:** Two-wheel stability depends on speed, steering, lean, tire-road interaction, road disturbance and rider/vehicle dynamics. IMU or wheel-speed faults can mimic or conceal incipient instability, so a raw anomaly score is not sufficient for a safety-relevant interpretation.

**Objective:** Can physics-guided residuals detect incipient instability and distinguish road disturbances from sensor faults within a declared two-wheel dynamics envelope?

**Methods:** We specify a synthetic-first, zero-cost experimental design using deterministic scene or system generation, automatic ground truth, grouped train/validation/test splits, conventional baselines, controlled ablations, uncertainty evaluation and explicit abstention. Human annotation, manual correction and pseudo-labels are prohibited.

**Expected contribution:** The contribution to test is a constrained physics-guided anomaly and sensor-fault separation protocol for two-wheel dynamics, with strict simulation/physical evidence separation. Roll-angle estimation and motorcycle sensor fault detection are established prior work.

**Results:** Not yet available. No experiment, model training, benchmark or physical validation is claimed in this draft.

**Conclusion:** The proposed protocol is designed to test the stated hypotheses reproducibly. Conclusions about performance, generalization, safety or practical utility must await executed experiments and independent validation.

**Keywords:** M02; AI Step-Through Scooter; synthetic data; automatic ground truth; uncertainty estimation; robustness; reproducibility; abstention.

## 1. Introduction

Two-wheel stability depends on speed, steering, lean, tire-road interaction, road disturbance and rider/vehicle dynamics. IMU or wheel-speed faults can mimic or conceal incipient instability, so a raw anomaly score is not sufficient for a safety-relevant interpretation.

The scientific question is not whether an AI model can fit a synthetic label generator. It is whether a carefully defined method can remain reliable under controlled changes that matter to the target system, expose when its evidence is inadequate, and generalize beyond the exact scenarios used to construct the training data. The study therefore separates (i) operational labels, (ii) independent evaluation references, and (iii) model predictions. These are different objects and must not be conflated.

The work is framed as a research study associated with AI Step-Through Scooter; it does not imply that a physical PUI89 product or prototype exists. The intended contribution is deliberately narrower than a product-safety claim. The operating domain, sensor assumptions, coordinate frames, units and failure conditions must be declared before any experiment.

### 1.1 Research question and hypotheses

**RQ.** Can physics-guided residuals detect incipient instability and distinguish road disturbances from sensor faults within a declared two-wheel dynamics envelope?

**H1.** combining dynamics residuals with sensor-consistency checks will improve fault attribution over single-channel IMU thresholds.

**H2.** an explicit OOD/UNKNOWN state will reduce confident instability classifications outside the modeled operating envelope.

The primary outcome, analysis unit and split unit will be frozen before test-set access. If the hypotheses cannot be tested with available independent references, the relevant claim will be marked not estimable rather than approximated with model-generated labels.

### 1.2 Scope and exclusions

The contribution to test is a constrained physics-guided anomaly and sensor-fault separation protocol for two-wheel dynamics, with strict simulation/physical evidence separation. Roll-angle estimation and motorcycle sensor fault detection are established prior work.

The following boundary is mandatory: No autonomous actuation, riding safety certification or claim outside the declared simulation envelope is permitted.

## 2. Related work and research gap

The literature review must be completed as a reproducible, topic-specific search rather than a narrative assembled from search snippets. The initial literature anchors below identify adjacent work; they do not establish novelty clearance or constitute a systematic review.

[Motorcycle instrument-fault detection using NARX](https://doi.org/10.1016/j.measurement.2017.12.026); [Fault detection in two-wheel roll-angle estimation](https://www.mobility-compass.eu/?detail-publ=https%3A%2F%2Fwww.mobility-compass.eu%2Fwork%2Fftunivbergamo_oai_aisberg.unibg.it_1044628620&person=https%3A%2F%2Fwww.mobility-compass.eu%2Fperson%2F0000-0001-6889-6219&view=detail); [Roll-angle estimation for a two-wheeled vehicle](https://www.mdpi.com/1424-8220/22/22/8991).

### 2.1 Reproducible search protocol

Search Scopus, Web of Science Core Collection, IEEE Xplore, ACM Digital Library, ScienceDirect, SpringerLink, PubMed where relevant, Crossref and Google Scholar for discovery. Record the exact query, database, date, filters, result count, screening decisions and DOI/URL. Search patents separately using Google Patents and relevant patent databases. Search terms must combine the task, modality, physical context, ground-truth method, uncertainty/fault handling and evaluation method.

For every closest-work candidate, extract: task definition; target population/operating domain; sensors; data origin and rights; label provenance; model/method; uncertainty treatment; split design; baselines; metrics; physical validation; limitations; and the exact claim overlap. Do not claim “first”, “novel” or “unprecedented” until the claim-to-source matrix has been reviewed. The current novelty gate for this topic is **HOLD / NOT CLEARED**.

### 2.2 Proposed gap statement

The candidate gap is the lack of an evaluation package that simultaneously tests physics-guided instability detection that separates road disturbance from sensor faults under a declared two-wheel dynamics envelope while preserving independent ground-truth provenance and a strict boundary between simulation and physical evidence. This is a hypothesis about the literature, not a verified finding.

## 3. Materials and methods

### 3.1 Study design

A controlled synthetic-first study will be conducted. The generator will expose all causal state variables required for deterministic labeling and will produce sensor-like observations through declared forward models. Every generated sample will carry a unique scenario ID, episode/object ID, generator version, parameter vector, random seed, timestamp, coordinate frame, units and split assignment. No external dataset will be admitted until exact asset-level commercial AI-training rights, provenance, privacy, source authority and PUI89 technology-origin/control checks pass.

**Topic-specific synthetic design.** Simulate a declared two-wheel vehicle/rider model across speed, curvature, lean, friction, road disturbance and payload ranges. Inject IMU bias/drift/dropout, wheel-speed faults, timestamp errors and calibration shifts. Keep the operating envelope explicit.

### 3.2 Automatic ground truth and provenance

**Permitted automatic GT.** Use simulator vehicle/rider state, wheel/contact state, steering inputs, physical parameters and deterministic instability/fault rules. Physical references require independent calibrated telemetry. No rider-risk or safety guarantee is inferred from simulation.

The implementation must prohibit human annotation, expert-created labels, manual label correction, hand-drawn boxes/masks, clustering-derived labels, self-training labels, pseudo-labels and AI predictions treated as truth. The five permitted provenance classes are: (1) direct sensor measurement; (2) calibrated geometry; (3) deterministic versioned rules; (4) physics/simulator state; and (5) traceable metadata. A label record must include sample ID, target/value, method type, source asset or simulator reference, units, calibration state, time synchronization, formula/rule version, uncertainty, unknown reason and software version.

Operational labels and evaluation references must be stored separately. Where the operational label and evaluation reference originate from the same measurement or formula, independence is not established. Without an independent reference, report only repeatability or internal consistency—not accuracy, physical validity or safety.

### 3.3 Data partitioning and leakage prevention

The split unit will be the complete independent road-profile, vehicle configuration and complete ride simulation episode; adjacent frames, windows, augmentations or repeated measurements from the same episode must never be distributed across training and test. Train/validation/test manifests will be frozen and SHA-256 hashed. Feature normalization, vocabularies and thresholds will be learned or selected using training/validation data only. The final test set will remain sealed until the method and primary metrics are frozen.

### 3.4 Methods and baselines

Compare kinematic/dynamic residual thresholds, state-estimator innovations and classical anomaly classifiers. Separate road disturbance, sensor fault, instability and UNKNOWN states. No autonomous actuation is included.

Baselines will be implemented with identical splits and input availability. Hyperparameter selection will use training/validation only. Model versions, exact source commits, dependency licenses, origin/control review, random seeds and compute conditions will be recorded. No model will be admitted solely because its weights or source code are publicly accessible.

### 3.5 Metrics and primary outcomes

Instability event F1, warning lead time, false alarms, state-estimation error, fault-attribution accuracy, calibration, OOD detection and UNKNOWN coverage.

All metrics will include denominators and confidence intervals. Accuracy alone is insufficient. Report class balance, coverage, UNKNOWN rate, calibration, failure cases and condition-specific performance. Do not report metric-depth error unless the reference is metric and independently calibrated.

### 3.6 Ablation and robustness plan

Physics residual on/off; IMU vs IMU+wheel speed; fault severity; speed/curvature/friction shifts; temporal context; OOD/abstention on/off.

Counterfactual conditions will be specified before test evaluation. Perturbations must be physically or operationally interpretable; arbitrary noise sweeps alone are not evidence of realistic robustness. Include negative and mixed-cause cases, not only clean nominal samples.

### 3.7 Statistical analysis

Split by full simulation episode and parameter set. Use episode-clustered bootstrap; report results per speed, curvature, friction and injected fault family.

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

This manuscript defines a falsifiable, reproducible research design for **M02**. Its scientific value depends on completing claim-level novelty screening, executing the locked protocol, reporting actual results and obtaining independent review. At present, the correct status is **MANUSCRIPT DRAFT / METHOD SPECIFIED / EXPERIMENTS NOT YET RUN / NOVELTY NOT CLEARED**.

## References

[Motorcycle instrument-fault detection using NARX](https://doi.org/10.1016/j.measurement.2017.12.026); [Fault detection in two-wheel roll-angle estimation](https://www.mobility-compass.eu/?detail-publ=https%3A%2F%2Fwww.mobility-compass.eu%2Fwork%2Fftunivbergamo_oai_aisberg.unibg.it_1044628620&person=https%3A%2F%2Fwww.mobility-compass.eu%2Fperson%2F0000-0001-6889-6219&view=detail); [Roll-angle estimation for a two-wheeled vehicle](https://www.mdpi.com/1424-8220/22/22/8991).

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
