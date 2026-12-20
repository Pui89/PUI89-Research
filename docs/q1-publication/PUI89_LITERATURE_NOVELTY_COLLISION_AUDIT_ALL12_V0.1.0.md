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
| S02 | Quadruped fall prediction/control/recovery: [Sun et al. 2024](https://doi.org/10.1016/j.isatra.2024.05.039); [field fall-state prediction 2025](https://doi.org/10.6041/j.issn.1000-1298.2025.02.017) | Very high | Separate pre-fall forecast from post-fall recovery; define calibrated time-to-balance-loss under specified disturbances. |
| H01 | Privacy-preserving ToF occupancy sensing: [Jeong & Park 2025](https://doi.org/10.4218/etrij.2025-0022); non-intrusive occupancy modelling [2024](https://doi.org/10.1016/j.buildenv.2024.111382) | High | Explicit residential threat model, identity/linkability leakage tests and privacy–utility frontier; “no face recognition” alone is insufficient. |
| H02 | Uncertainty-aware social navigation [2026](https://doi.org/10.1016/j.neucom.2026.132702); human-aware navigation [2025](https://doi.org/10.1109/TCSS.2025.3627386) | High | Evidence-gated safe-hold when evidence is insufficient; measure false-safe-go, unnecessary-hold rate and latency. |
| N01 (deprecated legacy scope) | Outdoor IMU+encoder slip estimation [Nourizadeh et al. 2023](https://doi.org/10.1002/rob.22141); learned slip estimation/control [2024](https://doi.org/10.1016/j.isatra.2024.02.008) | Very high | Slip estimation itself is not novel; test transfer under payload, wheel and surface shifts with independent physics/sensor reference. |
| N02 (deprecated legacy scope) | Slip-dependent traversability [2024](https://doi.org/10.3389/frobt.2024.1320261); robot-dependent multimodal traversability [ICRA 2024](https://doi.org/10.1109/ICRA57147.2024.10609988) | High | Define physical route-segment mobility failure and prove incremental value beyond N01, geometry and robot-dependent baselines. |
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

### S02 — Balance-Loss Prediction and Recovery-State Assessment
Fall prediction/control/recovery has direct prior work [Sun et al.](https://doi.org/10.1016/j.isatra.2024.05.039), and field fall-state prediction exists [2025 study](https://doi.org/10.6041/j.issn.1000-1298.2025.02.017); dynamic RL recovery is also reported [PubMed record](https://pubmed.ncbi.nlm.nih.gov/38667204/). Candidate gap: calibrated time-to-balance-loss under specified disturbances, separated from post-fall recovery, with lead-time/false-alarm curves.

### H01 — Privacy-Preserving, Identity-Free Perception
ToF-based privacy-preserving, labeling-free occupancy counting already exists [Jeong & Park](https://doi.org/10.4218/etrij.2025-0022); non-intrusive environmental occupancy modelling [2024](https://doi.org/10.1016/j.buildenv.2024.111382) and a privacy-preserving building framework [2026](https://doi.org/10.1016/j.enbuild.2026.117817) are also relevant. Candidate gap: a formal shared-residential threat model with identity/linkability leakage tests and a measured privacy–utility frontier.

### H02 — Human-Aware Indoor Navigation and Safe-Hold
Uncertainty-aware social navigation [2026](https://doi.org/10.1016/j.neucom.2026.132702), human-aware comfort-space navigation [2025](https://doi.org/10.1109/TCSS.2025.3627386) and safe/social multi-agent navigation [2022](https://doi.org/10.1016/j.robot.2021.103979) are prior work. Candidate gap: a decision-level safe-hold gate that blocks movement when evidence is insufficient, evaluated with false-safe-go, hold coverage and latency.

### N01 — DEPRECATED LEGACY SCOPE: Adaptive Wheel–Terrain Interaction
In-situ outdoor slip estimation using IMU and encoder is established [Nourizadeh et al.](https://doi.org/10.1002/rob.22141); learning-based slip estimation/control [Korayem et al.](https://doi.org/10.1016/j.isatra.2024.02.008) and slip-dependent traversability [Sakayori & Ishigami](https://doi.org/10.3389/frobt.2024.1320261) exist. Candidate gap: transfer across payload, tyre/wheel condition and surface shifts, with independent reference and calibrated uncertainty.

### N02 — DEPRECATED LEGACY SCOPE: Traversability and Mobility-Failure Prediction
Slip-dependent traversability [2024](https://doi.org/10.3389/frobt.2024.1320261), robot-dependent multimodal traversability [ICRA 2024](https://doi.org/10.1109/ICRA57147.2024.10609988) and quadruped trafficability anticipation [2024/25](https://doi.org/10.1002/rob.22292) are relevant. Candidate gap: physical route-segment failure probability for a compact four-wheel platform, with demonstrated incremental value beyond N01 slip and geometry.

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
- S01 = terrain/gait traversability; S02 = balance-loss and recovery state.
- N01 = continuous wheel slip/traction; N02 = route-segment mobility failure. N02 must show incremental value beyond N01.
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

**Naming authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` on branch `feat/master-gap-execution-control-20261216`. The registry, not legacy headings or older protocol drafts, controls all topic IDs, product ownership and working titles. This audit's earlier topic labels are descriptive/legacy labels only and must not override that registry.

In particular, the earlier N01/N02 wheel–terrain discussion in this initial scan is **deprecated for the current AI NOMAD topic IDs**. It must not be cited as the current N01/N02 research definition or used to define their datasets, ground truth, experiments or manuscript claims. Current AI NOMAD topics are N01 luggage handling-event reconstruction and N02 privacy-preserving travel-environment perception. The wheel–terrain literature may remain background literature only if a separately approved topic later adopts that scope.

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
| N02 | Privacy-Preserving Context-Aware Travel Environment Perception |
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
