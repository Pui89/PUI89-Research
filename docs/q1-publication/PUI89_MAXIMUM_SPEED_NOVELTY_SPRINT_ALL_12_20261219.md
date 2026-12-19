# PUI89 — Maximum-Speed Novelty Sprint: All 12 Canonical Topics

**Date:** 19 December 2026  
**Repository:** `Pui89/PUI89-Research`  
**Branch:** `research/fast-track-novelty-sprint-all-12-20261219`  
**Status:** DOCUMENTED / RAPID G1 TRIAGE — NOT SYSTEMATIC REVIEW; NO NOVELTY PASS; NO TOPIC APPROVAL.  
**Authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` (Version 1.1, 19 December 2026). IDs, canonical titles, product assignments and scope boundaries are preserved exactly.

## 1. Executive result

This sprint creates a fast, portfolio-wide novelty work plan for all 12 canonical topics. **It does not and cannot make all 12 topics novel by declaration.** Novelty is a finding from comparison against prior art, not a feature that can be added by rewriting titles or combining 3D/4D/5D labels.

**Current portfolio decision:**
- Novelty PASS: **0 / 12**
- CONDITIONAL / HOLD: **12 / 12** (screening status, not a finding that every topic is unpublishable)
- Topics approved for novelty claims: **0 / 12**
- Topics whose full-text and patent-family review is complete: **0 / 12**
- Experimental contributions validated: **0 / 12**

This is a triage baseline. It must not overwrite the canonical G1 status CSV or imply that a web search is systematic.

## 2. Fastest defensible route

Use one consistent protocol for all 12, but do not force one generic 3D/4D framework onto all products.

1. **Freeze the canonical question.** No title or scope changes in this sprint.
2. **Extract the claim.** State the technical problem, input conditions, output, automatic GT source, operating envelope and measurable outcome.
3. **Search closest prior art.** Search papers, preprints, standards and patent families; follow citations and references.
4. **Compare claim elements.** Identify what each closest paper/patent already discloses; distinguish an exact overlap from a possible gap.
5. **Form one falsifiable delta.** It must be a testable technical contribution, not merely a new label, product context, sensor combination or 3D/4D wording.
6. **Build a minimum reproducible benchmark.** Synthetic deterministic GT first; physical data only after rights, provenance and privacy checks.
7. **Run baselines, ablations and counterfactual tests.** Do not use model predictions as GT.
8. **Decide PASS / CONDITIONAL-HOLD / REJECT.** PASS only after full-text and claim-level review supports a precise distinction and experiments establish a measurable contribution.

### Search and evidence boundary
The searches conducted for this sprint are targeted, high-speed web searches, not a systematic review. Results below are representative collision signals, not exhaustive lists. Patent family, legal status, priority, prosecution history and official claim text remain unverified unless explicitly stated. No legal opinion or freedom-to-operate opinion is provided.

## 3. All-12 rapid novelty matrix

| ID | Canonical topic (short label) | Collision signal | Candidate contribution to test (not a novelty claim) | Current decision |
|---|---|---|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations | Fruit classification, appearance segmentation, illumination robustness and synthetic data are established broad areas. | A deterministic, appearance-only four-group benchmark that separates observable surface appearance from biological maturity, with counterfactual lighting/viewpoint/occlusion controls and explicit UNKNOWN when appearance evidence is insufficient. Test whether the operational grouping and uncertainty protocol add measurable value beyond standard fruit classification. | HIGH COLLISION / HOLD |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Very close RGB-D fruit-centre localization, dual-view occlusion handling, sphere fitting, orchard point-cloud reconstruction and patent claims. | Geometry-based identifiability/observability limits under partial visibility, calibration perturbation and missing depth; return UNKNOWN when the visible surface cannot constrain centre location. Compare against sphere/ellipsoid fitting and multi-view fusion. | HIGH COLLISION / HOLD |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Risk-aware traversability, gait-aware quadruped 3D mapping, robot-capability-conditioned maps and terrain-state estimation are active research areas. | A declared robot-specific support/contact envelope with calibrated out-of-envelope abstention under terrain geometry and contact uncertainty; test whether the envelope is predictive beyond existing capability-aware and risk-aware maps. | HIGH COLLISION / HOLD |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Vibration-based fault diagnosis, IMU fault detection, contact dynamics and terrain classification are mature areas. | Causal, simulator-grounded attribution using paired counterfactuals: same robot/fault state with changed terrain excitation, and same terrain with injected robot anomaly. Test identifiability when both sources coexist and abstain when they cannot be separated. | HIGH COLLISION / HOLD |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation | Label-free ToF occupancy counting and privacy-preserving 3D radar tracking already exist. | Cross-session identity-free occupancy with a formal non-persistence test: estimate counts/space occupancy while measuring re-identification leakage under sensor representation and storage constraints. Must not claim privacy merely because RGB is absent. | MEDIUM-HIGH COLLISION / HOLD |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | Existing preliminary screen found close smart-home hazard fusion, crack-width plus temperature/humidity/vibration fusion, mould prediction from environmental time series and sensor fault diagnosis. | Evidence-calibrated three-way decisions (supported hazard / supported no-hazard / insufficient evidence) under contradictory and failed sensors, with hazard-specific sensor observability and abstention. Existing high collision requires claim-by-claim comparison; no generic multimodal fusion claim. | HIGH COLLISION / HOLD |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Parcel rough-handling recognition, IMU package classification, shock monitoring, trajectory reconstruction and luggage inertial sensing patents. | Event reconstruction with explicit separation of event identity, event timing and impact exposure under payload/orientation changes and clock misalignment; demonstrate improvement over event classification and threshold methods without inferring physical damage. | HIGH COLLISION / HOLD |
| N02 | Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage | Reopened candidate; no completed claim-level screen. Motion artefact compensation and low-power environmental sensing are established adjacent fields. | Distinguish environmental change from motion-induced sensor artefacts using luggage pose/motion, sensor response and asynchronous timestamps; test identifiability and energy/latency trade-offs with counterfactual sensor-motion pairs. Must remain separate from N01 handling events. | NOT SCREENED / HOLD |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Camera/LiDAR flood-depth estimation, road-water geometry and vehicle-as-flood-gauge approaches already exist. | Vehicle-motion- and camera-pose-conditioned water-surface/road geometry with explicit visibility and uncertainty bounds in adverse conditions; compare against fixed-camera and generic monocular/LiDAR depth methods. | HIGH COLLISION / HOLD |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Asynchronous sensor fusion, time alignment, fault detection and uncertainty-aware risk estimation are broad established fields. | Risk estimation with explicit event-time intervals and a calibrated abstention boundary when timestamp uncertainty or sensor contradiction changes the risk ordering. Test against naïve synchronization and late fusion under controlled clock drift/dropout. | HIGH COLLISION / HOLD |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Generic flood-depth estimation from cameras, reference objects, LiDAR/DEM and road geometry overlaps strongly with V01. | Rider-view-specific water depth relative to local road profile plus a two-wheel-specific hazard envelope; demonstrate that viewpoint geometry and vehicle operating envelope add value beyond generic flood-depth estimation. | HIGH COLLISION / HOLD |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Motorcycle roll/sideslip estimation, stability control, IMU fault detection and physics-based anomaly detection are established. | Separate road-induced transient disturbance, incipient instability and sensor fault using a declared two-wheel dynamics envelope and controlled fault injection; test early detection and calibrated UNKNOWN under non-identifiable cases. | HIGH COLLISION / HOLD |

## 4. Rapid literature collision evidence located

These references are representative collision signals. They do not establish that every candidate hypothesis is already known or that any topic is novel.

### C01 / C02 — fruit appearance and 3D localization
- Hu et al. (2026), *Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions*, *Computers and Electronics in Agriculture*. https://doi.org/10.1016/j.compag.2025.111221
- Jiang et al. (2026), *Multi-stage fusion of dual attention mask R-CNN and geometric filtering for fast and accurate localization of occluded apples*, *Artificial Intelligence in Agriculture*. https://doi.org/10.1016/j.aiia.2025.10.005
- Liu et al. (2025), *A new occlusion-avoidance and dual-view fruit localization method with a 6-DoF manipulator for orchard harvesting*. https://doi.org/10.1016/j.compag.2025.110634
- CN122550671A (2026), RGB-D spherical-fruit 3D centre localization. https://eureka.patsnap.com/patent/CN122550671A
- Zheng et al. (2026), real-time multi-RGB-D SLAM and 3D reconstruction in apple orchards. https://doi.org/10.1016/j.compag.2025.111170

### S01 / S02 — quadruped terrain and robot dynamics
- Oh et al. (2024), *TRIP: Terrain Traversability Mapping With Risk-Aware Prediction for Enhanced Online Quadrupedal Robot Navigation*. https://arxiv.org/abs/2411.17134
- Zhao et al. (2026), *Gait-Aware quadruped 3D mapping in challenging environments with complex terrain*. https://doi.org/10.1016/j.isprsjprs.2026.02.010
- Bricarello et al. (2026), *Experience-Driven Continual Learning of Terrain Traversability for Quadruped Robots*. https://arxiv.org/abs/2609.39755
- Gholami & Ramirez-Serrano (2025), *Terrain Traversability via Sensed Data for Robots Operating Inside Heterogeneous, Highly Unstructured Spaces*. https://doi.org/10.3390/s25020439
- CN119929016B (2025), quadruped terrain sensing system using foot force, motor-current-derived friction and obstacle sensors. https://patents.google.com/patent/CN119929016B/en

### H01 / H02 — indoor occupancy and hazard evidence
- Jeong & Park (2025), *Privacy-preserving labeling-free occupancy counting sensor based on ToF camera and clustering*. https://doi.org/10.4218/etrij.2025-0022
- Chen et al. (2025), *Automated reality capture for indoor inspection using BIM and a multi-sensor quadruped robot*. https://doi.org/10.1016/j.autcon.2024.105930
- Heng et al. (2026), *IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion*. https://doi.org/10.3390/s26237472
- 2026 multimodal self-built housing safety inspection research reports 3D point clouds and high-resolution imagery for crack localization/quantification. https://www.sciencedirect.com/science/article/abs/pii/S1474034626005562
- Existing PUI89 G1 screen records H02 as HIGH COLLISION / HOLD; the previous claim-level collision findings remain unresolved.

### N01 / N02 — luggage and motion-sensor events
- Existing PUI89 G1 screen records N01 high collision from parcel rough-handling and unsupervised parcel-event work, plus IMU package classification and luggage inertial patent families.
- N02 was reopened in the 19 December 2026 registry update; no complete claim-level literature/patent screen has yet been completed. Do not transfer N01 findings as if they were a direct N02 claim comparison.

### V01 / V02 / M01 / M02 — road, water and two-wheel dynamics
- Existing PUI89 G1 screen records V01 and M01 high collision from road-flood depth estimation and vehicle-as-flood-gauge work.
- Existing PUI89 G1 screen records V02 and M02 high collision pending systematic and full-text comparison.
- The same flood-depth reference may overlap V01 and M01, but their canonical outputs and operating envelopes are different; do not duplicate a generic flood-depth claim across both topics.

## 5. Fastest implementation plan by evidence stage

| Sprint | Deliverable | Completion rule |
|---|---|---|
| Sprint A — Claim freeze | One-page claim card per topic (12 total) | Exact canonical scope, inputs, output, GT, operating envelope, excluded claims |
| Sprint B — Closest-work retrieval | At least 5 closest papers and relevant patent families per topic where discoverable | Full-text/official claims retrieved or gap explicitly marked; search log preserved |
| Sprint C — Claim charts | One claim-element matrix per topic | Every element mapped to prior-art disclosure or a clearly described unresolved distinction |
| Sprint D — Candidate delta | One falsifiable candidate contribution per topic | Must state measurable technical effect and conditions under which it fails |
| Sprint E — Synthetic benchmark | Minimal deterministic simulator/renderer for each topic | Exact state-based GT, SHA-256, reproducible seed/config, no manual labels or pseudo-labels |
| Sprint F — Baselines and ablations | Baseline results and ablation table | Reproducible metrics, held-out scenarios, counterfactual tests and uncertainty evaluation |
| Sprint G — G1 decision | PASS / CONDITIONAL-HOLD / REJECT per topic | Human review of full-text and patent claim comparison; no automated PASS by keyword count |

**Maximum-speed rule:** parallelize literature retrieval and claim cards across all topics; build and run experiments only for candidates whose claim-level review leaves a plausible gap. Do not spend implementation time on a claim already fully disclosed.

## 6. Common minimum evidence required for a genuine novelty PASS

A topic may be marked PASS only when all applicable items are satisfied:
1. Exact technical claim is narrow and falsifiable.
2. Closest papers are read in full, not only abstracts/search snippets.
3. Relevant patent families are identified; official claims, priority, family members, status and prosecution history are checked.
4. Claim-element chart demonstrates that the proposed contribution is not fully disclosed by a single closest reference and explains combinations of references where relevant.
5. The claimed difference is more than a new product context, sensor list, dataset, synthetic renderer, 3D/4D label or routine parameter tuning.
6. Experiments demonstrate a measurable technical effect against strong baselines, with ablations and counterfactuals.
7. Limitations, operating envelope and unsupported UNKNOWN cases are reported.
8. Data/model/software rights and provenance pass PUI89 policy before adoption.

**Novelty PASS is a research-screening decision, not a guarantee of patentability, freedom to operate, journal acceptance or Q1 ranking.** Q1 readiness also requires strong research design, adequate experiments, writing and journal fit.

## 7. Portfolio guardrails

- Keep all canonical topic IDs, names and boundaries unchanged.
- Keep 3D/4D/5D as representation choices, not novelty claims.
- No human annotation, manual correction or pseudo-labels. Use simulator state, known geometry, physics, sensor measurements and deterministic rules; unsupported evidence is UNKNOWN.
- Keep synthetic and physical evidence separate.
- No training or validation claims without execution logs and artifacts.
- Zero-cost/local-first only; no paid API, cloud/GPU, paid datasets or services; no Kaggle.
- Worldwide image/video/raw data may be considered only after file-level commercial-use and AI-training rights, provenance, privacy and SHA-256 verification. Apply PUI89 origin/control exclusions to hardware, sensors, robotics, compute, AI models/weights, cloud/infrastructure and platform dependencies.
- No GitHub Actions, merge, deployment, registry edit or topic renaming is authorized by this sprint.

## 8. Current evidence state

| Evidence item | Status |
|---|---|
| Portfolio-wide rapid triage document | DOCUMENTED |
| Canonical 12-topic alignment | PRESERVED |
| Targeted web searches | PERFORMED; non-exhaustive |
| Full-text review of all 12 | NOT COMPLETED |
| Official patent claim/family review for all 12 | NOT COMPLETED |
| 12 claim charts | NOT YET IMPLEMENTED |
| 12 synthetic benchmarks | NOT YET IMPLEMENTED |
| Baseline experiments | NOT RUN |
| Novelty PASS | 0 / 12 |
| Q1 acceptance/readiness | NOT ESTABLISHED |

## 9. Governing PUI89 artifacts
- `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`
- `docs/q1-publication/PUI89_G1_PRELIMINARY_LITERATURE_SCREEN_12_TOPICS_20261217.md`
- `docs/q1-publication/PUI89_G1_TOPIC_STATUS_20261217.csv`
- `docs/q1-publication/PUI89_CROSS_PRODUCT_3D_OPPORTUNITY_SCREEN_20261219.md`
- `docs/q1-publication/C02_DEEP_LITERATURE_AND_PATENT_CLAIM_SCREEN_20261219.md`

**Final decision:** maximum-speed novelty work is now documented for all 12 topics. None is declared novel. The next execution unit is 12 claim cards and claim-element comparison matrices, starting in parallel; only topics with a defensible gap proceed to benchmark implementation.
