# PUI89 Portfolio — Canonical Six Products × Twelve Research Topics

**Version:** 2.0 | **Date:** 2026-12-20  
**Status:** Canonical mapping documented; research and product validation remain pending.

> This section supersedes the legacy P01–P12 portfolio mapping below. The old content is retained only for traceability and must not be used as active topic scope.

## Canonical product-to-topic assignment

| Product | Topic 1 | Topic 2 |
|---|---|---|
| Coconut Harvest AI | C01 — Automatic Coconut Appearance-Group Classification under Visual Variations | C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| PUI89 Sentinel | S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| AI HOME | H01 — Privacy-Preserving Identity-Free Occupancy Estimation | H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| AI NOMAD | N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data | N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| PUI89 AI Global SUV | V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| AI Step-Through Scooter | M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

## Shared rules

- Exactly 12 canonical topics, two per product. Shared AI Core is infrastructure, not a seventh product or extra topic.
- The canonical registry is the naming authority. P01–P12 and P07/P08 are legacy identifiers, not substitutes for C01–M02.
- Synthetic data is a common strategy; each topic requires its own synthetic generator and deterministic/physics-based automatic ground truth.
- No human annotation, manual label correction or AI pseudo-labels. Unsupported states are UNKNOWN.
- Separate synthetic, simulated, bench and physical evidence. Never claim real-world or product validation from simulation.
- Dataset use requires file-level commercial-use and AI-training rights, provenance, privacy review and SHA-256 verification.
- No paid services, Kaggle, unapproved Actions, merges or deployments.
- Topic statuses remain subject to evidence gates; this mapping does not establish novelty, implementation, training or validation.

## Product scope boundaries

- Coconut Harvest AI: ground-based harvesting; C01 appearance-group classification; C02 occlusion-aware 3D localization/reconstruction.
- PUI89 Sentinel: quadruped inspection; S01 robot-conditioned terrain traversability; S02 physics-guided vibration-source separation.
- AI HOME: H01 identity-free occupancy; H02 sensor-fault-aware multimodal hazard/evidence assessment.
- AI NOMAD: N01 luggage handling-event reconstruction; N02 thermal-model residual cooling-degradation detection and energy-aware control.
- PUI89 AI Global SUV: V01 road/water hazard perception; V02 asynchronous multimodal risk estimation with fault-aware abstention.
- AI Step-Through Scooter: M01 rider-view floodwater depth/two-wheel hazard assessment; M02 physics-guided two-wheel stability anomaly detection under sensor faults.

## Status discipline

PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. No status is advanced without an inspectable evidence artifact.

---

## Appendix A — Archived legacy P01–P12 portfolio text

The material below is retained for historical traceability only. Its P01–P12 IDs, product assignments, topic titles, P07/P08 NOMAD concepts and related scope statements are superseded by the canonical mapping above. Do not use it to define current work.

# PUI89 Full Portfolio Options — Six Products × Twelve Research Topics
**Version:** 1.0 | **Date:** 2026-12-09  
**Status:** IMPLEMENTED — planning and evidence architecture; NOT training or product validation

## 1. Executive scope
This document consolidates the six authoritative products and the twelve canonical research directions P01–P12 recovered from the existing PUI89 Twelve-Workstream Research Execution Blueprint. The attached 72-cell CSV records each product against every research topic. It is an applicability matrix, **not** a claim that PUI89 has 72 papers or 72 trained models.

The canonical paper-to-product assignments remain:
- Coconut Harvest AI: P01–P02
- AI HOME: P03–P04
- PUI89 Sentinel: P05–P06
- AI NOMAD: P07–P08
- PUI89 AI Global SUV: P09–P10
- PUI89 AI Step-Through Scooter: P11–P12

P08's working direction is wheel–terrain interaction and mobility-failure prediction. Its exact original Paper 2 title remains **NOT RECOVERED** and must not be invented.

## 2. Non-negotiable PUI89 operating rules
1. Commercial-use-only: each exact dataset version, underlying media asset, annotation, model weight, code and tool must have explicit commercial-use rights.
2. China-origin data may be considered when exact rights, provenance, privacy and integrity pass. China-origin or China-controlled models, weights, cloud/compute, hardware, sensors, SDKs, robotics platforms and technology dependencies are prohibited.
3. No Kaggle; no paid services, subscriptions, purchases or cloud GPU; no unapproved GitHub Actions.
4. No main-branch edits, merges, deployment, outreach, procurement or physical build without Founder approval. Work remains on feature branches and Draft PRs.
5. Status discipline: PROPOSED / SPECIFIED / IMPLEMENTED / TESTED / VALIDATED / HOLD / REJECT. A source lead is not an approved dataset; a code artifact is not a trained product model.
6. Public access, open-access publication, CC badge, or dataset catalogue entry does not by itself clear underlying video/image rights.
7. Shared AI Core is common infrastructure, not a seventh product. No direct model-to-actuator path; uncertainty, safety supervision and operator/human authority remain explicit.

## 3. Six product option packages

### Product C01 — Coconut Harvest AI
**Product boundary:** Ground-based crane/arm harvesting; no tree climbing. Target 0–30 m reach, with initial evidence subset 0–20 m. One lift/one cut for a whole bunch where geometry permits. Four maturity classes: Light Green, Dark Green, Yellow, Brown. The AI selects the pressed/selected bunch by observed maturity and operator selection; it does not select DNA/cultivars.

**AI capability options**
- Maturity: image-level, fruit-instance, bunch-level and mixed-bunch maturity distribution; output class probabilities, evidence regions and abstention.
- Perception: fruit/bunch detection, instance segmentation, occlusion reasoning, canopy/branch context and temporal association.
- 3D target: RGB-D/stereo/LiDAR fusion, camera calibration, bunch pose, stem/cut-point estimate, range/height and uncertainty.
- Harvest feasibility: arm-reach envelope, collision clearance, one-lift/one-cut feasibility and no-go geometry.
- Human interface: local built-in display with Yellow / Brown / Mixed / other approved selection choices; operator confirmation before cut; no phone app.
- Safety: exclusion zone, person/branch collision checks, emergency stop, force/torque limits, safe retreat and manual override.

**Sensor/data options:** Ground-level RGB video, calibrated RGB-D or stereo, optional NIR/multispectral as a separate modality; synchronized camera pose, arm joint state, orchard/tree/bunch IDs, height/range, lighting/weather and expert maturity labels.

**Best source leads:** UAVLitchi (orchard fruit-instance transfer, not coconut); Date Fruit Maturity Detection; MangoFruit and Mango distance-grouped datasets; CampanetaOrangeFruit (UAV multispectral transfer); AmodalAppleSize RGB-D (occlusion/size transfer); RawRipe (coconut raw/ripe subset is small and underlying source-image rights need review). The 2026 China-origin apple multi-stage dataset has conflicting licence evidence (Mendeley CC BY 4.0 vs article CC BY-NC): HOLD. None of these transfers supplies PUI89's four coconut maturity classes.

**First data collection option:** A rights-cleared orchard protocol with fixed and moving ground-camera views, tree/bunch IDs, four-stage expert labels, mixed-stage bunch labels, camera-to-bunch distance/height, blocked/partially visible examples, repeat observations and two-expert disagreement logs. Keep post-harvest images and internal flesh quality in a separate domain.

**P01 / P02 evidence:** P01 macro-F1, balanced accuracy, per-stage recall, confusion matrix, Brier/ECE, selective risk/coverage and subgroup performance. P02 AP by size/occlusion, count MAE, 3D position error, reachability precision/recall and uncertainty coverage. Split by orchard/tree/session, never random crops from the same tree across splits.

### Product S02 — PUI89 Sentinel
**Product boundary:** Quadruped all-terrain inspection dog. M4 focuses on balance, obstacle/terrain handling and recovery. No narcotics or X-ray screening. Avoid China-origin/control robot platforms and their SDKs/hardware.

**AI capability options**
- Terrain understanding: ground/obstacle segmentation, slope, loose/deformable surface, water/mud/sand/vegetation and traversability.
- Contact fusion: foot-contact/force, joint state, IMU, body pose, slip and gait phase.
- Stability: predict balance-loss precursors, confidence, safe stop, controlled recovery-state assessment.
- Inspection: detect infrastructure/industrial anomalies and environmental hazards; local operator evidence display.
- Navigation: local mapping, localization, route-risk map, safe return and loss-of-localization safe-hold.

**Sensor/data options:** RGB/stereo, depth, LiDAR, thermal where necessary, IMU, joint encoders, foot force/contact, motor current and synchronized ROS bag metadata.

**Best source leads:** QCAT (quadruped foot-force/contact and IMU; confirm current official CSIRO archive and CC BY 4.0); Husky UAL (six sequences, 5.8 km, ROS 2, LiDAR/stereo/IMU/RTK; wheeled transfer only); TartanGround (CC BY 4.0, 878 trajectories, >1.44M samples, multi-modal including quadruped; 17.9 TB full corpus and platform filtering required); GrandTour (150k images, 40k LiDAR clouds, 49+ environments; CC BY-SA legal review); SubT-MRS/AGT-CV remain licence/platform HOLD. ICRA 2026 LRC Arena uses Unitree A2 Pro and remains excluded/HOLD under the China-tech rule.

**First experiments:** Offline log replay; terrain segmentation and slip-risk prediction; sensor timestamp/calibration verification; staged low-speed test only after hazard analysis and Founder approval. Never test recovery by deliberately risking a fall.

**P05 / P06 evidence:** Terrain mIoU/F1, slip AUROC/AUPRC, prediction lead time, stability event recall, false safe-stop rate, recovery success in controlled simulation, calibration and worst-case subgroup performance. Split by robot, sequence, terrain site and collection session.

### Product H03 — AI HOME
**Product boundary:** Indoor common areas and kitchen-safety contexts only. No face identification, identity tracking, resident scoring, enforcement, private-room surveillance or remote camera activation. Privacy shutter and local built-in alerts; no phone app.

**AI capability options**
- Hazard ontology: spill, smoke/fire cues, unattended heat source, fallen object, blocked exit, unusual appliance state and other explicitly approved hazards.
- Identity-free perception: retain hazard features and scene geometry; suppress or discard unnecessary identity-bearing imagery; no identity embeddings.
- Sensor fusion: RGB + depth + thermal; optional acoustic signal only after privacy review.
- Human-aware navigation: occupancy and motion envelope without identity; uncertainty-triggered safe-hold; human supervisor.
- Local operations: on-device inference, local display/alerts, audit log with minimal retention and manual camera shutter.

**Data options:** Consented staged common-area/kitchen scenes, controlled non-identifying actors, synthetic scenario variants for test development, privacy masks, hazard annotations and event timing. Existing general indoor datasets must be screened for commercial licence and privacy before use; ScanNet and MVTec AD are not cleared for commercial PUI89 training under their current restrictions.

**P03 / P04 evidence:** Hazard macro-F1/recall, false alarms per operating hour, privacy leakage/re-identification audit, retention footprint, latency, minimum human separation, intervention rate, safe-stop latency, false safe-holds and calibrated uncertainty. Split by building/site, scene and collection session.

### Product N04 — AI NOMAD
**Product boundary:** Upright suitcase-form AI Suitcase Companion & Personal-Safety Robot; four small wheels underneath; Deep Navy + Electric Cyan; approx. 35–40 L × 30–33 W × 35–40 H cm; empty-weight target 8–9 kg if feasible. Storage volume, battery, camera and alert hardware must coexist without compromising stability.

**AI capability options**
- Geometry: free-space segmentation, floor plane, curb/threshold/ramp/doorway geometry, clearance and footprint-aware route feasibility.
- Mobility: wheel odometry, IMU, wheel current/speed, slip/stuck prediction, payload-aware centre-of-mass estimate.
- Human-aware companion: relative-position/intent uncertainty, conservative following envelope, safe-hold and local alert.
- Personal safety: obstacle, fall/blocked path and proximity warnings; no remote camera activation.
- Localisation: visual-inertial/odometry fusion with explicit lost-localisation safe-stop.

**Sensor/data options:** RGB-D or stereo camera, compact LiDAR if mass/power budget permits, IMU, four wheel encoders/current sensing, payload/load sensor and local map.

**Best source leads:** Husky UAL and TartanGround for transferable mapping/geometry; GrandTour for multimodal terrain (CC BY-SA review); indoor data must be consented and rights-cleared. Simulated geometry can test the exact suitcase footprint but is not real-world validation.

**P07 / P08 evidence:** Free-space IoU, obstacle recall, clearance error, passability precision/recall, route success in simulation, wheel-slip/stuck AUROC/AUPRC, prediction lead time, state prediction error and false safe-stop rate. Split by building/site, floor type, obstacle geometry, payload and session.

### Product V05 — PUI89 AI Global SUV
**Product boundary:** Five-seat luxury, RWD-first Full HEV (not PHEV), target 700 mm wading, reliability/serviceability/all-terrain/luxury/sustainability. AI is advisory only; it must not autonomously steer, brake, accelerate or override the driver.

**AI capability options**
- Road scene: object/road/ego-lane/road-edge/traffic sign and road-condition perception.
- Temporal world model: fuse camera, radar, LiDAR, IMU/GNSS and vehicle signals to estimate hazard state and near-future evolution.
- Flood/all-terrain: waterline cues, water-depth interval, road passability uncertainty, underbody/air-intake risk advisory.
- Evidence-grounded reasoning: every warning links to visual/sensor evidence, confidence and explicit unknown state.
- ECHO-Safe: challenge missing, contradictory, occluded, stale or temporally inconsistent evidence; require abstention if unsupported.
- Driver interface: concise local warning, no enforcement or driver surveillance.

**Best source leads:** ZOD is a strong multimodal option (100k frames, 1,473 sequences, 29 drives, 14 European countries, camera/3 LiDAR/radar/GNSS/IMU/vehicle controls; CC BY-SA 4.0, legal review). CROWD structured index/annotations may be used under their own licence but not its underlying YouTube footage. nuScenes/nuImages default terms are non-commercial and therefore REJECT for training. NVIDIA PhysicalAI AV dataset is gated and restricted to internal AV development using NVIDIA technology; HOLD because it is not a general permissive licence and creates technology dependency. Flood-depth 2026 paper reports 13,752 renderings plus two 200-image evaluation sets; exact CC subtype and real-image provenance remain HOLD.

**P09 / P10 evidence:** Hazard detection/forecast AP, time-to-event error, depth MAE and interval coverage, Brier/ECE, selective risk/coverage, unsupported-claim rate, evidence attribution precision, challenge detection recall, compute overhead and robustness across day/night/weather/road types. Split by drive, vehicle, route, region and weather/time block.

### Product M06 — PUI89 AI Step-Through Scooter
**Product boundary:** Petrol-primary mild hybrid with electric assist (not EV); 20 cm flood target; durable/serviceable. AI provides rider advisory only; no autonomous throttle, braking or steering.

**AI capability options**
- Flood/wet-road perception: road waterline, depth interval, puddle extent, submerged edge/obstacle and OOD conditions.
- Rider/road interaction: front/rear/helmet camera only when lawfully collected; no unnecessary gaze or identity data.
- Dynamics: speed, wheel speed, acceleration, yaw, lean, brake/drive command, motor assist state and road condition.
- Hybrid predictor: physical two-wheeler dynamics plus learned residual; multi-horizon state/risk forecast with uncertainty.
- Warnings: conservative water-depth/risk advisory, false-safe minimization and explicit unknown/stop recommendation.

**Best source leads:** 2026 flood-depth dataset (13,752 renderings plus 200 real and 200 synthetic evaluation images; exact licence and real-source provenance HOLD); N-RDD2024 road-damage data from prior register (country-level and rights audit); CROWD structured annotations for taxonomy only, not YouTube videos. MOTOR is a direct two-wheeler match but CC BY-NC 4.0 and therefore REJECT for commercial training. nuScenes/nuImages are non-commercial and REJECT for training.

**P11 / P12 evidence:** Depth MAE/RMSE, interval coverage/width, hazard recall, false-safe rate, OOD AUROC, multi-horizon state MAE/RMSE, risk-event recall, warning lead time, calibration and robustness by rain/night/surface. Split by rider, vehicle, trip, route and weather; do not split adjacent frames across train/test.

## 4. Canonical twelve research options (P01–P12)
Each topic retains its recovered research direction and primary product. Methods below are candidates, not selected or approved model weights.

| ID | Canonical direction | Primary product | Method options | Required evidence |
|---|---|---|---|---|
| P01 | Grounded, uncertainty-aware four-stage coconut maturity assessment | Coconut | Expert-grounded four-class labels; visual/context/temporal fusion; evidence grounding; abstention | Four-stage confusion, macro-F1, calibration, selective risk; orchard/tree split |
| P02 | Multi-instance coconut detection/counting and 3D harvest-target localisation | Coconut | Instance detection/segmentation; multi-view association; RGB-D/stereo geometry; uncertainty propagation | AP, count MAE, 3D error, reachability; tree/session split |
| P03 | Privacy-preserving, identity-free indoor hazard perception | HOME | Hazard-specific visual/depth/thermal fusion; privacy transformation; identity-free features | Hazard recall, false alarms, privacy leakage and retention |
| P04 | Human-aware navigation and uncertainty-triggered safe-hold | HOME | Human occupancy/motion envelope; risk-conditioned planner; safe-hold trigger | Near-miss proxies, separation, interventions, safe-stop latency |
| P05 | Terrain/obstacle/slip-aware perception for quadruped locomotion | Sentinel | Terrain segmentation; exteroceptive + proprioceptive fusion; slip-risk estimator | Terrain mIoU, slip AUPRC, prediction lead time and calibration |
| P06 | Dynamic stability, balance-loss prediction and safe-recovery assessment | Sentinel | Temporal stability predictor; IMU/joint/contact fusion; safe recovery-state assessment | Event recall, warning horizon, false stop, controlled recovery success |
| P07 | Free-space geometry and traversability for compact four-wheel mobility | NOMAD | Floor/free-space segmentation; local elevation map; footprint-aware passability | Free-space IoU, clearance error, passability precision/recall |
| P08 | Wheel–terrain interaction and mobility-failure prediction (working direction only; original title NOT RECOVERED) | NOMAD | Physics-informed state model + learned residual; action-conditioned temporal predictor | Slip/stuck AUPRC, lead time, state error, false warnings |
| P09 | Evidence-grounded uncertainty-aware multimodal temporal world model for road hazards | SUV | Camera/radar/LiDAR/vehicle-signal fusion; temporal world state; unknown state | Forecast AP, time-to-event, calibration, selective risk |
| P10 | ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence | SUV | Bounded counterexample generation; evidence verifier; abstention | Unsupported-claim reduction, evidence attribution, challenge recall |
| P11 | Uncertainty-aware flood-hazard perception and water-depth estimation for rider risk/advisory | Scooter | Waterline/geometry; temporal sensor fusion; prediction intervals; OOD detector | Depth MAE, interval coverage, false-safe rate, OOD recall |
| P12 | Action-conditioned hybrid world models for predictive two-wheeler mobility | Scooter | Physical dynamics + learned residual; action-conditioned multi-horizon predictor | State prediction error, event recall, warning lead, calibration |

## 5. Full 72-cell applicability interpretation
The companion file `PUI89_72_PRODUCT_TOPIC_APPLICABILITY_MATRIX_V1.0.csv` contains all 6 × 12 = 72 product/topic intersections. Only the 12 primary assignments above are intended as canonical paper topics. Secondary intersections are transfer learning, Shared AI Core reuse, or supporting product requirements; "not core" does not mean the capability is forbidden. Do not create extra paper titles from the secondary cells without Founder approval.

## 6. Global source findings added in Wave 53
| Source | Product/topic relevance | Current decision |
|---|---|---|
| Zenseact Open Dataset (ZOD) | SUV P09/P10; road condition, lane, objects, radar/LiDAR/vehicle state | CONDITIONAL — CC BY-SA 4.0 legal review |
| Multi-stage Apple Dataset (Mendeley V4) | Coconut P01/P02 transfer only; maturity/occlusion | HOLD — conflicting CC BY 4.0 dataset listing vs CC BY-NC article |
| 2026 Flood Depth Estimation dataset | SUV P09; Scooter P11; flood depth | CONDITIONAL — exact licence and real-image provenance |
| NVIDIA PhysicalAI Autonomous Vehicles | SUV P09/P10 | HOLD — gated, NVIDIA-technology-purpose restriction |
| MOTOR two-wheeler dataset | Scooter P11/P12 | REJECT — CC BY-NC 4.0 |
| nuScenes / nuImages | SUV/Scooter transfer | REJECT for commercial training under default non-commercial terms |
| MVTec AD | HOME/Sentinel/NOMAD anomaly method transfer | REJECT — CC BY-NC-SA 4.0 |

Important source facts: ZOD reports 100k frames, 1,473 sequences and 29 drives with 3 LiDAR, radar, GNSS/IMU, vehicle signals and CC BY-SA 4.0; legal review remains necessary. NVIDIA's dataset agreement restricts use to internal AV/ADAS development using NVIDIA technology. MOTOR's Hugging Face card shows CC BY-NC 4.0. MVTec AD explicitly excludes commercial use. nuScenes states default free use is non-commercial. The Apple dataset's Mendeley V4 page says CC BY 4.0, while the associated 2026 article states CC BY-NC: HOLD until reconciled in writing.

## 7. Shared AI Core — common platform options
- **Data layer:** immutable source manifest, licence/provenance ledger, checksums, privacy scan, annotations, versioning, split registry and dataset cards.
- **Perception layer:** detection, instance/semantic segmentation, depth/geometry, tracking and visual evidence extraction.
- **Multimodal layer:** camera + depth/LiDAR + thermal/radar + IMU/odometry/vehicle state; time synchronisation and calibration.
- **State/world layer:** object/terrain/hazard state, temporal association, map/pose and explicit unknown state.
- **Uncertainty layer:** calibrated confidence, OOD detection, prediction intervals, selective prediction and abstention.
- **Safety layer:** risk envelope, human/operator authority, safe-hold, emergency stop, no model-to-actuator direct path.
- **Evaluation layer:** task-specific metrics, group/time/site split, leakage audit, confidence intervals, failure taxonomy and reproducibility.
- **Deployment layer:** local/offline inference, hardware-specific profiling only after non-China provenance and commercial rights checks; no cloud dependency assumed.

**Model family options (not approved weights):** compact convolutional/transformer encoders; open-vocabulary vision-language encoders; instance/semantic segmentation; depth and geometric estimation; temporal video encoders; multimodal late/early fusion; state-space/time-series models; physics-informed hybrid predictors; calibrated uncertainty/OOD heads. Exact model version, weights licence, training data, upstream origin, hardware/SDK dependencies and commercial terms must pass before selection. Do not use YOLO11 (AGPL), Apple MobileViT weights (non-commercial), or LLVIP.

## 8. Common experiment design and gates
- Data split: orchard by tree/orchard/session; robots by site/terrain/robot/sequence; indoor by building/session; road by route/vehicle/drive/region; rider by participant/trip/vehicle. Keep temporal neighbours in one split.
- Baselines: simple rules/geometry; conventional supervised model; multimodal model; uncertainty-aware model; strongest rights-cleared published baseline.
- Metrics: task metrics plus calibration (Brier/ECE), selective risk/coverage, confidence intervals, worst-case subgroup analysis and failure taxonomy.
- Statistics: preregister primary hypothesis and metrics; bootstrap confidence intervals grouped at source unit; paired comparison where appropriate; report negative results and ablations.
- Annotation: written ontology, independent double-label subset, adjudication, inter-rater agreement and label provenance.
- G0 scope/title; G1 commercial rights/privacy; G2 non-China origin/control; G3 safety; G4 reproducible technical evaluation; G5 product-context evidence; G6 commercial readiness.
- Training starts only after exact files are lawfully acquired at no cost, inspected, approved and matched to the task. No current evidence authorises binary downloads or training from this planning document.

## 9. Wave 53 evidence boundary
- Full product/topic matrix created: 72 rows.
- Canonical research workstreams preserved: 12.
- New source candidates added: 7 (including HOLD/REJECT records).
- Binary datasets downloaded/ingested in this wave: 0.
- Archive/privacy/integrity/annotation scans in this wave: 0.
- Model training, test, validation and evaluation runs in this wave: 0.
- No paid services, purchases, cloud GPU, GitHub Actions, merge or deployment.
- Documentation and register only; Draft PR for Founder review.

## 10. Primary references
- ZOD official dataset: https://zod.zenseact.com/
- Apple maturity dataset V4: https://data.mendeley.com/datasets/gfcmdbvw65/4
- Apple 2026 article: https://pmc.ncbi.nlm.nih.gov/articles/PMC13226782/
- Flood depth dataset article: https://doi.org/10.1016/j.ijdrr.2026.106541
- NVIDIA PhysicalAI AV card and agreement: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- MOTOR dataset: https://huggingface.co/datasets/varunpaturkar/MOTOR
- nuScenes official terms: https://www.nuscenes.org/
- MVTec AD official terms: https://www.mvtec.com/research-teaching/datasets/mvtec-ad
- TartanGround official site: https://tartanair.org/tartanground/index.html
- Husky UAL official dataset: https://w3.ual.es/~jlblanco/datasets/husky-ual-lidar-inertial-dataset/
- GrandTour official dataset: https://grand-tour.leggedrobotics.com/
