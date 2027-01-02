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
| N01 | AI NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | HOLD | Baggage/luggage monitoring, IMU event classification and baggage-system fault diagnosis exist. Need distinguish personal-luggage handling-event reconstruction from conveyor/equipment fault diagnosis; impact exposure is not damage. |
| N02 | AI NOMAD | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | HOLD — PROPOSED | Thermal observers, residual fault detection, fan monitoring and energy-aware cooling are adjacent. Must demonstrate a defensible portable-luggage envelope and fault-identifiability/energy trade-off. N02 remains proposed; no implementation or physical result is implied. |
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


## 7. Claim-level patent collision batch — H02, N02, V01, M01, M02 (23 December 2026)

This is a targeted claim-text inspection of five previously under-sourced topics. It is not a complete patent-family search, legal opinion, freedom-to-operate analysis or novelty clearance. Publication/status data below are the current Google Patents/Patsnap display and must be independently checked in the relevant patent offices before any legal conclusion.

| Topic | Patent and inspected claim text | Limitation overlap with current PUI89 scope | Preliminary disposition |
|---|---|---|---|
| H02 | US20230306800A1 / granted US12345536B2, *Smart home sensor malfunction detection*. Published independent claim 21 receives smart-home sensor signals, derives a proper-operation range from prior time frames, detects malfunction when signals leave that range and triggers an action/alert. WO2023064602A1 independent claim 1 covers electrical-circuit consumption monitoring, event determination and control-signal mitigation; its description also discusses residential sensor fusion. | Smart-home sensor-fault detection and fault/event response are already claimed. The WO disclosure is broader home energy/fault mitigation, not the full PUI89 three-state hazard-evidence contract. | HIGH collision. Narrow any contribution to independently defined hazard/no-hazard/UNKNOWN evidence under cross-modal contradiction, injected sensor faults and calibrated abstention; prove the distinction against sensor-range and threshold/fusion baselines. HOLD. |
| N02 | CN116480535A / CN116480535B, *Method and system for detecting temperature faults of fan components, and wind turbine*. Independent claim 1 predicts component temperature through two data/history paths, combines predictions, computes a residual against actual temperature and declares a temperature fault above threshold. Claim 2 specifies a physics-based equivalent thermal-path model. The page reports grant/publication of B version in 2025 and active status (status display is not a legal opinion). | This is a close technical collision with thermal-model residual-based cooling degradation detection. A thermal-network model plus residual threshold alone is not a defensible novelty claim. | VERY HIGH collision. Any retained N02 must show a specific, measurable advance beyond the two-path thermal predictor/residual method, such as portable-luggage workload/ambient transients, fan/airflow degradation identifiability, edge-compute energy–thermal constrained control, and independently grounded fault injections. If no defensible contribution survives claim charts, reject/redesign N02 rather than preserve it for topic count. HOLD. |
| V01 | US20260185864A1, *Providing vehicle road water depth alerts*. Independent claim 1 covers vehicle perception sensors, road-path hazard detection, vehicle attributes and passage alerts; claim 3 expressly adds detecting water, estimating water depth and issuing depth-based passage alerts. Google Patents currently displays the application as abandoned; that does not remove its disclosure from prior-art review. | Direct overlap with vehicle-centric road/water-hazard perception and water-depth warning. | VERY HIGH collision. Narrow to a different, measurable road/water geometry or adverse-condition uncertainty problem not disclosed by the claims, with no vehicle-specific safe-crossing or wading guarantee. Map the exact claim set and relevant family before any novelty decision. HOLD. |
| M01 | CN116758134A/B, *Method, device … for predicting road surface water depth*. Independent claim 1 uses monocular front images plus binocular point clouds, identifies front-wheel size and exposed wheel waterline, and derives road ponding depth. The family page reports active CN grant; it cites earlier road-water-depth and wading-warning patents. | Direct overlap with camera/geometry-based road water-depth estimation. The rider-view/two-wheel framing alone is unlikely to establish novelty. | VERY HIGH collision. A defensible distinction must be specific to rider-view geometry and two-wheel hazard variables, with independent calibrated reference, uncertainty and failure modes—not simply substituting a scooter camera or wheel size. Expand the family/citation search, including cited CN114359221A, CN114889645B and US11639176B2. HOLD. |
| M02 | CN122186126A, *Abnormality detection and degradation stability control method for two-wheeled vehicle*, application CN202610362909.4, published 12 June 2026, pending according to Patsnap. Independent claim 1 synchronizes sensor, actuator and vehicle-network data, detects/localizes sensor/communication/actuator anomalies, grades them, selects degraded stability modes and updates control using feedback. Claims 2–4 cover attitude/motion, timestamp calibration, sensor/communication/actuator anomaly checks; claim 9 covers cross-dimensional correlation and redundant-sensor cross-validation. | Direct, unusually close overlap with two-wheel anomaly detection under sensor faults. PUI89's physics-guided distinction between road disturbance and sensor fault is not resolved by this one claim chart. | VERY HIGH collision. M02 must not claim generic two-wheel anomaly detection, synchronized multisensor fault detection or degraded stability control. Investigate whether a narrowly scoped physics-residual source-separation estimand (road disturbance vs sensor fault, without actuation/control) is both technically distinct and experimentally defensible. HOLD. |

### Claim-chart interpretation and limits

- The chart records what the inspected independent/dependent claims expressly recite; it does not decide claim construction, validity, infringement, priority entitlement or patentability.
- Patent family and legal-status checks are incomplete for this batch. For H02, inspect the granted US family and continuation; for N02 and M01, confirm all national-family members and prosecution histories; for V01, verify the abandoned application's prosecution record and related filings; for M02, verify the official CN application record and any family/priority documents.
- A claim limitation absent from one inspected independent claim may still appear in another independent claim, dependent claim, family member or cited reference. No negative inference is permitted until the full family is reviewed.
- All five topics remain HOLD. The claim-level pass is partial for these five only; C01, C02, S01, S02, H01, N01, and V02 still require equivalent claim-by-claim and closest-paper comparison. The complete 12-topic G1 gate remains NOT CLEARED.

### Sources inspected
- H02: https://patents.google.com/patent/US20230306800A1/en ; https://patents.google.com/patent/WO2023064602A1/en
- N02: https://patents.google.com/patent/CN116480535A/en
- V01: https://patents.google.com/patent/US20260185864A1/en
- M01: https://patents.google.com/patent/CN116758134B/en
- M02: https://eureka.patsnap.com/patent/CN122186126A


## 8. Extended 12-topic collision screen — claim-text and closest-literature leads (23 December 2026)

This extension adds claim-text inspection or closest-paper collision leads for the remaining topics. It completes a *first-pass collision lead for all 12 topics*, not a completed systematic review or complete patent-family claim chart. Risk labels are screening priorities only.

| Topic | Additional closest prior art inspected | What is already disclosed | PUI89 distinction required / current risk |
|---|---|---|---|
| C01 | 2024 IEEE, *AI-Driven Coconut Quality Assessment Using GLCM and SVM for Automated Sorting*; 2024 IEEE, *Image Classification Method to Identify Mature Coconut*; 2024 coconut-quality classifiers using colour/texture/shape features. | Coconut image-based quality and maturity classification using visual features and learned/classical classifiers already exists. | Keep only four operational groups of externally observable appearance; do not claim biological maturity, internal quality or harvest readiness. The scientific contribution must be deterministic synthetic GT plus robustness/abstention under nuisance shifts, evaluated against strong visual baselines. HIGH collision. |
| C02 | Divyanth et al., *Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting* (Foods, 2022); Fu et al., *Detection of multi-class coconut clusters for robotic picking under occlusion conditions* (IJABE, 2025); Fu et al., *Multi-target recognition and picking point location for intelligent coconut picking* (Computers and Electronics in Agriculture, 2026); 2025 review of fruit 3D reconstruction. | Occlusion-aware coconut cluster detection, multi-class cluster/leaf recognition, and robotic picking-point localization are established. The 2022 study used manually acquired/augmented images. | A new detector, multi-view reconstruction or picking-point locator alone is not novel. Require calibrated propagation of visibility/depth/camera-pose uncertainty into a 3D target state, explicit UNKNOWN for unobservable fruit, and an independently defined geometric reference. VERY HIGH collision. |
| S01 | CN116147642A/B, *Method and system for constructing accessibility map of quadruped robot integrating terrain and force*, independent claim 1 and system claim 8: RGB-D + IMU visual-inertial pose, point-cloud/elevation grid, terrain geometry, foot-contact force and reachability score. CN112904883A claim 1 derives terrain geometry from quadruped foot-end positions; CN115616905A claim 1 uses visual score/height maps and foothold selection. Kang et al., J Field Robotics 2023, builds traversability maps on soft uneven terrain using IMU, laser, camera and leg odometry. | Robot-conditioned terrain maps, geometry/contact-force fusion, foothold planning and traversability are already disclosed in papers and patents. | Do not claim generic terrain mapping or accessibility scoring. Isolate a measurable uncertainty/false-safe risk under declared robot geometry/gait and sensor degradation, and compare against contact-aware and robot-conditioned baselines. VERY HIGH collision. |
| S02 | US11124252B2, *Mitigating sensor noise in legged robots*, independent claim 1 and dependent claim 3: detects inertial-sensor noise and suppresses it; claim 3 identifies vibration caused by foot-surface contact. US9789919B1 also claims IMU gain control around foot-contact vibration. | Legged-robot contact vibration detection and suppression are known. | The candidate gap is not generic vibration filtering. It must be source attribution between external terrain excitation and internal robot/system anomaly, with independent simulator/physics GT, synchronized joint/motor/IMU/force signals, and injected sensor/system faults. Claim-family and closest-paper review remain essential. HIGH collision. |
| H01 | US12044789B2, *Systems and methods for occupancy detection using WiFi sensing technologies*, independent claim 1: extracts wireless-packet metrics, denoises/removes anomalous packets, estimates motion intensity and determines occupancy state. | Device-free Wi-Fi occupancy estimation, including motion and still-presence states, is claimed. | “Identity-free occupancy” is not novel merely because it avoids face recognition. Define a privacy threat model and test identity/linkability leakage, cross-session persistence, utility and UNKNOWN coverage; compare with Wi-Fi CSI and non-visual occupancy baselines. VERY HIGH collision. |
| N01 | US20260004100A1 / US12748941B2, *Electronic tags for weighing objects*, independent claim 1 and dependent claims 3–7: a luggage tag stores inertial data from luggage movement, including IMU/accelerometer/force sensing and impact/movement readings, to infer luggage mass. Family page lists WO2026006501A1. | Luggage-mounted inertial sensing, movement/impact capture and derived luggage properties are claimed. | Mass estimation is not event-sequence reconstruction. Keep the target as time-aligned handling-event sequence and impact exposure, with simulator-derived rigid-body/contact GT and explicit event-boundary uncertainty; compare to inertial event-recognition baselines. MEDIUM–HIGH adjacent collision. |
| V02 | US20220315052A1, *Continuous safety adaption for vehicle hazard and risk analysis compliance*, independent claim 1 and dependent claims 3–5: estimates vehicle hazard probability from operational information and uses perception-quality/error-rate and policy-error-rate inputs to adjust driving parameters. | Vehicle hazard probability, perception quality and operational risk adaptation are already claimed. | Abstention alone or generic risk estimation is not novel. Restrict the contribution to asynchronous multimodal evidence validity, timestamp uncertainty, explicit fault/contradiction states and a calibrated abstain decision without autonomous control. VERY HIGH collision. |

### Citable retrieval leads
- C01: https://ieeexplore.ieee.org/abstract/document/10701239 ; https://shibaura.elsevierpure.com/en/publications/image-classification-method-to-identify-mature-coconut/
- C02: https://www.mdpi.com/2304-8158/11/23/3903 ; https://www.sciopen.com/article/10.25165/j.ijabe.20251801.9031 ; https://www.sciencedirect.com/science/article/pii/S0168169926000244
- S01: https://patents.google.com/patent/CN116147642A/en ; https://patents.google.com/patent/CN112904883A/en ; https://patents.google.com/patent/CN115616905A/en ; https://doi.org/10.1002/rob.22175
- S02: https://patents.google.com/patent/US11124252B2/en ; https://patents.google.com/patent/US9789919B1/en
- H01: https://patents.google.com/patent/US12044789B2/en
- N01: https://patents.google.com/patent/US20260004100A1/en
- V02: https://patents.google.com/patent/US20220315052A1/en

**Portfolio decision remains 12/12 HOLD / NOT CLEARED.** All 12 now have at least one documented collision lead, but complete claim-family consolidation, prosecution/legal-status verification, independent full-text literature appraisal, exact limitation-by-limitation charts and inventive-step analysis remain incomplete. Do not convert this screening coverage into a novelty PASS.
