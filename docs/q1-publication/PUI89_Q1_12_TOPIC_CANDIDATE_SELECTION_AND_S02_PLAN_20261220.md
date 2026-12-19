# PUI89 — 12-Topic Q1 Candidate Selection and S02 Research Execution Plan

**Date:** 20 December 2026  
**Status:** PRELIMINARY TARGETED DESK SCREEN + PROPOSED NEXT EXPERIMENT; NOT A SYSTEMATIC REVIEW  
**Canonical naming authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Decision rule:** No topic receives Novelty PASS from this screen. This document selects the next research investment, not a journal outcome.

## 1. Executive decision

**Advance S02 to the next experimental-design and prototype stage, conditionally.**

Canonical topic: **Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies**.

The proposed differentiator is not generic vibration classification, robot fault detection, or terrain classification. It is **causal source attribution in synchronized quadruped signals**, separating (a) expected gait-cycle vibration, (b) terrain/contact-induced excitation, and (c) robot-originated anomaly/fault components, with explicit uncertainty and UNKNOWN under insufficient or faulty evidence.

Why S02 is the best next investment in this desk screen:
- It has simulator-observable source states and deterministic fault injection, matching PUI89's no-human-annotation/no-pseudo-label policy.
- It supports falsifiable source-attribution experiments, not only a black-box accuracy score.
- A narrow source-attribution target is distinguishable in principle from generic terrain traversability (S01) and generic fall prediction (existing work).
- A small CPU-first synthetic pilot can test whether the proposed decomposition is even identifiable before investing in a larger model.

**Important:** direct prior work exists in quadruped contact/disturbance detection and model/data vibration separation. S02 remains **Novelty HOLD** until claim-level literature and patent-family review establishes a defensible distinction. Synthetic simulation alone is not physical validation and may be insufficient for a Q1 journal without strong method, statistics and independent validation.

## 2. Twelve-topic preliminary ranking

Ranking reflects *relative next-investment potential* under PUI89 constraints: differentiable research question, deterministic ground truth feasibility, ability to falsify a contribution, and collision severity observed in this limited search. It is not a prediction of acceptance and is not a novelty decision.

| Rank | Canonical ID | Current decision | Preliminary rationale / principal obstacle |
|---:|---|---|---|
| 1 | S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | **ADVANCE TO PILOT; NOVELTY HOLD** | Causal source attribution may be a narrower contribution than generic locomotion/fault detection; must beat contact/disturbance and vibration-separation prior work. |
| 2 | C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | NARROW / HOLD | Strong geometric GT and measurable uncertainty; fruit 3D reconstruction and multi-view localization are crowded. Need calibrated uncertainty propagation under occlusion and independent geometric references. |
| 3 | H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | NARROW / HOLD | Tri-state hazard/no-hazard/UNKNOWN and evidence sufficiency are testable; multimodal degradation-aware hazard detection and fault-tolerant fusion already exist. |
| 4 | M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | NARROW / HOLD | Simulator dynamics support deterministic event GT; motorcycle stability and roll-angle sensor-fault detection are established. |
| 5 | V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | HOLD | Clear event-time and stale-data test plan, but asynchronous fusion, calibration, fault diagnosis and abstention are mature fields. |
| 6 | N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data | HOLD | Event-boundary reconstruction is measurable; shipment impact monitoring and rough parcel-handling detection already exist. |
| 7 | N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | HOLD | Product-specific envelope is narrow, but cooling effectiveness, fan failure and battery cooling fault claims predate this work. |
| 8 | S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | HOLD | Strong GT feasibility but quadruped traversability, robot-conditioned terrain learning and uncertainty mapping are highly active. |
| 9 | M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | HOLD | Rider-view geometry may be specific, but roadway flood-depth estimation and multimodal flood datasets are established. |
| 10 | V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | HOLD | Broad road/water perception has extensive prior art and new flood-road datasets; requires a much narrower measurable target. |
| 11 | H01 — Privacy-Preserving Identity-Free Occupancy Estimation | HOLD | Identity-free occupancy and mmWave privacy-preserving counting are already demonstrated; privacy–utility threat model required. |
| 12 | C01 — Automatic Coconut Appearance-Group Classification under Visual Variations | HOLD / REWORK | Existing coconut maturity/appearance classification plus a synthetic score that generates its own labels creates circularity. Current generator is a pipeline demonstrator, not an independently grounded classification benchmark. |

## 3. External collision evidence reviewed in this targeted screen

### S02 / S01
- Quadruped contact/disturbance detection and contact-force identification have been demonstrated with hardware experiments: van Dam et al., *Collision detection and identification for a legged manipulator* (2022), https://arxiv.org/abs/2207.14745.
- Probabilistic contact detection from dynamics and kinematics is established: Hwangbo et al., *Probabilistic Foot Contact Estimation by Fusing Information from Dynamics and Differential/Forward Kinematics*, https://www.research-collection.ethz.ch/server/api/core/bitstreams/1fda52c0-e6f1-4bcf-ba0d-1d04438c5e59/content.
- Contact-state detection with multi-information fusion on quadrupeds is established (2023), https://journal.hep.com.cn/fme/EN/10.1007/s11465-023-0760-4.
- Model/data vibration separation for robot-joint fault signals has been published (2024), https://jvs.sjtu.edu.cn/EN/Y2024/V43/I23/12.
- Soft uneven terrain state estimation and traversability maps already fuse IMU, laser, camera and leg odometry, https://doi.org/10.1002/rob.22175.
- Recent quadruped traversability work includes physics-simulator cost learning (IEEE Access 2024, https://doi.org/10.1109/ACCESS.2024.3371579) and experience-driven continual learning with uncertainty (2026 preprint, https://arxiv.org/abs/2609.39755).

**Implication:** S02 must not claim contact detection, vibration separation, or fault detection alone as novel. The candidate contribution is the explicit, causal, three-source decomposition under controlled confounders and operating-condition shifts, with source-level ground truth and calibrated abstention. This is a hypothesis requiring full-text and patent review.

### Other topic collisions
- C02: fruit 3D reconstruction has a 2025 systematic review, https://doi.org/10.1016/j.compag.2025.111068; 6D pose estimation is a mature field with a 2025 review, https://www.mdpi.com/2076-3417/15/6/3284.
- H01: multi-mmWave privacy-preserving occupancy counting has been demonstrated in real buildings (2024), https://www.researchgate.net/publication/382664587_An_IoT_System_for_Smart_Building_Combining_Multiple_mmWave_FMCW_Radars_Applied_to_People_Counting; a 2026 mmWave people-counting/motion framework is reported at https://www.mdpi.com/1424-8220/26/4/1289.
- H02: a 2026 degradation-aware multimodal hazard detector reports physical trials under noise, low light and occlusion, https://www.mdpi.com/1424-8220/26/23/7472.
- N01: smart impact monitoring during shipment transport is published (2024), https://www.mdpi.com/2076-3417/14/16/7102; rough parcel handling detection using inertial data was published in September 2026, https://journals.mmupress.com/index.php/jetap/article/view/4588.
- N02: an older patent explicitly claims detecting ineffective electronic-device cooling by comparing temperature trajectories before and after increasing cooling, US7562537B2, https://patents.google.com/patent/US7562537B2/en; battery-system fan fault detection by forced fan activation and before/after temperature difference is also claimed, US20150160077A1, https://patents.google.com/patent/US20150160077A1/en; a 2023 patent family claims monitoring air-cooling power using a heat sink, fan and thermal element, EP4233498B1, https://patents.google.com/patent/EP4233498B1/en.
- V01/M01: the 2026 FRED dataset targets flooded-road multimodal driving data, https://arxiv.org/abs/2605.22018; 2026 adverse-weather depth estimation with camera/IMU fusion is reported at https://doi.org/10.1016/j.engappai.2026.113971.
- S01: quadruped terrain traversability under sensor noise and robot-conditioned costs has been studied (2024), https://doi.org/10.1109/ACCESS.2024.3371579; a 2026 paper formalizes traversability and tactile certification in confined spaces, https://www.mdpi.com/2218-6581/15/3/65.

These are discovery-level collision indicators. They do not establish legal status, infringement, freedom to operate, or final novelty.

## 4. S02 proposed falsifiable contribution

### Candidate research question
Can synchronized robot-state, gait-phase and contact evidence separate terrain-induced excitation from robot-originated anomalies more reliably than signal-only baselines when terrain, gait, payload and sensor quality change?

### Proposed source classes (simulator ground truth only)
1. **Expected gait component:** periodic excitation tied to commanded gait phase and nominal robot dynamics.
2. **Terrain-induced component:** exogenous contact excitation from known terrain height/roughness/step/impact and foot-ground contact state.
3. **Robot-originated anomaly:** injected actuator/joint degradation, abnormal friction/stiffness, loose component or other explicitly parameterized internal fault.
4. **Sensor fault / insufficient evidence:** bias, drift, dropout, saturation, timestamp corruption or contradictory channels. These must produce UNKNOWN or a separately reported sensor-fault state, not be silently assigned to terrain or robot anomaly.

Do not label an anomaly merely because the waveform is large. Large terrain impacts can be normal environmental excitation; a small persistent model residual may be an internal fault.

### Minimum synthetic signal contract
- Synchronized channels: base IMU acceleration and angular rate; gait phase/command; joint position/velocity; motor torque/current proxy; foot contact state and contact impulse; payload and robot configuration.
- Declared units, coordinate frames, sample rates, timestamp semantics and sensor-noise models.
- Hidden source components and per-time-step event intervals retained as simulator GT, not exposed as model input.
- Stable seed, simulator version, scenario-family ID, file SHA-256 and family-level split.
- `human_annotation_used=false`, `manual_correction_used=false`, `pseudo_labels_used=false`, `ai_predictions_are_ground_truth=false`.
- UNKNOWN for sensor failure, unidentifiable source mixtures or unsupported simulator conditions.

### Experimental design
- Factorial conditions: terrain roughness/step/impact; gait phase and speed; payload; robot mass/inertia; injected actuator/joint fault onset and severity; sensor bias/drift/dropout/saturation; combined terrain + fault cases.
- Train/validation/test split by complete terrain × robot-configuration scenario family, never by overlapping windows from the same episode.
- Hold out complete terrain types, payload bands and fault severities to test out-of-distribution generalization.
- Paired counterfactuals: same robot/gait/payload with terrain excitation changed; same terrain with a robot fault injected; same physical scenario with sensor fault added. This is essential to test causal attribution rather than correlation.
- Start with deterministic signal/simulator baselines; only add learned models if they outperform transparent baselines under held-out conditions.

### Baselines
1. RMS / peak / crest factor / kurtosis threshold rules.
2. Frequency-band energy and order/gait-synchronous analysis.
3. One-class anomaly baseline trained on nominal gait.
4. Supervised signal-only classifier/regressor using inertial channels.
5. Physics-residual baseline without explicit source decomposition.
6. Proposed phase- and contact-conditioned source attribution method.

### Primary endpoints and reporting
- Source attribution macro-F1 and per-source precision/recall.
- Event onset delay / time-to-detection at a fixed false-alarm rate.
- False robot-fault attribution rate during legitimate terrain impacts.
- False terrain attribution rate during injected robot faults.
- UNKNOWN coverage and selective risk under sensor faults.
- Calibration of source probabilities and uncertainty (Brier score / ECE where appropriate).
- Robustness by held-out terrain, gait, payload, fault severity and sensor condition.
- Compute and memory cost for edge feasibility.
- Report confidence intervals and repeated seeds; no cherry-picked episodes.

### Required ablations
- Remove gait-phase conditioning.
- Remove contact-force/contact-state evidence.
- Remove the physics residual.
- Remove counterfactual pairing.
- Remove uncertainty/UNKNOWN abstention.
- Compare synchronized streams against controlled timestamp skew.

### Kill criteria
Stop or redesign S02 if:
- Terrain and internal-fault source labels are not identifiable from available signals, even in controlled counterfactuals.
- The proposed method does not improve false source attribution or detection delay over strong transparent baselines.
- Results collapse under held-out terrain/gait/payload conditions.
- A claim-level search finds the same source-decomposition task and method with materially equivalent evaluation.
- The simulator cannot provide credible contact/dynamics signals and no lawful independent validation route is available.

## 5. Development sequence

**P0 — S02 claim and simulator feasibility**
1. Complete full-text appraisal of the closest quadruped contact/dynamics and vibration-separation papers.
2. Search patents by independent claims and families for robot vibration source attribution, fault isolation, gait-synchronous residuals and contact-based disturbance separation.
3. Implement a minimal deterministic counterfactual signal generator with separate latent source channels and sensor faults.
4. Verify identifiability using simple transparent baselines before training any AI model.
5. Run tests locally/CPU and preserve exact commit, environment, seeds, outputs and hashes.

**P1 — Compare the next two candidates**
- C02: uncertainty propagation under occlusion and calibration perturbation against triangulation/RGB-D baselines.
- H02: tri-state evidence assessment under stale, missing, conflicting and degraded modalities against rule-based and learned fusion baselines.

**P2 — Return to all 12**
Maintain parallel topic progress, but do not force equal publication priority. Every topic must keep its own ground truth, data rights and evidence record.

## 6. Patent and literature review protocol before any Novelty PASS

For S02 and all eventual finalists:
- Search Google Patents, Espacenet and WIPO PATENTSCOPE with claim-oriented terminology, synonyms and classification codes.
- Record publication number, priority date, applicant, independent claims, patent family, jurisdiction and current legal status; confirm status in the relevant official register.
- Search peer-reviewed papers, preprints, theses, datasets and standards; record exact query, date, source, full-text availability and inclusion/exclusion reason.
- Read full text for the closest works; do not treat snippets or abstracts as complete appraisal.
- Compare atomic claims (input signals, latent sources, physical assumptions, GT, model, uncertainty, operating envelope, metrics and validation) against at least 5–10 closest records.
- Record negative evidence and unresolved overlap. Novelty screen is not a freedom-to-operate opinion.

## 7. Decision and evidence status

| Gate | Current status |
|---|---|
| Topic selection | S02 selected for next pilot only |
| S02 novelty | **HOLD** |
| S02 literature | Targeted discovery only; full-text review pending |
| S02 patent landscape | Initial broad search only; claim/family review pending |
| S02 simulator | Not implemented by this document |
| S02 tests / experiments | Not run |
| Rights / external data | Not assessed for S02 pilot; synthetic-only first |
| Training | Not authorized / not run |
| Physical validation | Not performed |
| Q1 readiness | **NOT READY** |

**No novelty PASS, Q1 acceptance prediction, model performance, dataset rights clearance or physical validation is claimed.**

## 8. Sources discovered in this batch

1. van Dam et al. (2022), *Collision detection and identification for a legged manipulator*, https://arxiv.org/abs/2207.14745
2. Hwangbo et al., *Probabilistic Foot Contact Estimation by Fusing Information from Dynamics and Differential/Forward Kinematics*, https://www.research-collection.ethz.ch/server/api/core/bitstreams/1fda52c0-e6f1-4bcf-ba0d-1d04438c5e59/content
3. *Contact detection with multi-information fusion for quadruped robot locomotion under unstructured terrain* (2023), https://journal.hep.com.cn/fme/EN/10.1007/s11465-023-0760-4
4. *A vibration separation method for flexible joints of robot driven by combination of model and data* (2024), https://jvs.sjtu.edu.cn/EN/Y2024/V43/I23/12
5. Kang et al. (2023), *State estimation and traversability map construction method of a quadruped robot on soft uneven terrain*, https://doi.org/10.1002/rob.22175
6. *Robust Traversability Prediction Using Multiple Costs for Quadruped Robot in Random Terrains* (IEEE Access, 2024), https://doi.org/10.1109/ACCESS.2024.3371579
7. Bricarello et al. (2026 preprint), *Experience-Driven Continual Learning of Terrain Traversability for Quadruped Robots*, https://arxiv.org/abs/2609.39755
8. *Development and Investigation of a Smart Impact Detector for Monitoring the Shipment Transport Process* (2024), https://www.mdpi.com/2076-3417/14/16/7102
9. *Detecting Rough Handling Events in Parcel Transportation using Unsupervised Learning* (2026), https://journals.mmupress.com/index.php/jetap/article/view/4588
10. *IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion* (2026), https://www.mdpi.com/1424-8220/26/23/7472
11. US7562537B2, *Method of determining cooling system effectiveness*, https://patents.google.com/patent/US7562537B2/en
12. US20150160077A1, *Apparatus and method for monitoring component breakdown of battery system*, https://patents.google.com/patent/US20150160077A1/en
13. EP4233498B1, *Method and device for monitoring an air cooling device*, https://patents.google.com/patent/EP4233498B1/en
14. FRED (2026), *A Multi-Modal Autonomous Driving Dataset for Flooded Road Environments*, https://arxiv.org/abs/2605.22018
15. Yu et al. (2026), *Monocular depth estimation in adverse weather via cross-domain data fusion and hybrid supervision*, https://doi.org/10.1016/j.engappai.2026.113971
