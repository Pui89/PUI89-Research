# PUI89 — H02 First-Paper Execution Charter

**Date:** 18 December 2026  
**Status:** IMPLEMENTED AS A RESEARCH-PLANNING RECORD — PROPOSED; G1/G2 HOLD; NO EXPERIMENTS RUN.  
**Canonical identity:** H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment  
**Product:** AI HOME  
**Portfolio authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`  
**Protocol authority:** `PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md` and `PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md`

> This charter selects H02 as the current first-paper workstream to investigate. It does not certify novelty, authorize training, approve data/model rights, establish physical detector validity, or claim Q1 acceptance. The canonical H02 ID/title/scope remain unchanged.

## 1. First-paper decision

**Selected workstream:** H02 — AI HOME.

**Provisional research direction:** *Evidence Sufficiency under Correlated Sensor Failures for Multimodal Home Hazard Detection.*

This is a working direction within canonical H02, not a new topic ID or an approved final manuscript title.

**Why H02 is selected for the next work cycle**
- The canonical H02 question already has a falsifiable three-way output: `HAZARD_SUPPORTED`, `NO_HAZARD_SUPPORTED`, and `INSUFFICIENT_EVIDENCE`.
- Hazard/event state, sensor response and injected fault state can in principle be generated deterministically in a controlled simulator, without human annotation or pseudo-labels.
- Correlated failures and contradictory observations provide a precise stress-test axis, rather than a generic claim that multimodal fusion is novel.
- A useful first study can begin with small deterministic baselines and synthetic scenarios on free local tools, subject to simulator credibility and resource checks.

**Why this is not a novelty pass**
- A 2026 degradation-aware multimodal hazard-detection paper already evaluates physical sensor degradation: https://doi.org/10.3390/s26237472
- Multi-sensor fault detection for building monitoring predates this study: https://doi.org/10.1016/j.jobe.2024.110573
- Smart-home security and multimodal sensor-failure literature is broader than the two examples above. Selective prediction, uncertainty estimation, evidence sufficiency, fault diagnosis and correlated-failure handling must also be searched.
- The closest papers have not yet been fully appraised in a reproducible claim-by-claim matrix for this charter. G1 therefore remains **HOLD**.

**Portfolio decision update:** H02 supersedes N01 as the current first-paper workstream candidate. N01 is returned to the candidate pool; it is not rejected as a research topic. This update does not change any of the 12 canonical topic definitions.

## 2. Research question and hypotheses

### Primary research question

Can a fault-aware multimodal evidence-assessment method distinguish supported hazard, supported no-hazard and insufficient evidence under correlated sensor failures and contradictory observations, while controlling missed-hazard risk?

### Falsifiable hypotheses

- **H1 — Evidence sufficiency:** An explicit evidence-sufficiency decision layer reduces unsupported confident decisions compared with ordinary score-level fusion under predeclared correlated-fault conditions.
- **H2 — Safety trade-off:** Any reduction in unsupported alerts does not exceed a predeclared allowable increase in missed-hazard rate. If the missed-hazard bound is violated, H1 is not considered a useful safety-monitoring improvement.
- **H3 — Fault interaction:** Joint/correlated sensor failures produce materially different failure patterns from independent single-sensor failures; a method evaluated only on isolated faults is insufficient evidence for the main claim.
- **H4 — Generalisation:** The result persists on held-out room layouts, hazard combinations, sensor-response parameters and fault-generation seeds, not merely on random frames from familiar episodes.

Hypotheses and thresholds must be frozen in the protocol before locked-test evaluation. Numerical acceptance thresholds are **NOT YET SET** and must be justified using baseline development data, not selected after examining the final test set.

## 3. Operational decision ontology

The model output is an evidence decision, not a certified statement about real home safety.

| Output | Operational meaning | Required condition |
|---|---|---|
| `HAZARD_SUPPORTED` | Available, sufficiently reliable evidence supports a defined simulated hazard event. | Hazard evidence passes predeclared support criteria and the evidence-quality gate. |
| `NO_HAZARD_SUPPORTED` | Available evidence supports no defined hazard within the monitored scope and time window. | Required sensor coverage/health and observability criteria are met; absence of an alert alone is not enough. |
| `INSUFFICIENT_EVIDENCE` | Evidence cannot support either conclusion reliably. | Missing, stale, contradictory, out-of-calibration or fault-corrupted evidence crosses a predeclared insufficiency rule. |

The evaluator may retain the simulator's true hazard and fault states as reference data. Those hidden evaluator fields must not leak into model inputs or training targets except through the permitted deterministic operational-label generation pipeline.

Do not collapse `INSUFFICIENT_EVIDENCE` into the negative/no-hazard class. Report its coverage and error consequences separately.

## 4. Study scope and boundaries

**In-scope simulated signal families**
- Smoke/heat proxy and temperature trends.
- Water-leak / moisture / humidity proxy.
- Electrical-load anomaly proxy.
- Door/window state and proximity/context signals where they contribute to a defined hazard scenario.
- Sensor-health metadata: timestamp freshness, missingness, stuck values, drift, noise, bias, calibration status and channel contradiction.

**Out of scope**
- Certified fire, smoke, gas, electrical or water-leak detection performance.
- Replacing certified detectors, emergency services or human response.
- Claims about real-home incident rates or real-world safety from synthetic experiments.
- Medical, biometric, identity or occupant profiling.
- Actuation of electrical, gas, water or building-control systems.

Each simulated hazard must have a precise source state, onset, duration, severity parameter and observable sensor-response model. A synthetic proxy must not be described as a validated physical sensor model.

## 5. Automatic ground truth and zero-human-label policy

Permitted ground-truth sources for the proposed study:
1. Simulator hazard source state and event timeline.
2. Versioned deterministic hazard/event rules.
3. Explicit sensor-response equations and parameters.
4. Simulator sensor-fault injection schedule and fault parameters.
5. Traceable configuration metadata, units, timestamps and calibration state.

**Prohibited:** human annotation, manual label correction, pseudo-labels, model predictions as truth, or converting unknown/ambiguous states into negative examples.

Every generated episode must retain:
- Episode and scene IDs; generator version; random seed.
- Room/layout and asset configuration.
- Hazard type, source intensity, start/end time and simulator state reference.
- Sensor type, units, sample rate, timestamp, response-model version and calibration assumptions.
- Fault type, onset/duration, affected channel(s), magnitude and correlation-group ID.
- Label source/rule version, known/unknown state and SHA-256 manifest.

Keep operational labels and evaluator-only reference state separate. A rule or sensor signal cannot independently validate itself. If simulator source dynamics are too simplistic to support the claim, narrow the claim or stop; do not present simulation fidelity as established.

## 6. Correlated-fault experiment design

The primary independent variables are:

- Hazard: type, source intensity, precursor, duration and overlapping events.
- Sensor availability: full, single-channel missing, multi-channel missing.
- Fault mode: dropout, delay, jitter, stuck-at, bias, drift, noise, saturation, calibration shift and contradictory readings.
- Fault dependency: independent faults versus shared-cause/correlated faults.
- Correlation structure: same-cause sensor group, overlapping onset windows, shared environmental interference and common communication loss.
- Environment: held-out room geometry, sensor placement, asset layout and event combinations.

Create paired counterfactual episodes from the same underlying hazard scene:
- nominal sensors;
- one sensor faulty;
- multiple independent sensors faulty;
- multiple correlated sensors faulty;
- contradictory but individually plausible readings;
- sensor fault without hazard;
- hazard with partial sensor failure;
- no hazard with nuisance signals that resemble hazard precursors.

The generator must define correlation mathematically and record the shared cause. Do not label arbitrary simultaneous faults as correlated without a specified dependency mechanism.

## 7. Baselines and candidate method

Implement simple baselines first. Do not choose a deep model before establishing these reference points.

| Baseline / method | Purpose |
|---|---|
| Per-sensor deterministic thresholds | Transparent lower-complexity reference. |
| Fixed/weighted score-level fusion | Tests whether ordinary fusion is sufficient. |
| Rule-based sensor-health gate + fusion | Strong transparent fault-aware baseline. |
| Classical tabular model (e.g. Random Forest or gradient boosting) | Learnt non-temporal reference, subject to local availability/licence checks. |
| Temporal model (e.g. TCN) | Tests whether sequence context adds value. |
| Proposed evidence-sufficiency layer | Explicit tri-state decision and calibrated abstention/insufficiency logic. |

Candidate models are not approved dependencies. Check each model/library's current licence, commercial-use and adaptation rights, provenance, origin/control, installation footprint and zero-cost local feasibility before adoption.

The proposed contribution must be isolated by ablation:
- without sensor-health features;
- without correlated-fault training/evaluation conditions;
- without contradiction handling;
- without evidence-sufficiency layer;
- independent-fault-only versus correlated-fault-aware training;
- calibrated versus uncalibrated confidence.

## 8. Data splits and leakage controls

Split by complete simulator episode and hold out combinations, not random windows or adjacent time steps.

Required separation:
- Train: development layouts, hazard combinations, response parameters and fault seeds.
- Validation: distinct episode IDs and parameter combinations for model/threshold selection.
- Locked test: unseen room layouts plus held-out hazard/fault combinations and seeds.

No episode, generated scene state, paired counterfactual family or near-duplicate time window may cross splits. Publish split manifests and hashes. Keep the locked test inaccessible to iterative threshold tuning.

## 9. Primary metrics and statistical plan

Report at minimum:

**Hazard performance**
- Per-hazard precision, recall, F1 and PR-AUC.
- Missed-hazard rate / false-negative rate.
- Unsupported-alert rate, defined explicitly against simulator reference state.
- Warning lead time for scenarios with a defined precursor.

**Evidence and fault performance**
- Three-way decision confusion matrix and macro-F1.
- `INSUFFICIENT_EVIDENCE` coverage and conditional error.
- Fault detection recall and fault-type macro-F1.
- Contradiction detection rate.
- Calibration (ECE and Brier score where probability semantics are justified).
- Risk–coverage curve and selective risk.

**Robustness**
- Results by independent vs correlated faults.
- Results by fault family, number of failed channels and hazard type.
- Worst-condition performance, not only aggregate average.
- Held-out layout / parameter / seed performance.

Use episode-level paired comparisons where appropriate; report effect sizes and uncertainty intervals. Multiple windows from one episode are not independent samples. Record failed runs, exclusions and unknown labels. Statistical tests and primary endpoints must be chosen before locked-test evaluation.

## 10. G1 novelty audit — mandatory before implementation of the proposed model

Search and appraise these closest-work families:

1. Degradation-aware multimodal home/smart-building hazard detection, including the 2026 Sensors paper above.
2. Sensor fault detection, diagnosis and fault-tolerant fusion in building management and indoor monitoring.
3. Correlated/common-cause sensor failures and multi-sensor reliability.
4. Contradiction-aware multimodal fusion and evidence theory.
5. Selective classification, abstention, conformal prediction and risk–coverage for safety-critical monitoring.
6. Missing-modality and asynchronous sensor fusion under temporal faults.
7. Home hazard detection for smoke, heat, gas, water leak, electrical load and intrusion/context signals.
8. Synthetic sensor simulation and benchmark construction for fault-aware multimodal AI.

For every search, record database, date, exact query, filters, results retrieved, duplicates, full texts obtained, exclusion reasons and citation-chain steps. At minimum search Crossref/OpenAlex or equivalent bibliographic indexes plus publisher pages and scholarly preprint repositories. Search both exact phrases and concept combinations; do not rely on title matching.

For each closest paper, complete this comparison:

| Dimension | Required comparison |
|---|---|
| Task | Hazard detection, sensor diagnosis, evidence sufficiency, abstention or combined task? |
| Environment | Home, smart building, industrial monitoring, generic multimodal benchmark? |
| Modalities | Which sensors and how are timestamps/units aligned? |
| Fault model | Independent, correlated/common-cause, contradictory, missing, drift, stuck, delay? |
| Output ontology | Binary, multi-class, fault type, confidence, UNKNOWN/ABSTAIN? |
| Ground truth | Physical measurements, human labels, simulator state, rules, proxy labels? |
| Method | Threshold/rule fusion, probabilistic, learned fusion, temporal model, selective prediction? |
| Evaluation | Missed hazards, unsupported alerts, coverage, calibration, worst-case and held-out tests? |
| Limitations | What is explicitly not solved or validated? |

**G1 PASS rule:** only pass if full-text appraisal and citation chaining show a specific contribution not already established by the closest work, and the proposed experiment can test that difference. An unsearched family, inaccessible key full text, or unresolved direct overlap keeps G1 at HOLD. If a closest paper already establishes the proposed contribution, narrow or reject the claim; do not rename it.

## 11. G2 rights and zero-cost gate

Before any dataset/model is downloaded or used:
- Record source URL, owner, version, access date and SHA-256.
- Verify commercial-use rights and AI training/adaptation rights separately.
- Verify privacy, consent, redistribution and publication conditions.
- Verify provenance and origin/control under the current PUI89 policy.
- Check model/code licences and dependencies individually.
- Confirm execution can be done with free local tools and available hardware.
- Unknown or ambiguous rights = HOLD; prohibited origin/control or incompatible terms = REJECT.

This charter does not authorize downloads, purchases, paid APIs, paid cloud/GPU, paid services, Kaggle or GitHub Actions.

## 12. Stop / revise criteria

Stop or redesign the study if any of the following occurs:
- G1 finds an existing paper that already establishes the claimed tri-state/correlated-failure contribution.
- The correlated-fault generator does not represent an explicit, reproducible shared-cause mechanism.
- Synthetic sensor response assumptions are too weak to support even the stated simulation claim.
- The proposed method cannot beat transparent fault-aware rules on the predeclared primary outcomes.
- Unsupported-alert reduction is achieved by increasing missed-hazard rate beyond the predeclared bound.
- The model hides difficult cases by increasing `INSUFFICIENT_EVIDENCE` without reporting coverage and conditional risk.
- Results fail on held-out layouts/fault combinations or cannot be independently reproduced.
- Data/model rights, privacy, provenance or zero-cost execution cannot be established.

A HOLD or REJECT decision is a valid research outcome. Do not preserve the topic merely to maintain one paper per product.

## 13. Execution stages and current status

| Stage | Required artifact | Current status |
|---|---|---|
| A — Scope selection | This H02 charter; canonical scope preserved | **DOCUMENTED** |
| B — G1 literature audit | Search log, full-text appraisal, citation chain, comparison matrix | **IN PROGRESS — INTERIM AUDIT RECORDED; HOLD** |
| C — G2 rights audit | Dataset/model/source rights register | **NOT YET COMPLETED — HOLD** |
| D — G3 simulator/GT design | Simulator specification, label rules, independent evaluator schema | **PROPOSED** |
| E — G4 protocol freeze | Baselines, splits, endpoints, thresholds, statistical plan | **NOT YET FROZEN** |
| F — Implementation | Versioned code and conformance tests | **NOT STARTED** |
| G — Experiments | Raw outputs, logs, hashes, reproducible commands | **NOT RUN** |
| H — Independent validation | Independent replay/review and claim-to-evidence matrix | **NOT RUN** |
| I — Journal fit | Verified Q1 category/year/scope/APC policy | **NOT ASSESSED** |

**Immediate next action:** continue the G1 literature audit using [H02 G1 Interim Full-Text Audit (19 Dec 2026)](PUI89_H02_G1_FULLTEXT_AUDIT_INTERIM_20261219.md). The interim audit records full-text appraisal of SAFIRE and partial/publisher-record appraisal of other closest works. It is not a completed systematic review. Do not implement a bespoke model or train until the remaining full-text and citation-chain review is complete.

## 14. Decision record

- H02 is the selected first-paper workstream for the next research cycle.
- Working direction: evidence sufficiency under correlated sensor failures.
- Canonical topic ID/title/scope unchanged.
- Novelty: **HOLD**.
- Data/model rights: **HOLD**.
- Ground-truth implementation: **PROPOSED / NOT IMPLEMENTED**.
- Experiments and validation: **NOT RUN**.
- Q1 journal status: **NOT ASSESSED**.


## 15. G1 discovery update — 18 December 2026 (not a completed systematic review)

A further discovery search found several additional close works. This **raises H02 collision risk** and narrows what can plausibly be claimed. Search-engine discovery is not a complete database search; full-text appraisal is explicitly marked below.

| Prior work | Verified scope from available source | Relevance to H02 | Current appraisal status |
|---|---|---|---|
| Heng et al., *IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion*, Sensors (2026), https://doi.org/10.3390/s26237472 | Audio-visual hazard fusion; physically captured noise, low-light and occlusion degradation; edge deployment. The article reports forced five-category outputs and notes that unknown-input rejection is needed; it also reports material missed-hazard limitations and calls the system a lab proof of concept. | Direct hazard/fusion/degradation overlap. It does not, in the inspected text, establish H02's exact tri-state decision under correlated multi-sensor faults. | **FULL ARTICLE OPENED; detailed sections inspected.** |
| Boubeta-Puig et al., *SAFIRE: An Advanced Platform for Early Fire Detection and Automated Response in Smart Homes*, Fire Technology (published 15 Dec 2026), https://doi.org/10.1007/s10694-026-02038-3 | Smart-home fire detection correlating smoke-detector state, temperature, humidity and temporal event patterns; simulated fire/nuisance scenarios; Raspberry Pi 5 edge deployment. | Very close to home hazard multimodal evidence correlation. Uses configurable deterministic complex-event patterns rather than the proposed learned fault-aware tri-state method; sensor-fault robustness is not established in the inspected abstract/body sections. | **FULL ARTICLE OPENED; abstract and contribution/method description inspected.** |
| Lazrak et al., *A systematic review of AI powered adaptive smart home security using multimodal sensor fusion edge intelligence and privacy preserving architectures*, Discover Artificial Intelligence (2026), https://doi.org/10.1007/s44163-026-02157-4 | Systematic review of 87 primary studies across IEEE Xplore, Scopus, Web of Science, ScienceDirect and Google Scholar (2018–2026); includes environmental sensors, hazard monitoring, multimodal fusion and adaptive smart-home security. | Makes broad smart-home multimodal novelty claims untenable. Must be mined for primary studies relevant to hazard/fault/abstention. | **FULL REVIEW OPENED; abstract and scope inspected; primary-study extraction not completed.** |
| *SAFE: Sensor-Aware Fusion Engine for Fault-resilient In-home Health Activity Monitoring*, IEEE/ACM CHASE (2026), https://doi.org/10.1109/CHASE69719.2026.00018 | Environmental-sensor activity recognition with dynamic reliability reweighting; evaluates five fault types including single- and dual-sensor faults. | Strong adjacent overlap for in-home sensor-aware fusion under multiple sensor faults, although the task is activity recognition rather than hazard evidence assessment. | **ABSTRACT / publisher record only; full text not yet appraised.** |
| *Conformal prediction-based multi-sensor classification*, Neurocomputing (2026), https://doi.org/10.1016/j.neucom.2026.133182 | Learns dependencies among sensor conformal p-values without assuming independence; addresses correlated sensor evidence and missing views with finite-sample coverage. | Direct methodological collision with a generic claim of confidence/uncertainty fusion under correlated modalities. | **FULL ARTICLE PAGE AND INTRODUCTION/PROBLEM FORMULATION OPENED; method/results require full appraisal.** |
| Heddoub et al., *Class-conditional conformal prediction with discriminant-analysis backbones for reliable open-set fault diagnosis in safety-critical industrial systems*, Journal of Process Control (2026), https://doi.org/10.1016/j.jprocont.2026.103701 | Class-conditional conformal prediction; prediction sets and explicit rejection of unknown faults. | Direct methodological collision with generic UNKNOWN/ABSTAIN or reject-option novelty, though application is industrial fault diagnosis. | **FULL ARTICLE PAGE AND ABSTRACT/INTRODUCTION OPENED; full comparison pending.** |
| Tariq et al., *Multi-sensor fault detection and correction for automated IAQ monitoring in smart buildings...*, Journal of Building Engineering (2024), https://doi.org/10.1016/j.jobe.2024.110573 | Attention-based denoising autoencoder and GRU prediction for multi-sensor IAQ fault detection/correction. | Direct smart-building multi-sensor fault overlap. | **ABSTRACT / publisher metadata inspected; full text not yet appraised.** |
| Xu et al., *A fault detection and diagnosis method ... for multi-sensor faults at VAV terminals*, Energy and Buildings (2025), https://doi.org/10.1016/j.enbuild.2025.116462 | Reports seven single-source and six multi-source fault types on real VAV system data. | Shows multi-source building sensor faults are already addressed; cannot claim multi-sensor fault detection itself as new. | **ABSTRACT / publisher metadata inspected; full text not yet appraised.** |
| Chahine & Noura, *BRICK-Automated Virtual Temperature Sensors for Sensor Fault Detection, Isolation, and Discrimination in Smart-Building HVAC Systems*, Sensors (2026), https://doi.org/10.3390/s26113465 | Uses inter-sensor relationships and correlated sensor inconsistencies for bias-fault detection/isolation in HVAC. | Adjacent overlap for correlated sensor evidence and smart-building fault reasoning. | **FULL ARTICLE OPENED; abstract and introduction inspected.** |
| Wang et al., *Reliability analysis of smart home sensor systems subject to competing failures*, Reliability Engineering & System Safety (2022), https://doi.org/10.1016/j.ress.2022.108327 | Reliability analysis of smart-home sensor systems with competing failures. | Establishes that multiple/competing smart-home sensor failures are not a new system concept; it is reliability analysis rather than AI hazard decision. | **ABSTRACT / publisher metadata inspected; full text not yet appraised.** |
| Pană et al., *From Signals to Remaining Useful Life: Multimodal Sensor Fusion for Fault Diagnosis and Prognostics—Methods, Pitfalls, and Reporting Standards*, Sensors (2026), https://doi.org/10.3390/s26123661 | Systematic scoping review of multimodal fault-aware fusion, sensor-fault taxonomy, synchronization, uncertainty and validation pitfalls. | Broadens the required prior-art review and sets expectations for fault injection, calibration, leakage control and transparent reporting. | **FULL ARTICLE OPENED; abstract and core taxonomy inspected.** |
| Alhusaini et al., *Multimodal approaches in hazard detection and risk assessment: current methods and future trends*, Journal of King Saud University Computer and Information Sciences (2026), https://doi.org/10.1007/s44443-026-01269-2 | Structured narrative review of 89 publications, including 39 original hazard-detection studies and multimodal fusion across application domains. | Broad hazard-fusion review; H02 cannot claim general multimodal hazard detection or fusion as novel. | **FULL REVIEW OPENED; abstract and introduction inspected.** |

### Consequence for the H02 novelty claim

The following are **not defensible novelty claims**:
- multimodal home hazard detection;
- sensor-fault-aware fusion in general;
- multi-sensor or dual-sensor fault detection in general;
- confidence thresholds, conformal prediction, UNKNOWN/ABSTAIN or open-set rejection in general;
- temporal correlation of smoke, temperature and humidity for residential fire detection;
- robustness to missing or degraded modalities in general.

The only remaining candidate distinction to test is a **task-specific, formally evaluated decision policy** for home hazard evidence under explicitly generated common-cause/correlated sensor faults, where:
1. the hazard state and sensor-fault state are separately known from simulator ground truth;
2. the method distinguishes hazard evidence from sensor-health evidence (not merely classifies fault labels);
3. the three-way output is evaluated jointly against missed-hazard risk, unsupported-alert risk, and abstention coverage;
4. correlated/common-cause faults are compared against independent faults and against strong rules, learned reliability weighting, and conformal/set-valued baselines;
5. the evaluation includes held-out hazard/fault combinations and reports the limits of synthetic sensor models.

Even this distinction is **only a hypothesis**. If the full-text/citation-chain review finds it already established, H02 must be narrowed or rejected as the first paper. A new home dataset or a new product application alone is not sufficient.

**Updated G1 risk:** HIGH / HOLD. H02 remains the current audit workstream because the user selected it for investigation, but it is not yet confirmed as the best viable Q1 paper. Do not implement a bespoke neural architecture or begin training until the remaining full-text review and closest-method comparison are complete.
