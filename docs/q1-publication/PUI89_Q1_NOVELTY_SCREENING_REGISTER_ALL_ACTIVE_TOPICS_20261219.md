# PUI89 Q1 Novelty Screening Register — All Active Topics

**Date:** 2026-12-19  
**Purpose:** Parallel, topic-by-topic novelty screening and Q1 evidence planning.  
**Status:** PRELIMINARY DESK SCREEN; NOT A SYSTEMATIC REVIEW; NO TOPIC HAS NOVELTY PASS.

## 1. Scope control

This register follows the Canonical 12-Topic Registry dated 19 December 2026. It covers 12 proposed research topics across six products. AI NOMAD includes N01 and proposed N02; N02 uses the thermal-model-residual cooling-degradation and energy-aware-control scope. N02 is included in screening but remains Novelty HOLD / NOT CLEARED.

Working IDs and scopes from the active Q1 protocols:
- C01 — observable coconut appearance-group classification (not biological maturity or harvest readiness).
- C02 — occlusion-aware 3D coconut target localization / range estimation.
- S01 — robot-conditioned terrain traversability with uncertainty.
- S02 — physics-guided separation of terrain-induced vibration and robot anomalies.
- H01 — privacy-preserving identity-free occupancy estimation.
- H02 — sensor-fault-aware multimodal home hazard detection and evidence assessment.
- N01 — luggage handling-event reconstruction from multimodal sensor data.
- N02 — thermal-model-residual detection of cooling degradation and energy-aware control in mobile edge-AI luggage (PROPOSED; Novelty HOLD).
- V01 — adverse-condition road and water-hazard perception.
- V02 — asynchronous multimodal vehicle-risk estimation with fault-aware abstention.
- M01 — rider-view floodwater depth / two-wheel mobility hazard assessment.
- M02 — physics-guided two-wheel stability anomaly detection under sensor faults.

**Naming gate:** these are short working scopes, not a replacement canonical title registry. Where a title differs from the founder's latest approved registry, reconcile before manuscript submission.

## 2. Novelty decision vocabulary

- **HOLD:** a relevant collision or unresolved search gap exists; no defensible novelty claim yet.
- **NARROW:** the broad task is established; a specific, falsifiable contribution may remain after claim-level comparison.
- **REJECT:** no sufficiently distinct contribution remains after a documented comprehensive comparison.
- **PASS:** only after claim-level review of relevant peer-reviewed literature, patents and families, datasets, baselines and negative evidence. A web search or abstract scan cannot grant PASS.

## 3. Preliminary collision register

| ID | Closest-work collision / established field | Initial decision | Required narrowing before any PASS |
|---|---|---|---|
| C01 | Coconut visual sorting, coconut quality classification, maturity/appearance classification and generic colour/texture classifiers already exist. | HOLD | Four objective observable appearance groups; synthetic-to-real shift; group consistency across views/sequences; uncertainty/UNKNOWN boundary. Explicitly exclude maturity, internal quality and harvest-readiness claims. |
| C02 | Orchard RGB-D detection, fruit localization, point-cloud reconstruction, multi-view triangulation and 3D picking-point localization are established. | HOLD | Quantified uncertainty under partial occlusion and camera-pose/calibration perturbation; separate visible-surface localization from fully occluded unknown targets; geometry-only and RGB-D baselines. |
| S01 | Quadruped traversability maps, policy-conditioned traversability, terrain probing and uncertainty-aware navigation are active research areas. | HOLD | Robot configuration and gait-conditioned physical constraints; independent terrain-property factors; calibrated abstention under sensor degradation; avoid generic terrain classification. |
| S02 | Terrain-induced vibration attribution versus robot/system anomaly detection; earlier fall-prediction references do not directly establish this canonical scope. | HOLD | Independently vary terrain excitation, contact dynamics and robot faults; compare vibration-source baselines; quantify attribution error, false alarms, UNKNOWN coverage and sensor-fault robustness. |
| H01 | Device-free occupancy sensing using Wi-Fi, BLE, depth and privacy-preserving sensing already exists. | HOLD | Define a strict identity-free output/storage threat model; test privacy leakage and utility jointly; avoid claiming occupancy sensing itself is novel. |
| H02 | Multimodal home hazard detection under sensor faults and contradictory evidence; earlier social-navigation references are not direct evidence for this canonical scope. | HOLD | Define hazard-specific sensor response and fault models; distinguish supported hazard, supported no-hazard and UNKNOWN; measure false-safe rate, false-alarm rate, risk–coverage and decision latency. |
| N01 | Smart-luggage tracking, IMU activity recognition, baggage handling detection and multimodal event classification are established. | HOLD | Cross-handling-domain generalization; event-boundary uncertainty; impact exposure vs damage; energy-constrained sensing and explicit UNKNOWN when sensor evidence conflicts. |
| N02 | Thermal observers/RC models, residual-based fault diagnosis, fan/airflow monitoring, workload-aware cooling and energy-aware fan/load control are established adjacent areas. | HOLD | Demonstrate a defensible distinction in residual construction, fault identifiability, uncertainty, energy/thermal trade-off and declared portable-luggage envelope; compare against calibrated thermal-model and rule-based baselines. |
| V01 | Adverse-weather road perception, water/flood detection, road-surface segmentation and vehicle hazard perception are established. | HOLD | Vehicle-centric depth/extent uncertainty for water hazards under optical degradation; calibration and range-aware false-safe analysis; separate road-water detection from generic segmentation. |
| V02 | Asynchronous sensor fusion, fault diagnosis, uncertainty-aware risk estimation and abstaining safety systems are established. | HOLD | Event-time rather than arrival-time fusion; fault isolation vs missingness; risk calibration under asynchronous dropout; explicit stale-data abstention and bounded recovery. |
| M01 | Monocular water-depth estimation, flood perception and road-water hazard detection exist. | HOLD | Rider-view geometry, camera pitch/mount variation, water-surface ambiguity and two-wheel-specific hazard decision boundary; independent scale reference; no unsupported depth claims. |
| M02 | Motorcycle/vehicle IMU anomaly detection, stability estimation, fault diagnosis and physics-informed dynamics models exist. | HOLD | Two-wheel lean/yaw/roll dynamics, road excitation vs vehicle fault attribution, sensor-fault injection, physically grounded event labels and false-alert/lead-time analysis. |

## 4. Minimum claim-level review required for each topic

For every candidate contribution:
1. Break the proposed contribution into atomic claims (problem, assumptions, method, labels, model, deployment constraint, evaluation).
2. Search peer-reviewed papers, preprints, theses, standards, datasets and patents in multiple terminology variants.
3. Search patent claims and patent families—not titles alone. Record publication/grant number, priority date, applicant, independent claim text, family members, legal status and jurisdiction. Do not infer legal freedom to operate from novelty screening.
4. Compare against the closest three to ten works in a feature-by-feature matrix. Include negative and contradictory evidence.
5. Check benchmark/dataset duplication and whether the proposed result is merely a known method on a new product label.
6. State what is technically different, why the difference matters, and which experiment can falsify the claimed benefit.
7. Record exact search strings, databases, search date, inclusion/exclusion criteria, full-text availability and reviewer decisions.

## 5. Cross-topic Q1 gates

- **G1 Novelty:** claim-level literature and patent-family comparison; no unresolved fatal collision.
- **G2 Rights/ethics:** lawful commercial and AI-training rights, privacy, provenance, ethics and permitted publication.
- **G3 Ground truth:** permitted direct sensor measurements, calibrated geometry, deterministic rules, physics constraints or traceable metadata only. No human annotation, manual correction or pseudo-labels. Unknown = UNKNOWN.
- **G4 Protocol:** predeclared hypotheses, primary endpoint, baselines, grouped splits, sample-size/precision rationale and statistical plan.
- **G5 Implementation:** pinned code/data/model/runtime, unit tests and independent reproducibility.
- **G6 Experiments:** baselines, proposed method, ablations, OOD/fault robustness, resource use and failure analysis.
- **G7 Statistics:** effect sizes, confidence intervals, paired/grouped analysis and multiplicity control.
- **G8 Claims:** claim-to-evidence matrix; synthetic, simulated and physical results separated.
- **G9 Independent review:** methodological review and contribution/conflict declarations.
- **G10 Journal fit:** current journal scope and Q1 category/year verified from authoritative source before submission.
- **G11 Submission:** complete manuscript, data/code statements, ethics, references, supplement and checklist.

## 6. Current decision

All 12 active Q1 topics: **NOVELTY HOLD / NOT CLEARED**. This is not a finding that all topics are non-novel; it means no topic has passed the required claim-level screen. Prioritize the next search by potential differentiating evidence, not by optimistic wording. Submit each paper independently only after its own gates pass.

## 7. Next batch

- Batch A: complete claim-level search and patent-family matrix for C01, C02, S01, S02.
- Batch B: H01, H02, N01, N02.
- Batch C: V01, V02, M01, M02.
- For each batch, record query strings, sources, collision analysis, novelty decision and remaining unknowns.
