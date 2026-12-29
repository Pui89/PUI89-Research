# PUI89 — Preliminary Literature and Patent Collision Audit (All 12 Topics)
**Date:** 29 December 2026  
**Repository:** `Pui89/PUI89-Research`  
**Branch:** `q1-12-topic-implementation-sprint-2026-12-29`  
**Evidence class:** public-source targeted search leads; not a systematic review or legal opinion  
**Decision:** all topics remain **NOVELTY HOLD**; no freedom-to-operate (FTO) or patentability conclusion.

## 1. Search scope and method

A targeted public-web search was performed on 29 December 2026 across publisher records, IEEE Xplore metadata, arXiv and Google Patents-indexed records. Search themes included each topic's core task, adjacent task names, recent 2024–2026 literature, and patent claim language. The search is a *lead-generation screen*, not a reproducible systematic review: it has not exhausted Scopus, Web of Science, IEEE Xplore, ACM DL, Crossref, OpenAlex, Espacenet, WIPO PATENTSCOPE, USPTO, EPO or national registers; not all full texts or prosecution histories were available.

The next full review must record exact search strings, date/time, database, filters, inclusion/exclusion decisions, duplicate families, full-text status, claim chart and searcher. Search by CPC/IPC and patent family, not only title keywords. Verify priority, family members, legal status, claims as granted/amended, cited prior art and jurisdictions in official registers.

## 2. Topic-level collision findings and narrowing decisions

### C01 — Coconut external-appearance groups
**Relevant literature leads**
- Mandava et al., “Identifying the maturity level of coconuts using deep learning algorithms,” *Materials Today: Proceedings* (2024), DOI: https://doi.org/10.1016/j.matpr.2023.09.071. Directly overlaps visual coconut maturity classification.
- Fu et al., “Integrated detection of coconut clusters and oriented leaves using improved YOLOv8n-obb for robotic harvesting,” *Computers and Electronics in Agriculture* (2025), DOI: https://doi.org/10.1016/j.compag.2025.109979. Overlaps coconut canopy appearance, detection and occlusion.
- “Coconut Bunch Intelligence System: Image-Based Maturity Classification and Nut Count Prediction” (IEEE conference, 2026), DOI: https://doi.org/10.1109/ICIPRoB69625.2026.11497814. Direct overlap with maturity-stage classification and bunch counting; dataset and human-annotation dependence require appraisal.
**Patent leads:** targeted title search did not establish a complete, verified patent family specific to the exact C01 appearance-group task. Search must extend to coconut maturity grading, fruit sorting, colour/texture grading and agricultural image classification claims.
**Narrowing:** do not claim novel coconut maturity classification. Restrict C01 to a strictly observable, externally defined appearance taxonomy with explicit UNKNOWN, deterministic synthetic labels, robustness to nuisance shifts, and shortcut/leakage controls. No biological maturity, cultivar, harvest readiness or quality inference.
**Status:** HOLD — close collision; contribution must be about rigorous label semantics/evaluation or a materially distinct task, not another maturity classifier.

### C02 — Coconut 3D localization
**Relevant literature leads**
- Fu et al., “Multi-target recognition and picking point location for intelligent coconut picking,” *Computers and Electronics in Agriculture* (2026), DOI: https://doi.org/10.1016/j.compag.2026.111429. Direct overlap with multi-target coconut perception and picking-point localization; reported segmentation and picking-point results make broad claims untenable.
- Fu et al. (2025), DOI: https://doi.org/10.1016/j.compag.2025.109979, overlaps canopy object detection and occlusion handling.
**Patent leads**
- CN122829842A, “Coconut picking robot control method and system based on image recognition” (published 2026): image-recognition-driven coconut picking robot; assess its claims and family.
- CN121890422A, “Coconut picking device and picking method thereof” (2026): robotic harvesting device with visual recognition and coordinated mechanisms; assess claim scope.
**Narrowing:** distinguish 3D metric localization from 2D detection and picking-point heuristics. Freeze camera calibration, coordinate frames, depth/triangulation assumptions and independent geometric reference. Do not claim picking success, reachability or collision-free motion.
**Status:** HOLD — close literature and patent collision; exact 3D localization estimand and evaluation conditions must be demonstrably distinct.

### S01 — Quadruped terrain/traversability assessment
**Relevant literature leads**
- Oh et al., “TRIP: Terrain Traversability Mapping With Risk-Aware Prediction for Enhanced Online Quadrupedal Robot Navigation” (2024), arXiv: https://arxiv.org/abs/2411.17134. Direct overlap with risk-aware quadruped traversability mapping.
- Bricarello et al., “Experience-Driven Continual Learning of Terrain Traversability for Quadruped Robots” (2026), arXiv: https://arxiv.org/abs/2609.39755. Overlaps terrain–robot interaction prediction, uncertainty and quadruped deployment.
- “Slope-constrained global path planning for quadruped robots” (2026), DOI: https://doi.org/10.1007/s11370-026-00696-4. Overlaps slope/roll constraints and terrain-aware planning.
**Patent leads**
- US20250252306A1, “System and method for uncertainty-aware traversability estimation with optimum-fidelity scan data”: directly claims synthetic point-cloud generation, ML traversability features and uncertainty estimation.
- CN117519128A, “Path planning method and system for quadruped robot based on environmental traversability analysis”: geometric terrain passability, elevation maps and quadruped path planning.
**Narrowing:** condition every traversability target on a frozen robot embodiment, gait, payload, contact model and operating envelope. Evaluate false-safe probability, calibration, abstention and terrain-specific failures. Do not claim generic robot safety or safe traversal.
**Status:** HOLD — strong method and patent collisions; embodiment-conditioned, simulator-grounded risk evaluation may be a narrower research question, but novelty is unproven.

### S02 — Vibration source attribution / fault interpretation
**Relevant literature leads**
- Matania et al., “A systematic literature review of deep learning for vibration-based fault diagnosis of critical rotating machinery: Limitations and challenges,” *Journal of Sound and Vibration* (2024), DOI: https://doi.org/10.1016/j.jsv.2024.118562.
- Chen et al., “Review of intelligent fault diagnosis for rotating machinery under imperfect data conditions,” *Expert Systems with Applications* (2025), DOI: https://doi.org/10.1016/j.eswa.2025.127726.
- Yuan et al., “A fusion TFDAN-Based framework for rotating machinery fault diagnosis under noisy labels,” *Applied Acoustics* (2024), DOI: https://doi.org/10.1016/j.apacoust.2024.109940.
**Patent leads**
- US20240183737A1, “Rotary machine diagnostic device and rotary machine diagnostic method”: vibration-mode analysis for fault location/cause.
- WO2026100199A1, “Abnormality diagnosis device for rotary apparatus”: vibration sensing and equipment-specific diagnosis models.
- US7756649B2, “Method for fault detection and diagnosis of a rotary machine”: model-based vibration fault diagnosis.
**Narrowing:** the current topic title/scope conflict must be resolved before experiments: source attribution is not interchangeable with generic anomaly detection or fault classification. Define a small, identifiable source taxonomy, synchronized channels and simulator source ground truth; prove identifiability under mixtures and nuisance disturbances.
**Status:** HOLD — saturated adjacent field and unresolved estimand. No novelty claim.

### H01 — Identity-free occupancy from radio/signal sensing
**Relevant literature leads**
- Jung et al., “Implementing Wi-Fi CSI-based room-level occupancy Estimation: an experimental study in multi-zone residential environments,” *Journal of Building Engineering* (2025), DOI: https://doi.org/10.1016/j.jobe.2025.113155. Direct occupancy-estimation overlap in residential multi-zone settings.
- “An investigation of the private-attribute leakage in WiFi sensing,” *High-Confidence Computing* (2024), DOI: https://doi.org/10.1016/j.hcc.2024.100209. Demonstrates sensitive-attribute leakage from CSI.
- Chu et al., “Privacy-preserving WiFi sensing in WSNs via CSI obfuscation,” *Computers & Security* (2025), DOI: https://doi.org/10.1016/j.cose.2025.104594.
- Chu et al., “Defeating CSI obfuscation mechanisms: A study on unauthorized Wi-Fi Sensing in wireless sensor network,” *Computer Networks* (2025), DOI: https://doi.org/10.1016/j.comnet.2025.111208.
- Varga, “Mitigating Data Leakage in a WiFi CSI Benchmark for Human Action Recognition,” *Sensors* (2024), DOI: https://doi.org/10.3390/s24248201.
**Patent leads**
- WO2024210454A1, “Method and device for wi-fi based presence detection”: CSI filtering, motion/micro-motion and occupancy determination.
- US20240329227A1, “Wi-fi based human presence and motion detection”: CSI-based motion and continued-occupancy inference.
- WO2023059035A1 / EP4364439A1, “Presence detection and recognition with wi-fi”: CSI-based presence detection/recognition.
**Narrowing:** occupancy accuracy alone is not a contribution. Evaluate the privacy–utility frontier against explicit attacker models, including re-identification, cross-session linkage and sensitive-attribute inference; include environmental/device shift and split by subject/session/room. State the actual radio hardware and permitted data.
**Status:** HOLD — high overlap and substantial privacy leakage risk; “identity-free” must be demonstrated against attacks, not asserted from absence of face recognition.

### H02 — Sensor-health-aware home hazard evidence
**Relevant literature leads**
- Zhang et al., “Forecasting backdraft with multimodal method: Fusion of fire image and sensor data,” *Engineering Applications of Artificial Intelligence* (2024), DOI: https://doi.org/10.1016/j.engappai.2024.107939. Uses real full-scale fire experiments and multimodal fusion.
- Choi, “Development of a Multimodal Fire Detection Framework” (2025), DOI: https://doi.org/10.23153/AI-Science.2025.4.6.050. Adjacent sensor-fusion fire detection.
- “Reducing False Positives in Building Fire Detection Systems via Multiple Metal Oxide Sensors,” *IEEE Access* (2025), DOI: https://doi.org/10.1109/ACCESS.2025.3606584.
**Patent leads**
- US11579002B2 / US20220276080A1, “Sensor fusion for fire detection and air quality monitoring”: time-indexed multi-sensor fusion, emergency detection and false-alarm notification.
**Narrowing:** do not propose a replacement for certified smoke/fire/gas alarms. Focus, if justified, on evidence sufficiency under sensor faults/contradictions and safe abstention. Freeze supported hazard classes and fault matrix; compare single-sensor and simple rules; measure false negatives under compound sensor faults.
**Status:** HOLD — established fusion and patent claims; research question needs to be narrowed to fault-aware evidence validity and abstention.

### N01 — Luggage handling-event reconstruction
**Relevant literature leads**
- Bertocco et al., “Package Drops in Shipments with an Embedded ML-Enabled Measurement System” (IEEE I2MTC, 2025), DOI: https://doi.org/10.1109/I2MTC62753.2025.11079193. Directly detects still/moving/loading-unloading/fall states from IMU.
- “Detecting airport luggage dimensions through low-cost depth sensors,” *Journal of Air Transport Management* (2024), DOI: https://doi.org/10.1016/j.jairtraman.2024.102649. Adjacent luggage sensing, though not handling-event reconstruction.
**Patent leads:** targeted search returned luggage inertial-tag records including US12748941B2, “Electronic tags for weighing objects,” which describes accelerometer/impact/movement sensing on luggage. This is adjacent, not a verified event-reconstruction claim match. Search must include shock indicators, package-drop monitoring, baggage handling and transport-condition logging.
**Narrowing:** distinguish event reconstruction (event class, boundary, timing, impulse/kinematics) from drop detection and damage diagnosis. Freeze event ontology, contact model and synchronized sensor transforms; never infer damage to contents without independent inspection.
**Status:** HOLD — close event-detection overlap; contribution must exceed threshold-based or generic package-drop classification.

### N02 — Thermal/fan condition and cooling efficiency
**Relevant literature leads**
- Li et al., “Uncertainty-aware multi-modal axial fan fault diagnosis: fusion of acoustic fingerprinting with transformer-BiGRU-Bayesian architecture,” *Measurement* (2026), DOI: https://doi.org/10.1016/j.measurement.2025.119522. Direct axial-fan fault diagnosis and uncertainty.
- “Thermal fault detection of lithium-ion battery packs through an integrated physics and deep neural network based model” (2025), DOI: https://doi.org/10.1038/s44172-025-00409-2. Adjacent physics/residual thermal fault diagnosis, with experimentally validated fan-failure and airflow-blockage fault cases.
- “Detecting faults in the cooling systems by monitoring temperature and energy” (2024), DOI: https://doi.org/10.1186/s42162-024-00351-1. Real cooling-system operational anomaly detection with technician records.
**Patent leads**
- US7562537B2, “Method of determining cooling system effectiveness”: uses temperature trends before/after fan energization to assess fan effectiveness.
- US20040263341A1, “Airflow blockage detection apparatus for a permanent split-capacitor single-phase fan motor”: detects airflow blockage from electrical current differences.
- CN108131321A, axial fan stall fault monitoring system and method.
**Narrowing:** the current “fan efficiency/airflow obstruction/thermal model residual” scope must declare one estimand and demonstrate identifiability under ambient/workload variation. A model residual is not a diagnosis until validated on measured hardware with calibrated thermal and airflow references.
**Status:** HOLD — substantial adjacent literature and patent claims; no novelty or fan-condition performance claim.

### V01 — Vehicle road/water geometry and flood depth
**Relevant literature leads**
- Zamanizadeh et al., “Depth estimation in urban flooding using surveillance cameras and high-resolution LiDAR data,” *Environmental Modelling & Software* (2025), DOI: https://doi.org/10.1016/j.envsoft.2025.106572. Direct street-level camera calibration + LiDAR DEM flood-depth estimation, with ground-truth validation.
- Recent autonomous-vehicle adverse-weather reviews identify camera/LiDAR degradation in rain, fog, glare and reflective surfaces; use these as context, not as a direct method comparator.
**Patent leads**
- US20250033658A1 / US12384399B2, “Floodwater risk assessment system for a vehicle”: camera + time-of-flight sensing, flood depth and flow-speed risk.
- US12528488B2, “Systems and methods for performing remedial actions when a road is flooded”: camera/object geometry used to estimate road fluid depth and trigger vehicle actions.
- US10300852B2 / US20160196656, “Water depth estimation apparatus and method”: vehicle-mounted light source and camera estimate surrounding water depth.
- JP2025081135A, “Depth Measurement System”: compares vehicle imagery under flooded and normal conditions to estimate flood depth.
- CN116494906B, “Vehicle wading warning method, system and vehicle”: sensor fusion for water-depth prediction and wading assessment.
**Narrowing:** direct overlap makes broad camera-based flood-depth novelty untenable. Identify a distinct sensor configuration, calibration/uncertainty problem, viewpoint or operational domain and compare with DEM/LiDAR/camera geometry baselines. No safe-crossing or wading authorization claim.
**Status:** HOLD — very high patent and literature collision; claim-chart review is mandatory.

### V02 — Asynchronous multimodal vehicle risk evidence
**Relevant literature leads**
- Existing autonomous-vehicle safety and sensor-fusion work covers asynchronous timestamps, latency, stale observations, uncertainty and fault handling. The targeted search did not yet isolate a single closest paper sufficient to establish a novelty gap. A systematic search must include event-time fusion, out-of-sequence measurements, stale-data detection, sensor dropout and risk-aware abstention.
**Patent leads:** targeted broad patent queries did not yield a sufficiently close, verified V02-specific family. This is not evidence of patent absence.
**Narrowing:** formulate the contribution as a testable evidence-validity/abstention policy under explicit asynchronous faults, not generic sensor fusion. Predefine clock offset, latency, jitter, reorder, duplication, staleness, contradiction and sensor-fault regimes. No vehicle-control authority.
**Status:** HOLD — prior-art coverage incomplete; novelty cannot be assessed yet.

### M01 — Scooter rider-view floodwater depth
**Relevant literature leads**
- Zamanizadeh et al. (2025), DOI: https://doi.org/10.1016/j.envsoft.2025.106572, is a direct adjacent camera-calibrated street flood-depth method using LiDAR DEM and independent GT.
**Patent leads:** US20250033658A1 / US12384399B2, US12528488B2, US10300852B2 / US20160196656 and JP2025081135A all overlap vehicle-mounted flood depth sensing. These are particularly relevant to M01 as well as V01.
**Narrowing:** do not claim first camera-based flood depth estimation. Define rider-view geometry under two-wheel pitch/roll and changing camera pose, with explicit calibration and independent depth reference. Evaluate abstention under reflection, turbidity, glare and hidden road boundaries. Never test by riding into dangerous floodwater.
**Status:** HOLD — direct method/patent collisions; the motorcycle-specific pose/uncertainty contribution is only a candidate gap.

### M02 — Two-wheel stability vs disturbance and sensor faults
**Relevant literature leads**
- “Lean angle estimation for single-track vehicles using inertial drift compensation” (2026), DOI: https://doi.org/10.1080/00423114.2026.2682933. Directly studies motorcycle roll/lean estimation with experimental validation.
- Motorcycle dynamics/stability-control literature already uses yaw rate, lateral acceleration, roll angle, steering, wheel speed and model-based comparisons; the task is not new at that level.
**Patent leads**
- WO2017200835A1 / US10435016B2 / EP3458345B1, “A system and method to stabilize motorcycles”: measures motorcycle dynamic state and compares it to a high-fidelity simulation model for stability assessment.
- US10023258B2, “Motorcycle having interactive lean control”: multiple IMUs and cross-sensor consistency/fault registration.
- US20220024429A1, motorcycle controller using wheel-speed, pressure and IMU inputs for stability control.
**Narrowing:** distinguish passive instability evidence from active stability control. Freeze a two-wheel dynamics model and parameters; evaluate whether the observations can distinguish road disturbance, sensor fault and incipient instability under unobservable/ambiguous cases. No actuation or road-safety claim.
**Status:** HOLD — close literature and patent claims; a narrow diagnostic discrimination problem may be investigable but requires claim-level comparison.

## 3. Portfolio-level decisions

1. **No topic is cleared as novel.** Every topic remains HOLD pending systematic search, full-text appraisal and claim-level comparison.
2. **Highest collision risk:** V01/M01 (floodwater depth sensing), H01 (Wi-Fi occupancy/privacy), C01/C02 (coconut visual classification/localization), S01 (traversability), M02 (motorcycle stability), H02 (multimodal fire detection).
3. **Highest scope ambiguity:** S02 (source attribution vs anomaly detection), N02 (fan efficiency vs airflow obstruction vs thermal residual), N01 (event reconstruction vs drop detection), V02 (generic fusion vs explicit asynchronous evidence validity).
4. **Synthetic-only design is not itself novelty.** It may support controlled method evaluation, but it does not establish sim-to-real validity or independent physical GT.
5. **Patent screen is not FTO.** Publicly indexed patents can be family duplicates, expired, pending, amended, jurisdiction-limited or incorrectly classified. Only a patent professional can provide legal FTO advice after jurisdiction-specific claim construction and family/prosecution review.
6. **China-origin policy:** China-origin patent documents are included as prior-art references because patent origin is not a dependency or hardware/model adoption. Their inclusion does not authorize using China-origin hardware, models, weights, cloud or compute.

## 4. Reproducible next-stage review protocol

For each topic:
- Run at least three database families: scholarly index/publisher databases, patent full-text databases, and citation chaining.
- Save query strings and timestamps; deduplicate DOI and patent family; classify each record as direct / adjacent / background.
- Obtain lawful full text where available; record unavailable/abstract-only status.
- Extract each closest work's problem, inputs, outputs, GT, dataset, split, baselines, metrics, operating domain, limitations and claims.
- Build a claim-to-prior-art matrix for each proposed PUI89 contribution.
- For each patent family, map each independent claim element to PUI89 design elements; verify family, status, jurisdiction and prosecution history in official registers.
- Revise or terminate a topic if no defensible contribution remains after comparison.

## 5. Evidence and integrity note

This document records public search leads found on 29 December 2026. It does not certify completeness, accuracy of patent legal status, novelty, patentability, ownership, freedom to operate, or Q1 suitability. Bibliographic metadata and all patent legal status must be rechecked before submission or product commercialization. Do not cite this targeted screen as a systematic review.
