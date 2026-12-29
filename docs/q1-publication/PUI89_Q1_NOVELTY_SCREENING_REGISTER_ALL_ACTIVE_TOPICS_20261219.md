# PUI89 Q1 Novelty Screening Register — Canonical 12 Topics

**Date:** 21 December 2026  
**Authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md` (Version 1.2).  
**Status:** PRELIMINARY DESK SCREEN; NOT A SYSTEMATIC REVIEW; NO TOPIC HAS NOVELTY PASS.  
**Scope:** Exactly 12 active topics across six products. Canonical titles and boundaries below reproduce the registry; this file must not redefine them.

## 1. Canonical scope and preliminary decision

| ID | Product | Canonical working title | Preliminary decision | Main collision / unresolved question |
|---|---|---|---|---|
| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations | HOLD | Coconut visual sorting and quality/appearance classification exist. Must prove the four operational appearance groups, view/sequence consistency and UNKNOWN boundary are technically distinct; do not imply maturity or harvest readiness. |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | HOLD | Coconut cluster detection under occlusion and orchard 3D localization exist. Need claim-level distinction for visible-target 3D geometry, calibrated uncertainty and partial/full unobservability; not picking-point safety. |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | HOLD | Quadruped terrain mapping, state estimation and traversability are established. Need a specific robot/gait-conditioned estimand, physical constraints and calibrated abstention contribution. |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | HOLD | Proprioceptive terrain sensing, slip detection, gait instability and fault diagnosis overlap. Need source attribution separating terrain excitation from robot faults, with simulator-state GT and falsifiable lead-time/false-alarm trade-off. |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation | HOLD | Device-free Wi-Fi CSI occupancy detection is patented and widely studied. Occupancy classification alone is not novel; define and test identity-leakage threat model jointly with occupancy utility and cross-session non-linkability. |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | HOLD | Home hazard alarms, sensor fusion and fault detection are established. Need a distinct evidence contract for hazard / no-hazard / insufficient evidence under contradictory, stale and failed sensors; no certified detector claim. |
| N01 | AI-Mobile-Assistant-Robot | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | HOLD | Baggage/luggage monitoring, IMU event classification and baggage-system fault diagnosis exist. Need distinguish personal-luggage handling-event reconstruction from conveyor/equipment fault diagnosis; impact exposure is not damage. |
| N02 | AI-Mobile-Assistant-Robot | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | HOLD — PROPOSED | Thermal observers, residual fault detection, fan monitoring and energy-aware cooling are adjacent. Must demonstrate a defensible portable-luggage envelope and fault-identifiability/energy trade-off. N02 remains proposed; no implementation or physical result is implied. |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | HOLD | Road/water perception and adverse-weather hazard detection exist. Need calibrated vehicle-centric water geometry and range-aware false-safe analysis under optical degradation. |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | HOLD | Asynchronous fusion, sensor fault diagnosis and risk estimation exist. Need event-time fusion plus calibrated stale/conflicting-data abstention and risk–coverage evidence beyond generic fusion. |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | HOLD | Floodwater depth estimation and road-water perception exist. Need rider-view geometry, mount/pitch variation, independent scale reference and two-wheel-specific hazard boundary. |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | HOLD | Motorcycle stability estimation, IMU anomaly detection and vehicle fault diagnosis exist. Need two-wheel lean/yaw/roll dynamics and separation of road excitation from sensor/vehicle faults under a declared envelope. |

**Decision meaning:** HOLD means unresolved collision or incomplete search—not proof of non-novelty and not rejection. N02 remains PROPOSED / DOCUMENTED and HOLD.

## 2. Corrected scope authority

The Canonical Registry controls ID, owner, title, scope, automatic ground truth and exclusions. In particular:
- S02 is terrain-induced vibration versus robot/system anomaly source separation; do not substitute the superseded “balance-loss prediction and recovery-state assessment” scope.
- H02 is sensor-fault-aware multimodal home hazard detection and evidence assessment; do not substitute the superseded “human-aware indoor navigation / safe-hold” scope.
- N02 is the thermal-model-residual cooling-degradation and energy-aware control topic in the registry, not structural fatigue.
- All other IDs and titles must match the registry verbatim.
- The historical 16 December protocol is superseded by Canonical Protocols v1.1 and must not be used as an authority.

## 3. Initial collision evidence (retrieval leads; not exhaustive)

| Topic(s) | Retrieved lead | What it establishes | What it does not establish |
|---|---|---|---|
| C01 | AI-Driven Coconut Quality Assessment Using GLCM and SVM for Automated Sorting (IEEE, 2024), https://ieeexplore.ieee.org/document/10701239 | Coconut image-based quality/sorting classification is already published. | Does not test PUI89's four appearance-only groups or establish identity-independent group consistency. |
| C02 | Detection of multi-class coconut clusters for robotic picking under occlusion (2025), https://www.sciopen.com/article/10.25165/j.ijabe.20251801.9031; Detection of Coconut Clusters Based on Occlusion Condition (Foods, 2022), https://doi.org/10.3390/foods11233903 | Coconut cluster detection and occlusion categories are established; the 2022 study manually annotated images. | Does not by itself settle 3D geometric reconstruction under calibrated uncertainty. |
| S01 | State estimation and traversability map construction on soft uneven terrain (Journal of Field Robotics, 2023), https://doi.org/10.1002/rob.22175 | Quadruped traversability maps using IMU, laser, camera and leg odometry with simulation and experiments are established. | Does not decide the exact PUI89 robot-conditioned uncertainty contribution. |
| S02 | On Slip Detection for Quadruped Robots (Sensors, 2022), https://doi.org/10.3390/s22082967 | Proprioceptive terrain awareness and multi-leg slip detection are established. | Does not establish or refute terrain-excitation versus robot-anomaly source attribution. |
| H01 | US12044789B2, Systems and methods for occupancy detection using WiFi sensing technologies, https://patents.google.com/patent/US12044789B2/en | Device-free Wi-Fi CSI occupancy detection is disclosed in a patent. | Does not resolve the precise privacy threat model or all patent-family claims/jurisdictions. |
| N01 | CN120597025A, airport luggage transmission system fault diagnosis using machine learning, https://patents.google.com/patent/CN120597025A/en | Sensor-based baggage conveyor/equipment fault diagnosis is disclosed. | Conveyor equipment diagnosis is not automatically equivalent to personal luggage handling-event reconstruction. |
| V02 | US20220315052A1, continuous safety adaptation for vehicle hazard/risk analysis, https://patents.google.com/patent/US20220315052A1/en; CN119099640B, vehicle safety hazard warning based on multisensor fusion, https://eureka.patsnap.com/patent/CN119099640B | Multisensor perception-quality/risk assessment and time/spatial alignment are patent search leads. | Does not resolve event-time fusion with explicit abstention under stale/conflicting evidence. |

No adequate claim-level source set was retrieved in this initial pass for H02, N02, V01, M01 or M02. This is a search gap, not a clean field or novelty evidence.

## 4. Required claim-level review procedure

For each topic, freeze a versioned contribution statement and split it into atomic limitations: target state, operating context, input signals, temporal/spatial relationships, GT source, inference/decision logic, uncertainty/abstention, constraints and claimed technical effect.

Search non-patent literature and patent records independently using synonyms, older terminology, functional descriptions and relevant CPC/IPC classes. Record exact query, database, date, result count, export, screening reasons and source URL. For patents:
1. preserve publication number, jurisdiction, priority/filing/publication dates and legal status;
2. consolidate family members without discarding the individual documents;
3. inspect independent and dependent claims separately, plus description and figures;
4. map each proposed limitation to exact claim text/paragraph/figure as express, inherent, partial, absent or uncertain;
5. compare the closest references feature-by-feature; distinguish single-reference novelty from multi-reference inventive-step concerns;
6. record negative evidence and unresolved family/legal-status questions.

Similarity scores, titles and abstracts are retrieval aids only. They cannot produce PASS. Novelty screening is not a legal patentability opinion or freedom-to-operate analysis.

## 5. Gate outcomes and next batch

- G1 Novelty: HOLD for all 12; no claim-level PASS.
- G2 Rights/ethics: PENDING for any external dataset not yet verified at file level.
- G3 Ground truth: methods are documented; execution and correctness remain unverified.
- G4–G11: not cleared; require predeclared protocol, implementation, experiments, statistics, claims, independent review, journal fit and submission evidence.

Next search batches: C01/C02/S01/S02; H01/H02/N01/N02; V01/V02/M01/M02. Each batch must produce a query log and claim chart, not only a bibliography.

## 6. Current decision

**All 12: NOVELTY HOLD / NOT CLEARED.** This register is now aligned to the canonical topic IDs, titles and scope boundaries. The evidence listed above is a preliminary collision sample only. No topic is rejected or approved for training on the basis of this document.
