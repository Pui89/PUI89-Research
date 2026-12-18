# AI NOMAD N02 — G1 Closest-Document Claim Chart (Pass 2)

**Date:** 19 December 2026  
**Branch:** feat/nomad-n02-fast-track-reopen-20261219  
**Gate:** G1 — closest-document claim review, pass 2  
**Decision:** **HOLD — HIGH COLLISION RISK; no defensible Novelty PASS**  
**Status:** DOCUMENTED from accessible publication text and research abstracts/full-text excerpts; official-register and independent bibliographic verification PENDING.

## 1. Pass 2 objective

Pass 2 targets two areas left open by Pass 1:
1. Cargo-monitoring disclosures that explicitly combine asynchronous sensor streams, timestamp alignment, sensor response lag, root-cause/event attribution and resource control.
2. Research that already studies causal multi-sensor fusion under operating-regime shift, counterfactual penalties, sensor-local versus process-level fault attribution, and temporal-lag-aware fusion.

This pass is a technical prior-art screen, not legal advice, patentability opinion or freedom-to-operate analysis. Abstracts/search interfaces are discovery aids; official publication documents, complete claims, prosecution histories and full papers must be verified before legal conclusions.

## 2. Additional patent documents

### D6 — CN121980360B
**Title:** A method for monitoring the status of container transportation based on multi-parameter sensing  
**Public record:** https://eureka.patsnap.com/patent/CN121980360B  
**Application:** CN202610442029.8; filing date shown 7 April 2026; publication date shown 14 August 2026. Secondary search interface reports the record as granted/active. Official CNIPA status and full bibliographic record remain to be verified.

**Directly inspected claim and description locations**
- Claim 1: Hall-switch trigger used as time reference; collects acceleration, attitude, position and temperature/humidity signals around trigger; correlates acceleration, attitude and position; classifies mechanical impact using impact-decay time constant and attitude-angle offset; asynchronously retrieves temperature/humidity for root-cause verification; generates joint event code and differentiated resource control.
- Description [0032]–[0038]: unified time reference; independent local clocks; clock drift calibration; resampling of different-rate streams to a common timeline; millisecond-level synchronization claim.
- Description [0047]–[0049]: expressly models temperature/humidity sensor inertia and a response time constant of approximately 15–30 seconds; explains delayed response to environmental change.
- Description [0177]–[0179]: resource control changes data collection, storage, sampling frequency and alarm strategy according to event classification.

**N02 element comparison**
| N02 proposed element | D6 disclosure | Screening |
|---|---|---|
| Container/cargo transport multimodal sensing | Claim 1 | Direct overlap |
| IMU acceleration and attitude plus temperature/humidity | Claim 1 | Direct overlap |
| Asynchronous environmental sensor retrieval after motion/event classification | Claim 1 | Direct overlap |
| Timestamp synchronization and resampling of different sampling rates | [0032]–[0038] | Direct overlap |
| Explicit temperature/humidity sensor response inertia / lag model | [0047]–[0049] | Direct overlap |
| Root-cause verification after mechanical event | Claim 1 | Direct overlap |
| Differentiated resource/power/data collection control | Claim 1; [0177]–[0179] | Direct overlap |
| Counterfactual paired interventions and calibrated abstention under held-out joint shifts | Not expressly established by the inspected claim 1 and passages | Open only; full claims/specification and related literature review required |

**Assessment:** VERY HIGH collision. D6 directly covers several of the previously proposed “narrow” differentiators: asynchronous retrieval, sensor clock alignment, environmental response lag, motion-event analysis, root-cause verification and differentiated resource control. A luggage-specific application is not a sufficient differentiator.

### D7 — WO2026215760A1 / WO2026215760A4 (same family)
**Title:** Cargo asset tracking and management system  
**Primary publication page:** https://patents.google.com/patent/WO2026215760A1/en  
**Priority claimed:** 7 April 2025 (US provisional applications listed in [0001]); publication family and status require WIPO/EPO register verification.

**Directly inspected claim and description locations**
- Claim 1: cargo-space sensor modules; environmental sensors measure temperature, pressure, humidity and vibration; environmental compensation algorithms; sensor fusion; adaptive duty cycling and multiple power states in response to measured environmental thresholds.
- Claim 3: environmental compensation based on temperature, pressure, humidity and vibration; ML for anomaly detection and sensor fusion.
- Claim 4: active/idle/sleep modes; transitions based on cargo presence, motion and environmental conditions; intelligent duty cycling and battery monitoring.
- Description [0112]–[0117]: multimodal cargo sensor arrays, environmental compensation and adaptive duty cycling.
- Description [0161]–[0162]: battery operation and sensor duty cycling based on sensor inputs, motion and door-state transitions.
- Description [0181]: temperature, humidity and vibration models used to compensate sensor outputs.

**N02 element comparison**
| N02 proposed element | D7 disclosure | Screening |
|---|---|---|
| Cargo environmental sensing plus vibration | Claim 1 | Direct overlap |
| Environmental compensation and multimodal fusion | Claims 1 and 3 | Direct overlap |
| Motion/environment-triggered adaptive duty cycle | Claims 1 and 4; [0162] | Direct overlap |
| Battery-aware operation | Claim 4; [0161]–[0162] | Direct overlap |
| Anomaly detection / cargo monitoring | Claims 2–3 | Direct overlap |
| Luggage-scale packaging and counterfactual causal attribution | Not required by inspected claims | Open; not a novelty finding |

**Assessment:** VERY HIGH collision for energy-constrained multimodal cargo monitoring, environmental compensation and adaptive sensing.

## 3. Additional research literature

### L11 — Feng et al. (2026), “Causality-Aware Multi-Sensor Fusion for Explainable Fault Diagnosis of IoT-Enabled Equipment Under Operating-Regime Shift”
**Discovery record:** https://researchprofiles.tudublin.ie/en/publications/causality-aware-multi-sensor-fusion-for-explainable-fault-diagnos/

**Inspected abstract/contribution summary**
- Addresses sensor arrays with sampling rates spanning nearly five orders of magnitude.
- Critiques common-grid resampling and loss of physically ordered sensor relationships.
- Proposes lag-resolved causal structure, stability-selected edge reliability, lag-delayed attention bias, counterfactual penalty on regime-encoding channels and interventional edge-level explanations.
- Reports evaluation under operating-regime shift; the abstract notes the causal graph did not improve mean accuracy and removing it performed better on both shifted protocols.

**N02 comparison:** VERY HIGH conceptual collision with the proposed lag-resolved causal fusion, counterfactual regime-shift testing and interventional explanation. It is industrial equipment rather than luggage; application domain alone is not enough. Obtain publisher version, DOI, complete methods and publication metadata before relying on details.

### L12 — “Hierarchical Residual Attribution with Supervised Channel Shortlisting for Sensor-Local and Process Fault Diagnosis in Multivariate Sensor Time Series” (2026)
**Discovery record:** https://www.mdpi.com/1424-8220/26/15/4986

**Inspected abstract/full-text excerpts**
- Separates normal, sensor-local fault and process-level fault windows.
- Explicit sensor-local fault types include drift, dropout, clipping, time lag and noise-floor change.
- Uses controlled injected perturbations and known source/channel labels.
- Evaluates source-level diagnosis and affected-channel shortlisting on synthetic multivariate data, UCI HAR and UCI Air Quality.
- Uses split-before-injection controls and reports source diagnosis metrics including macro-F1, ROC-AUC, PR-AUC and false-alarm rate.

**N02 comparison:** VERY HIGH for source-level attribution between sensor faults and process/environmental faults, lag/fault injection and reproducible perturbation-based evaluation. N02 cannot claim sensor-fault versus true-event attribution or synthetic injected fault labels as a novel contribution without a much narrower, demonstrably different protocol and method.

### L13 — “Data-Driven Calibration and Reference-Free Drift Detection for Multi-Modal Sensor Systems” (2026)
**Discovery record:** https://www.mdpi.com/1424-8220/26/21/7016

**Inspected abstract/full-text excerpts**
- Addresses measurement bias, cross-sensitivity, temporal drift and domain shift across devices/sites.
- Uses cross-sensor residual monitoring to flag injected gradual drift where reference instruments are unavailable.
- Reports limits: detects cross-sensor inconsistency rather than isolating the faulty sensor; evaluates injected drift rather than real sensor ageing; some modalities are harder to reconstruct from other channels.

**N02 comparison:** HIGH for reference-free drift detection and multi-modal cross-sensor residuals. The documented limitations may inform a rigorous baseline, but do not themselves establish a new N02 contribution.

### L14 — Qiu et al. (published online 31 December 2025; journal issue 2026), “Online sensor fault diagnosis method based on time series prediction and independent component naive Bayesian classifier”
**DOI:** https://doi.org/10.1088/1361-6501/ae2e2e  
**Publisher page:** https://iopscience.iop.org/article/10.1088/1361-6501/ae2e2e

**Inspected abstract**
- Diagnoses stuck, drift, bias and weak early sensor faults.
- Uses time-series prediction, residual generation, independent component analysis and a naive Bayesian classifier.
- Evaluates on Intel Labs and Home Monitoring System datasets.

**N02 comparison:** HIGH for online temporal residual-based sensor fault diagnosis. It is not a luggage/cargo environmental attribution system, but it narrows the space for generic sensor-fault residual methods.

### L15 — Serdio et al. (2014), “Fault detection in multi-sensor networks based on multivariate time-series models and orthogonal transformations”
**DOI:** https://doi.org/10.1016/j.inffus.2014.03.006  
**Publisher page:** https://www.sciencedirect.com/science/article/pii/S1566253514000451

**Inspected abstract**
- Multivariate lagged time-series models and orthogonal transformations for residual-based fault detection in multi-sensor networks.
- Uses channel dependencies and incremental temporal residual analysis.
- Reports improvements over static models in four real-world condition-monitoring scenarios.

**N02 comparison:** HIGH for lagged multivariate sensor dependency and residual-based fault detection; generic lagged residual fusion is not a novelty basis.

## 4. Pass 2 consolidated matrix

| Proposed N02 differentiator | New closest evidence | Result |
|---|---|---|
| Asynchronous IMU + environmental stream alignment | D6 claim 1 and [0032]–[0038] | REJECT as standalone novelty basis |
| Explicit environmental sensor response lag / inertia | D6 [0047]–[0049] | REJECT as standalone novelty basis |
| Motion/event-triggered environmental root-cause verification | D6 claim 1 | REJECT as standalone novelty basis |
| Differentiated sensing/resource control after event classification | D6 [0177]–[0179]; D7 claims 1 and 4 | REJECT as standalone novelty basis |
| Cargo environmental compensation + adaptive duty cycling | D7 claims 1, 3, 4 | REJECT as standalone novelty basis |
| Causal lag-resolved sensor fusion under regime shift | L11 | VERY HIGH collision; not a novelty basis |
| Counterfactual penalty / interventional explanation for sensor fusion | L11 | VERY HIGH collision; not a novelty basis |
| Sensor-local versus process-level attribution using injected lag/drift/dropout | L12 | VERY HIGH collision; not a novelty basis |
| Reference-free cross-sensor drift detection | L13 | HIGH collision |
| Temporal residual sensor-fault diagnosis | L14–L15 | HIGH collision |
| Luggage-specific causal counterfactual benchmark under joint payload × pose × motion × exposure × sensor-fault shifts, with calibrated abstention and measured energy frontier | No exact single source established in this pass | OPEN QUESTION ONLY; absence from this sample is not evidence of novelty |

## 5. Revised G1 conclusion

**G1 remains HOLD — HIGH COLLISION RISK.**

Pass 2 materially weakens the proposed “narrow” N02 direction. In particular:
- D6 already combines asynchronous IMU/environmental sensing, timestamp alignment, explicit temperature/humidity response inertia, event/root-cause verification and differentiated resource control in container transportation.
- L11 already studies lag-resolved causal multi-sensor fusion, counterfactual regime-shift penalties and interventional explanations.
- L12 already separates sensor-local faults from process faults using controlled injected perturbations and evaluates lag/drift/dropout scenarios.

Therefore, do not present the following as novel in N02:
- motion-compensated environmental attribution in cargo;
- asynchronous multimodal sensor alignment;
- explicit environmental sensor response-lag modelling;
- causal/lag-resolved sensor fusion under operating-regime shift;
- counterfactual penalties or interventional explanations in multi-sensor fault diagnosis;
- sensor-fault versus process-fault attribution with synthetic injected perturbations;
- adaptive duty cycling and resource control.

### Remaining possible question (not approved and not yet shown novel)

A much narrower candidate would need to demonstrate a genuinely distinct, luggage-specific scientific contribution beyond the above prior art. One possible falsifiable research question for *further screening only* is:

> Under physically constrained luggage trajectories, can a pre-registered intervention benchmark quantify when environmental exposure is not identifiable from available sensors, and provide statistically calibrated abstention bounds under unseen combinations of payload thermal mass, orientation, enclosure airflow, motion, sensor response dynamics, clock uncertainty and simultaneous faults—while measuring the energy cost of obtaining sufficient evidence?

This is not a novelty claim. It may still be covered by prior work in observability, identifiability, selective prediction, conformal risk control, causal system identification or thermal sensing. Do not implement a full model until those adjacent fields are screened.

## 6. Next gate / stop rule

1. Verify D6 and D7 against CNIPA/WIPO/EPO/USPTO official registers and retrieve complete official documents and family/prosecution records.
2. Obtain the publisher PDFs and full methods/supplementary files for L11–L13; verify exact publication dates, DOI, authorship, code and data availability.
3. Screen adjacent foundational work on observability/identifiability of thermal systems, sensor response dynamics, selective classification/conformal risk control, causal system identification and simultaneous sensor faults.
4. Complete the final 20–30 *closest-document* chart with exact claims, paragraph/page references, priority/family status, methods, datasets and explicit claim-element mapping.
5. If the candidate is already covered in combination, **REJECT N02** rather than title-shifting. If a clear, reproducible distinction survives, define a small synthetic-only feasibility experiment and keep it separate from novelty proof.

**No model, synthetic generator, dataset download, training, test, validation, physical prototype, paid service, GitHub Actions run, merge or deployment is claimed or started by this document.**

## 7. Limitations and provenance

- D6 and D7 were inspected through publicly accessible patent search pages, not certified official-register copies.
- L11–L15 were screened from publisher or institutional pages and accessible abstracts/excerpts; complete peer-review and supplementary material checks remain.
- A recent publication may have priority or online-first dates that differ from issue dates; verify bibliographic chronology.
- Chinese-origin publications are included solely as prior-art evidence; this does not authorize China-origin hardware, sensors, models, compute, cloud or platform dependencies for PUI89.
- This is a research-screening document, not legal advice, patentability opinion or freedom-to-operate analysis.
