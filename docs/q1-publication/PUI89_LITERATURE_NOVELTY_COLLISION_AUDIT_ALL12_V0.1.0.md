# PUI89 Literature & Novelty Collision Audit — All 12 Topics

Date: 18 December 2026 | Version: 0.1.0  
**Status: Initial targeted scan only. Not a systematic review. Novelty is not established.**

## Purpose and integrity

This is an initial collision screen based on topic-specific scholarly/publisher searches. Search-result discovery is not full-text appraisal. Verify version-of-record metadata and read the closest papers before citing them in a manuscript. No novelty, experiment, dataset clearance, Q1 quartile or acceptance is claimed.

A combination of known methods, uncertainty estimation, synthetic data or a new product application is not automatically novel. Literature from any country may be cited; this does not authorize use of restricted-origin models, datasets, hardware or infrastructure. Dataset/code/model rights require separate file-level review.

## Executive matrix

| Topic | Closest prior work identified | Risk | Required narrowing |
|---|---|---:|---|
| C01 | Coconut maturity classification already studied: [Mandava et al. 2024](https://doi.org/10.1016/j.matpr.2023.09.071); [IJACSA 2024](https://doi.org/10.14569/IJACSA.2024.0151175) | High | Four strictly observable exterior-appearance groups, not biological maturity/harvest readiness; deterministic synthetic labels, nuisance robustness and abstention. |
| C02 | Fruit multi-view RGB-D 3D localization: [Hu et al. 2026](https://doi.org/10.1016/j.compag.2025.111221); [Hossain et al. 2026](https://doi.org/10.3390/robotics15020047) | High | Propagate detection, depth and calibration uncertainty into target pose and robot reachability; independent geometric reference. |
| S01 | Real-world and policy-dependent quadruped traversability: [IEEE TRO 2025/26](https://doi.org/10.1109/TRO.2025.3645885); [IEEE TASE 2026](https://doi.org/10.1109/TASE.2026.3696520) | Very high | Generic terrain perception is not novel; test a defined false-safe risk under sensor degradation/unseen terrain against policy-conditioned baselines. |
| S02 | Terrain-induced vibration attribution and robot/system anomaly detection. Cited fall-prediction studies are legacy-scope references, not direct collision evidence. | HOLD / search incomplete | Search robot vibration-source separation, terrain-contact excitation, structural/actuator fault diagnosis and sensor-fault attribution; compare physics and signal-processing baselines. |
| H01 | Privacy-preserving ToF occupancy sensing: [Jeong & Park 2025](https://doi.org/10.4218/etrij.2025-0022); non-intrusive occupancy modelling [2024](https://doi.org/10.1016/j.buildenv.2024.111382) | High | Explicit residential threat model, identity/linkability leakage tests and privacy–utility frontier; “no face recognition” alone is insufficient. |
| H02 | Sensor-fault-aware multimodal home hazard detection and evidence assessment. Cited social-navigation studies are legacy-scope context, not direct collision evidence. | HOLD / search incomplete | Search home hazard sensing, multimodal sensor fault diagnosis, evidence fusion and UNKNOWN/abstention; define hazard-specific response and false-safe/false-alarm metrics. |
| N01 | Smart-luggage handling-event recognition, IMU/contact sensing, event-boundary reconstruction and impact-exposure estimation are relevant established areas; dedicated claim-level search remains incomplete. | HOLD / search incomplete | Compare event recognition and temporal segmentation under payload, orientation and contact-surface shifts; quantify boundary uncertainty and distinguish impact exposure from physical damage. |
| N02 | Thermal observers/RC models, residual-based cooling-fault diagnosis, fan/airflow degradation and energy-aware thermal control are relevant adjacent areas; claim-level collision search remains incomplete. | HOLD / search incomplete | Test residual construction and fault identifiability under ambient/workload changes; compare calibrated thermal-model and rule-based baselines; quantify thermal/energy trade-offs in a declared luggage envelope. |
| V01 | Multimodal driving hazard prediction [IEEE T-IV 2025](https://doi.org/10.1109/TIV.2024.3417353); video crash/near-crash prediction [2024](https://doi.org/10.1016/j.trc.2024.104794) | Very high | Define measurable world-state variables, forecast horizon and sensor evidence; compare with event/trajectory baselines. |
| V02 | UQ/calibration/OOD review [2024](https://doi.org/10.3390/e26080634); conformal prediction and abstention [IEEE COINS 2025](https://ieeexplore.ieee.org/abstract/document/11125785) | Very high | Abstention/conformal prediction alone is not novel; test warning-level evidence sufficiency with counterfactual challenge cases and false-alert/recall trade-offs. |
| M01 | Roadway flood depth from surveillance images [2026](https://doi.org/10.1016/j.rsase.2025.101827); roadway depth estimation [2024](https://doi.org/10.1117/12.3028126); multimodal flood mapping [2024](https://doi.org/10.1007/s43762-024-00123-3) | Very high | Narrow to rider-view/local road-reference metric depth with calibrated uncertainty; distinguish from water-level classes and car-scale normalization. |
| M02 | Grey-box learning-based motorcycle NMPC [2024](https://doi.org/10.1016/j.conengprac.2023.105837); motorcycle digital twin [2024](https://doi.org/10.1016/j.trc.2024.104569); NMPC riding simulation [2024](https://doi.org/10.1299/mej.24-00297) | Very high | Hybrid modelling/learned MPC is not new; specify action-conditioned target, physics residual, OOD envelope and independent measured validation. |

Risk is overlap observed in this targeted scan, not a judgement that a topic is unpublishable.

## Closest-work notes and candidate contribution

### C01 — Automatic Coconut Appearance-Stage Classification
Coconut maturity classification has been published using deep learning and acoustic signals: [Mandava et al.](https://doi.org/10.1016/j.matpr.2023.09.071), [IJACSA 2024](https://doi.org/10.14569/IJACSA.2024.0151175), [Sattar 2024](https://doi.org/10.3390/IOCAG2023-16880). Candidate gap: reproducible four-class *visual appearance descriptors* with synthetic scenes, deterministic labels, illumination/view/occlusion robustness and abstention. Do not claim biological maturity or harvest readiness without independent biological measurements.

### C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization
Multi-view RGB-D fruit localization and depth-aware robotic harvesting exist: [Hu et al.](https://doi.org/10.1016/j.compag.2025.111221), [Hossain et al.](https://doi.org/10.3390/robotics15020047). Candidate gap: calibrated uncertainty propagation from detection, depth and camera extrinsics to 3D target pose and reachability, checked against an independent geometric reference.

### S01 — Terrain Perception and Uncertainty-Aware Traversability
Direct prior work includes real-world legged navigation [IEEE TRO](https://doi.org/10.1109/TRO.2025.3645885), policy-dependent traversability [IEEE TASE](https://doi.org/10.1109/TASE.2026.3696520), support-terrain mapping [Xie et al.](https://doi.org/10.1109/LRA.2024.3486211), and synthetic traversability [Vecchio et al.](https://doi.org/10.1007/s10514-024-10158-4). Generic traversability is not a defensible novelty claim. Only a narrowly defined, independently calibrated false-safe risk under sensor degradation/unseen terrain may remain.

### S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies
The earlier fall-prediction and recovery references concern a superseded scope and are not direct evidence for canonical S02. The current collision search must focus on source separation of terrain/contact excitation from robot/system anomalies, including actuator/structural faults, sensor faults, synchronized dynamics and physics-guided signal decomposition. Candidate experiments should independently vary terrain excitation and robot faults, then measure attribution accuracy, false alarms, UNKNOWN coverage and robustness. Novelty remains HOLD until closest-work and patent-family checks are completed.

### H01 — Privacy-Preserving, Identity-Free Perception
ToF-based privacy-preserving, labeling-free occupancy counting already exists [Jeong & Park](https://doi.org/10.4218/etrij.2025-0022); non-intrusive environmental occupancy modelling [2024](https://doi.org/10.1016/j.buildenv.2024.111382) and a privacy-preserving building framework [2026](https://doi.org/10.1016/j.enbuild.2026.117817) are also relevant. Candidate gap: a formal shared-residential threat model with identity/linkability leakage tests and a measured privacy–utility frontier.

### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment
The earlier social-navigation references concern a superseded scope and are not direct evidence for canonical H02. The current collision search must focus on multimodal home hazard sensing, hazard-specific sensor response, sensor-fault diagnosis, contradictory evidence and explicit UNKNOWN states. Candidate experiments should independently inject hazard events and sensor faults, then measure false-safe and false-alarm rates, risk–coverage and latency. Novelty remains HOLD pending claim-level review.

### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data
The canonical N01 question concerns reconstructing luggage handling events from time-aligned inertial/contact telemetry. Relevant prior-art families include smart-luggage event recognition, inertial activity/event classification, contact/impact sensing and temporal event-boundary estimation. The earlier wheel-slip references are legacy-scope material only and do not establish the current N01 collision landscape. Candidate tests vary payload, orientation, contact surface and event sequence; report event-boundary uncertainty and keep impact exposure distinct from damage diagnosis. Novelty remains HOLD pending a dedicated literature and patent search.

### N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage
Relevant prior-art families include lumped/RC thermal observers, residual-based fault diagnosis, fan/airflow degradation monitoring, workload- and ambient-conditioned cooling control, and energy-aware fan/load scheduling. The old wheel–terrain citations are not relevant evidence for current N02 and are retained only as historical search context. Candidate tests should vary ambient conditions, workloads, cooling faults and temperature-sensor faults independently; compare a transient healthy thermal reference with calibrated thermal-model and rule-based baselines; report detection delay, false alarms, thermal constraint violations and energy use. Novelty remains HOLD pending claim-level literature and patent review.

### V01 — Temporal Road-Hazard World Modeling
Multimodal hazard prediction [IEEE T-IV](https://doi.org/10.1109/TIV.2024.3417353), video crash/near-crash prediction [Shi & Guo](https://doi.org/10.1016/j.trc.2024.104794) and multimodal driving risk assessment [Bai et al.](https://doi.org/10.1016/j.tre.2024.103678) overlap strongly. Candidate gap: physics/deterministic measurable temporal world-state targets, not human-written hazard narratives, with uncertainty propagated across time/modalities.

### V02 — ECHO-Safe Evidence-Conditioned Warning
UQ/calibration/OOD are reviewed for autonomous-driving perception [Araújo et al.](https://doi.org/10.3390/e26080634); conformal prediction/abstention [IEEE COINS 2025](https://ieeexplore.ieee.org/abstract/document/11125785), calibrated safety prediction [Mao et al.](https://proceedings.mlr.press/v242/mao24c.html) and latent safety filters [Seo et al.](https://proceedings.mlr.press/v305/seo25a.html) are close. Candidate gap: a warning-level evidence-sufficiency protocol challenged with sensor disagreement, missing/stale evidence and plausible-but-unsupported cues. Novelty must be in the operational evidence contract and validated warning trade-off, not UQ alone.

### M01 — Rider-View Flood-Depth Estimation
Camera-based roadway flood-depth estimation exists [2026 study](https://doi.org/10.1016/j.rsase.2025.101827), [Ampofo et al.](https://doi.org/10.1117/12.3028126), and multimodal flood mapping [Akinboyewa et al.](https://doi.org/10.1007/s43762-024-00123-3). Candidate gap: rider-view, local road-reference metric depth and calibrated uncertainty. Perception must not imply safe passage by itself.

### M02 — Action-Conditioned Hybrid Two-Wheeler World Models
Grey-box GP learning-based motorcycle NMPC [2024](https://doi.org/10.1016/j.conengprac.2023.105837), motorcycle digital twin [Smeets et al.](https://doi.org/10.1016/j.trc.2024.104569), and motorcycle NMPC simulation [Hatakeyama et al.](https://doi.org/10.1299/mej.24-00297) already exist. Candidate gap: a precisely defined action-conditioned prediction target with physics residual, multi-horizon error and OOD envelope, compared against physics-only and learned-only models.

## Topic de-collision controls

- C01 = observable appearance; C02 = 3D pose/reachability.
- S01 = robot-conditioned terrain traversability; S02 = terrain-vibration versus robot-anomaly attribution.
- N01 = luggage handling-event reconstruction; N02 = thermal-model-residual cooling-degradation detection and energy-aware control. N01 and N02 use distinct sensors, ground truth and research questions.
- V01 = hazard/world-state forecasting; V02 = evidence sufficiency for issuing a warning.
- M01 = local flood depth relative to road geometry; V01 = general road-hazard evolution.
- H01 = privacy and identity leakage; H02 = safe-hold/navigation decision.

## Systematic-review work still required

1. Search accessible scholarly databases (Scopus/Web of Science only if institutional access exists; otherwise OpenAlex, Crossref, PubMed where relevant, IEEE Xplore, ACM DL and publisher indexes). Record actual coverage; do not imply unavailable databases were searched.
2. Preserve exact queries, database, search date and result counts.
3. Define inclusion/exclusion rules and a reason-coded exclusion log.
4. Screen title/abstract then full text; do not summarize only from abstracts as if full text were reviewed.
5. Extract DOI, venue, task, sensors, data/ground truth, methods, baselines, metrics, validation domain, limitations and rights notes.
6. Snowball references and citing papers.
7. Compare at least 5–10 closest works per topic claim-by-claim.
8. Use PRISMA 2020 only if the review design qualifies and flow counts/screening records exist.

## Immediate priorities

1. Expand H01, H02 and V02 searches and full-text checks.
2. Reframe C01 as observable appearance, not biological maturity.
3. Separate S01/S02 and N01/N02 by non-overlapping targets and independent references.
4. Keep V01/M01/M02 on novelty HOLD until closest-work comparisons are expanded.
5. Choose a first manuscript only after data rights, ground truth and experiment feasibility are known.

## Status

| Item | Status |
|---|---|
| Initial targeted scan | IMPLEMENTED |
| Collision register for 12 topics | IMPLEMENTED |
| DOI/publisher links | DOCUMENTED; verify version-of-record metadata |
| Full-text appraisal of all closest work | NOT YET DONE |
| Exhaustive systematic search / PRISMA flow | NOT YET DONE |
| Formal novelty established | NO |
| Dataset rights/provenance clearance | NOT ESTABLISHED HERE |
| Training / empirical experiments | NOT RUN |
| Journal quartile, scope and fees | NOT CHECKED |
| Q1 acceptance | NOT GUARANTEED |

No results, sample counts, performance values or scientific validation are claimed.


## Canonical topic registry correction — 18 December 2026

**Superseded historical note:** this 18 December correction referred to an older registry snapshot and is superseded by the binding 20 December canonical-scope correction in Section 14 below. The 19 December registry on the current security branch is the sole authority for IDs, product ownership, titles and scopes.

In particular, the earlier N01/N02 wheel–terrain discussion in this initial scan is **deprecated for the current AI NOMAD topic IDs**. It must not be cited as the current N01/N02 research definition or used to define their datasets, ground truth, experiments or manuscript claims. Current AI NOMAD topics are N01 luggage handling-event reconstruction and N02 thermal-model-residual cooling-degradation detection and energy-aware control. The wheel–terrain literature may remain background literature only if a separately approved topic later adopts that scope.

Use the canonical titles below in all new material. Any older title in this document is a search shorthand, not a replacement for the canonical title.

| ID | Canonical working title |
|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

This correction changes taxonomy alignment only. It does not establish novelty, rights clearance, completed experiments, validation or Q1 acceptance.


## 14. Binding canonical-scope correction — 2026-12-20

This audit's earlier N01/N02 wheel-terrain collision analysis is **deprecated and must not be used as the current AI NOMAD topic definition or novelty assessment**. The canonical registry dated 2026-12-19 is the sole naming/scope authority:

| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | AI NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | AI NOMAD | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

### Correct AI NOMAD novelty status
- **N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data:** prior-art screening must focus on luggage handling-event recognition/reconstruction, inertial and contact sensing, event-boundary uncertainty, payload/orientation/contact-surface variation and multimodal fault handling. Earlier wheel-slip citations are not evidence for N01.
- **N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage:** prior-art screening must focus on thermal observers/RC models, residual-based cooling-fault diagnosis, fan/airflow degradation, workload/ambient-conditioned diagnosis and energy-aware thermal control. The previous traversability/mobility-failure entry is invalid for current N02.

**N01 and N02 remain Novelty HOLD.** This correction is a scope repair, not a completed systematic literature review, claim-level patent search or novelty clearance. Existing N02 wheel-terrain citations and claims must be treated as deprecated historical content, not current supporting evidence. The same canonical registry governs S02, H02 and V02; legacy balance-loss, human-aware navigation and “ECHO-Safe” labels are not active scopes.
