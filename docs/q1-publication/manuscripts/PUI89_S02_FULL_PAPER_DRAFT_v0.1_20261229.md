# S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies

**Product:** PUI89 Sentinel  
**Manuscript status:** LONG-FORM WORKING DRAFT v0.1 — NOT SUBMISSION READY  
**Evidence status:** Research design only. Dataset generation, model implementation/training, experiments, numerical results, physical validation and novelty clearance are not claimed.  
**Canonical authority:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Protocol authority:** `docs/q1-publication/PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md`  
**Version:** 29 December 2026

> **Research-integrity statement.** This is a protocol-led manuscript draft, not an empirical paper. No results, sample counts, performance values, statistical significance, validated operating limits or physical capability are invented. Sections requiring execution evidence are explicitly marked pending. Do not submit until the evidence and author/journal gates are closed.

## Title

**Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies: A Synthetic-First, Deterministic-Ground-Truth Evaluation Framework**

## Abstract

Vibration magnitude alone cannot identify its cause: rough terrain, gait transitions, impacts and component faults may produce overlapping signals. This study tests whether a physics-referenced residual and synchronized context improve source attribution while retaining an UNKNOWN outcome when causes are not identifiable. This paper defines a reproducible synthetic-first study around the following question: Can synchronized robot dynamics distinguish external terrain excitation from robot/system anomalies under changing terrain and injected faults? The protocol specifies a mathematical and sensor forward model, deterministic simulator-derived ground truth, prespecified classical baselines, group-disjoint evaluation, negative controls, out-of-distribution tests, uncertainty calibration and an explicit UNKNOWN/abstention state. It prohibits human annotation, manual label correction, pseudo-labels and model predictions as ground truth. The primary comparison is paired against the strongest fair prespecified baseline on a sealed test partition. The present manuscript reports the study design only: implementation, dataset, training, testing and physical validation remain unverified. The intended contribution is therefore a falsifiable evaluation framework; any methodological novelty claim remains subject to a claim-level prior-art review.

**Keywords:** S02; PUI89 Sentinel; synthetic data; deterministic ground truth; sensor fusion; uncertainty estimation; reproducibility; fault awareness; abstention

## 1. Introduction

### 1.1 Motivation and problem context

Vibration magnitude alone cannot identify its cause: rough terrain, gait transitions, impacts and component faults may produce overlapping signals. This study tests whether a physics-referenced residual and synchronized context improve source attribution while retaining an UNKNOWN outcome when causes are not identifiable. The central methodological concern is to define what can be inferred from available observations, what remains unobservable, and how uncertainty changes under operating-condition shifts. A system that always emits a confident class or point estimate can conceal missing evidence and systematic sensor failure. Accordingly, this study treats an explicit UNKNOWN state, coverage reporting and failure analysis as part of the task definition rather than as optional deployment features.

### 1.2 Research question and scope

Can synchronized robot dynamics distinguish external terrain excitation from robot/system anomalies under changing terrain and injected faults?

The study is limited to the canonical scope registered for S02. It does not extend to downstream claims such as product certification, real-world safety, physical capability or legal compliance. Synthetic labels describe the simulator and its declared assumptions; they are not measurements of a physical product. Scope changes require formal approval and synchronized registry updates.

### 1.3 Hypotheses and estimand

- **H0:** Physics-referenced features do not improve event-level source attribution over signal-statistics/frequency-domain and physics-residual baselines.
- **H1:** They improve event-level source attribution at a predeclared UNKNOWN coverage on held-out terrain, gait and fault groups.

**Primary endpoint:** Event-level source-attribution macro-F1 at the frozen UNKNOWN-coverage target. Event recall at a fixed false-alarm rate, detection delay and calibration are secondary outcomes. This protocol does not study recovery-state estimation.

The primary estimand is the paired difference between the proposed method and the strongest prespecified fair baseline on a sealed, group-disjoint test set. Practical significance thresholds, allowable error bounds and sample-size rationale are unresolved and must be justified and frozen before test generation or unsealing. Exploratory endpoints will be labelled as such and will not replace the primary endpoint.

## 2. Related-work position and novelty boundary

The relevant literature must be reviewed across the task definition, sensing modality, mathematical formulation, uncertainty treatment, evaluation protocol and deployment assumptions. A broad similarity in application area is not sufficient to establish either novelty or equivalence. The final review must identify the closest peer-reviewed methods and patents, compare their claims element by element, and distinguish a new application of known components from a methodological contribution. Search strategy, databases, exact queries, date ranges, inclusion/exclusion criteria and full-text appraisal records are required for a systematic review.

**Current novelty status: NOT CLEARED.** Novelty is unverified. Distinguish the proposed terrain-vs-robot source-attribution task from generic vibration classification, condition monitoring and residual-based fault detection. No claim of first, state-of-the-art or superiority is made in this draft. For S02, novelty clearance is a gate, not an assumed outcome.

## 3. Mathematical formulation

A declared robot model follows M(q)q̈+C(q,q̇)q̇+g(q)=τ+J(q)^T F_contact+τ_fault. Residual r_t=y_t−h(x̂_t) is computed from a state estimate and aligned sensor observations. Simulator terrain excitation, contact force and injected fault states define synthetic reference labels. The residual itself is not ground truth.

The implementation must publish a parameter register containing symbol, definition, unit, coordinate frame, allowable range, source and uncertainty. Every value must be tagged as analytically fixed, literature-derived, manufacturer-specified, measured or assumed. Identifiability and boundary conditions must be discussed. A parameter selected for simulation convenience must never be described as a measured product specification.

## 4. Sensor forward model and observation integrity

The causal chain is: simulated physical state → sensor-specific transfer/response → sampling and timestamping → quantisation/noise → calibration error and fault processes → model input. The forward model must declare per-channel units, reference frame, sample rate, timestamp convention, response function, quantisation, noise distribution, bias, drift, latency, clipping, saturation, dropout and calibration. Sensor channels must be synchronized or their asynchrony explicitly represented. The dataset must preserve source time and arrival time separately where applicable.

Synthetic sensor values are generated from declared physical state and sensor models. They must not silently expose target labels or latent simulator variables to the prediction pipeline. Sensor-fault metadata is available to the ground-truth/evaluation pipeline but excluded from model input unless the task explicitly defines it as an observable health channel.

## 5. Synthetic data generation and automatic ground truth

Generate terrain profiles, robot configurations, gait/controller conditions and controlled fault injections. Simulate synchronized inertial, joint and optional contact channels with explicit coordinate frames, sample rates, bias, noise, latency, saturation and dropout. Include stationary/no-fault and sensor-only noise controls.

Every generated record must include canonical topic ID, generator revision, configuration hash, seed, units, coordinate frames, label-rule revision and provenance. Deterministic ground truth is computed from simulator state and versioned rules, not from model predictions. Label invariants and physical/geometric plausibility checks must execute before model fitting. Unsupported or unobservable cases are assigned UNKNOWN rather than forced into a class.

The dataset manifest must record source rights and commercial-use permission for every external asset. Synthetic assets must be internally generated or have documented licences and provenance. SHA-256 hashes, duplicate detection and leakage audits are mandatory. No dataset is accepted on the basis of an undocumented download or an ambiguous licence.

## 6. Methods and baselines

Signal-statistics/frequency features with classical classifier; threshold/state-machine detector; physics-residual features. Keep training budget and eligible observations equal.

The candidate method must be specified sufficiently to reproduce its inputs, preprocessing, architecture or algorithm, hyperparameters, training objective, stopping rule and inference procedure. If a learned model is used, its architecture, checkpoint hash, training data, code, licence, provenance, origin/control and security review must be recorded. No China-origin model, weights, cloud, compute, hardware or platform dependency is permitted under the project constraints.

All methods receive the same eligible records and group partitions. Hyperparameter selection is restricted to training and validation data. The test partition remains sealed until protocol, code, thresholds and analysis plan are frozen.

## 7. Experimental design

### 7.1 Data partition and leakage control

Group by terrain family × robot configuration/gait × fault seed and complete episode. Hold out terrain and fault combinations. Check that simulator latent source labels do not leak into model inputs.

The split manifest is generated once, versioned and hashed. All correlated frames, crops, windows, augmentations and derived modalities remain in the same partition. Preprocessing, feature selection, normalisation, calibration and threshold fitting use training/validation only. Leakage checks include latent simulator variables, target-derived metadata, future information, filenames, timestamps, seed shortcuts, duplicate scenes and accidental cross-partition temporal windows.

### 7.2 Ablations and negative controls

Ablations must isolate the contribution of each declared sensor modality, physical constraint, temporal component, uncertainty mechanism and fault-handling component. Each ablation is predeclared and reported, including unfavourable outcomes. Negative controls are defined before execution and must test whether the system produces confident outputs when the relevant event is absent, the sensor alone is corrupted, or observability conditions are violated. A confident error on a negative control is recorded as a failure, not removed as an outlier without a prespecified rule.

### 7.3 Out-of-distribution and robustness evaluation

Evaluation must include held-out scene/configuration families and severity-controlled shifts that are not used for model selection. Results are stratified by relevant environmental, geometric, dynamic, sensor and fault factors. Report metric-versus-severity curves, failure examples, and the supported operating domain. Do not extrapolate robustness beyond tested conditions.

## 8. Metrics, uncertainty and abstention

Event macro-F1, source-attribution accuracy, detection delay, false alarms per episode, calibration and UNKNOWN coverage; stratify by timing drift and terrain severity.

For probabilistic outputs, report an appropriate calibration metric with its exact implementation and binning or scoring details. Selective performance must be reported as risk versus coverage or a task-appropriate equivalent. Coverage must accompany every accuracy/error metric when abstention is available. Uncertainty is not synonymous with correctness; where possible, distinguish aleatoric uncertainty from epistemic/model uncertainty. The UNKNOWN rule and valid-prediction preconditions must be frozen before test evaluation.

## 9. Statistical analysis

Use complete terrain/gait/fault episode as the independent unit. Paired episode comparisons and group bootstrap intervals; time samples within episodes are not independent.

The analysis plan must state the independent unit, sample denominator, paired comparison, effect-size definition, confidence-interval method, bootstrap grouping, test assumptions and multiple-comparison treatment. Report all prespecified primary and secondary endpoints, including null or adverse results. Do not treat frames or time samples nested in one episode as independent replicates. Practical thresholds and sample-size justification are currently pending and must not be reverse-engineered from observed test results.

## 10. Results

**RESULTS PENDING — NO EXPERIMENTAL RESULTS ARE CLAIMED.**

This section is intentionally reserved for the executed study. It must contain: (1) generator and dataset audit results; (2) split and leakage audit; (3) baseline and candidate performance; (4) confidence intervals and effect sizes; (5) ablations; (6) negative-control outcomes; (7) OOD and sensor-fault performance; (8) calibration and risk–coverage; and (9) failure analysis. Every table must identify the independent unit, denominator, test partition hash, software revision and exact experiment record. No placeholder numerical values are permitted.

## 11. Discussion

The expected value of the proposed protocol is methodological: it makes assumptions, observability, sensor faults, group-level generalisation and uncertainty explicit. Whether the proposed method improves on the baselines is an empirical question and cannot be inferred from the protocol itself. If performance improves only on in-distribution synthetic scenes, the conclusion must remain limited to those scenes. If a simple baseline performs equally well, the manuscript should report that result and reconsider the complexity of the proposed method.

Model mismatch, uncalibrated dynamics and unrealistic contact simulation can create misleading residuals. The output is source attribution/abstention only; no certified fault diagnosis, hardware recovery success or autonomous recovery authority is implied.

A further limitation is the synthetic-to-real gap. Deterministic labels provide exact knowledge of the simulator state, but exact simulator labels do not establish that the simulator reproduces real-world sensor physics or product behaviour. Any future physical validation must be a separately designed study with calibrated hardware, independent reference measurements, safety review and a distinct evidence namespace.

## 12. Reproducibility, data governance and ethics

The release package must include source code, configuration files, environment specification, generator revision, seed list, dataset and split manifests, SHA-256 hashes, label schema, model/checkpoint provenance, exact commands, logs, immutable experiment records and an independent rerun report. Rights and licence checks apply to individual files and model weights, not only to dataset names. Data must not contain personal or identifying information. Where privacy is part of the task, privacy evaluation is a primary endpoint and not a marketing statement.

## 13. Conclusion

This manuscript defines a bounded, synthetic-first research protocol for **S02: Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies**. It specifies the hypotheses, mathematical task, observation model, deterministic ground-truth boundary, fair baselines, leakage-resistant evaluation, uncertainty reporting and evidence gates. It does not claim completed experiments, validated performance, physical readiness or scientific novelty. The next scientifically valid step is to implement the generator and label validator, freeze the practical thresholds and split, execute the prespecified baselines, and replace this protocol-led draft with an evidence-backed empirical paper only after independent review.

## Declarations

- **Funding:** No external funding is asserted in this draft; confirm before submission.
- **Competing interests:** To be completed by all authors.
- **Author contributions:** To be completed by the human authors using the target journal's taxonomy.
- **Data/code availability:** Pending implementation, rights review and reproducibility audit.
- **Ethics/privacy:** No human participants or personal data are specified in this synthetic-only protocol. Reassess if scope changes.
- **Physical validation:** Not performed / not verified.
- **Novelty:** Not cleared.
- **Journal and fees:** Target journal not selected. Current indexing, quartile, scope, licence and all charges must be checked; the project requires a zero-cost route with no mandatory APC, submission or page fees.

## References

A claim-level bibliography is **not yet frozen**. The final manuscript must cite verified full-text sources supporting the closest methods, sensor models, uncertainty metrics, synthetic-data validity, statistical design and domain-specific state of the art. Each citation must be checked against the original publication and its exact claim; no reference is invented or implied by this draft.
