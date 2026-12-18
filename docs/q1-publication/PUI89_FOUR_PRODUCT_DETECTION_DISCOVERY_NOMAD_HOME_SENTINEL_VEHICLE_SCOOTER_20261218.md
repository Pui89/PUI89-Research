# PUI89 product-specific detection discovery: NOMAD, AI HOME, Sentinel, SUV and Scooter

**Date:** 2026-12-18  
**Purpose:** Identify recent detection capabilities and collision risks for four PUI89 product families (with SUV and scooter treated separately).  
**Evidence level:** Recent primary abstracts, open papers, project records and patent records; targeted discovery, not exhaustive systematic reviews.  
**Decision:** Product capability opportunities identified; no new research topic receives Novelty PASS. Several broad ideas collide directly with recent work.

## Executive result

| Product | New detection directions surfaced | Collision level | Next decision |
|---|---|---|---|
| AI NOMAD | Handling-event recognition; lift/drag/impact/tamper; travel-context anomaly | Medium–high adjacent prior art | Investigate event ontology and non-identifying sensor-only observability |
| AI HOME | Identity-free occupancy; ambient activity; hazard/anomaly; correlated sensor outage/attack | Very high for generic occupancy/anomaly; narrower correlated-failure gap | Focus on evidence sufficiency under shared dependencies only if prior art clears |
| Sentinel | Pre-contact slip/traction/loading prediction; terrain-conditioned locomotion; continual adaptation | Very high | Do not repeat terrain classification/traversability; inspect unseen contact/condition identifiability only |
| SUV | Road hazard and vehicle-based flood depth; water/road risk | Very high | Reject generic flood-depth-from-vehicle-images |
| Scooter | Rider-specific road hazard and water/puddle risk; stability-aware hazard cost | Very high | Distinguish scooter dynamics from generic motorcycle ARAS; no novelty pass |

## 1. AI NOMAD — detection opportunities

### New evidence
- A 2025 smart suitcase prototype uses BLE RSSI and IMU heading for user following, wheel encoders for locking, and ToF lift detection with an alarm. This establishes prior art for following and simple lift/theft detection.
- A 2026 airport operations paper reports real-world passenger-flow monitoring using privacy-compliant thermal sensors and service robots. This is adjacent to travel-environment perception, not suitcase event reconstruction.
- A 2026 airport-security framework combines X-ray baggage prohibited-item detection, video behavioural anomaly detection, and IoT environmental anomaly sensing. This is security-screening prior art, not proof of non-identifying suitcase sensor event reconstruction.
- A 2026 vehicle-trunk monitoring patent describes pressure, temperature, IR distance, camera and anti-theft sensors for baggage removal, door state, intrusion and temperature anomalies.

### Candidate detection functions (product engineering, not novelty claims)
- Handling event: lift, set-down, tilt, drop/impact, drag, wheel roll, prolonged stillness, open/close, and unusual movement while unattended.
- Sensor-only event reconstruction using IMU, wheel encoder, pressure/load and latch/contact states, without identity or continuous camera capture.
- Distinguish normal handling by owner/porter/transport conveyor from unattended movement or impact only when the available sensors make the event identifiable; otherwise output UNKNOWN/INSUFFICIENT EVIDENCE.
- Context-aware travel hazard detection: stairs, escalators, platform gaps, crowd compression, curb transitions and unattended-luggage context; must not infer identity.

### Research disposition
Generic smart-luggage theft detection and lift alarms are not new. The possible residual is a formally defined, privacy-preserving event ontology with uncertainty and sensor-observability limits across transfer contexts (hand carry, conveyor, vehicle trunk, stairs, rolling). Needs targeted prior-art review and lawful benchmark availability before it can be a research candidate.

## 2. AI HOME — detection opportunities

### New evidence
- GAT-BiLSTM (Information Sciences, 5 Nov 2026) uses dynamic sensor graphs and temporal attention for smart-home anomaly detection, with semantic anomaly injection and sensor contribution explanations. This directly occupies generic spatiotemporal sensor anomaly detection and explainable sensor contribution.
- A 2026 systematic review of AI smart-home security explicitly discusses camera/PIR/network/audio outages, battery depletion, missing modalities, adversarially induced failures, and notes correlated failures are less studied than independent random failures.
- A 2026 privacy-preserving ambient sensing paper combines sparse mmWave radar, low-resolution thermal sensing and smart-plug telemetry for activities of daily living.
- A 2026 event-driven home-monitoring prototype uses stereo RGB, occupancy-triggered event acquisition, timestamp synchronization and privacy-aware local storage.
- Event-based machine vision work demonstrates low-bandwidth motion-centric occupancy sensing for privacy-friendly edge monitoring.

### Candidate detection functions
- Identity-free occupancy/presence and room-transition evidence, explicitly distinguishing presence from identity.
- Water leak, smoke/fire precursor, abnormal temperature, electrical-load anomaly, unusual vibration and unattended appliance risk.
- Sensor integrity: battery depletion, blocked field of view, stale timestamps, camera covered, PIR stuck, radar/thermal disagreement, network outage.
- Correlated failure detection where multiple sensors share power, network, timebase or environmental interference.
- Evidence sufficiency: HAZARD_SUPPORTED / NO_HAZARD_SUPPORTED / INSUFFICIENT_EVIDENCE, with abstention rather than unsupported alarm.

### Research disposition
Generic occupancy, multimodal anomaly detection, privacy-preserving ambient sensing and missing-modality fusion are crowded. A narrower common-dependency failure / evidence-sufficiency problem remains plausible but H02 currently has high collision risk and must not be reopened by renaming. Require a distinct measurable question and full-text comparison against GAT-BiLSTM, the 2026 review, dependency-aware conformal fusion, and smart-home safety papers.

## 3. Sentinel — quadruped robot detection

### New evidence
- “Experience-Driven Continual Learning of Terrain Traversability for Quadruped Robots” (arXiv:2609.39755, 30 Sep 2026) predicts planar foot slip, normal ground-reaction force, traction index, cost of transport and touchdown loading rate from pre-contact images; it estimates aleatoric/epistemic uncertainty and uses gated continual adaptation, with Go2 simulation and hardware evaluation.
- “Real-Time Terrain Recognition for Quadruped Robots Using Proprioceptive Sensors and Temporal Convolutional Networks” (Sensors 2026, 26(13), 4050) combines IMU/actuator feedback to classify terrain and estimate slip; it reports real-world experiments and embedded edge deployment.

### Candidate detection functions
- Pre-contact slip/traction risk prediction, foot loading and touchdown anomaly.
- Post-contact discrepancy: predicted vs measured slip, force, joint response and body motion.
- Terrain transition, loose/rolling substrate, mud/sand/rock/concrete and wet/metal surfaces; confidence conditioned on robot configuration, speed, gait and payload.
- Detect locomotion degradation or foot/actuator anomalies separately from terrain-induced vibration and slip.
- Continual adaptation with a gate that prevents a new terrain from degrading known-terrain performance.

### Research disposition
Generic terrain classification, traversability, slip estimation, proprioceptive terrain recognition and continual adaptation are already covered. Do not create another S01/S02 formulation. A possible residual is separating terrain-caused contact change from robot/actuator degradation under incomplete contact-force observability, but it needs a specific identifiability theorem/protocol and independent physics GT; currently only a research question.

## 4. SUV — road and flood hazard detection

### New evidence
- “Flood depth estimation using images of vehicles” (International Journal of Disaster Risk Reduction, Dec 2026) uses SAM3 vehicle segmentation and retrieval against 13,752 3D renderings; it evaluates 200 synthetic and 200 real images and reports MAE of 9.63 cm synthetic / 10.91 cm real. The real set uses human participant annotations. This is a direct collision with generic vehicle-image flood-depth estimation.
- “Mask-Guided Object Detection for Vehicle-Based Urban Floodwater-Level Recognition” (Water 2026) uses 3,110 crowdsourced flood images and vehicle submersion cues.
- “Vehicle-as-Flood-Gauge” (International Journal of Digital Earth, 27 Apr 2026) estimates inundation using wheel submersion cues from social-media images.
- “Vehicle Geometry-Aware Flooding Depth Estimation from Traffic Images” (IEEE Access 2026) is another direct vehicle-geometry flood-depth study.
- ROAD-6-Det / ROAD-DETR (2026) covers unexpected road hazards including accident vehicles, fallen trees, icy roads, oil spills, debris and surface water under adverse weather.
- RoadGuard (Dec 2026) combines mobile camera, GPS, accelerometer, gyroscope and speed for pothole/crack/speed-breaker detection and risk-aware routing.

### Candidate detection functions
- Road-surface hazards: potholes, debris, fallen objects, road-edge damage, standing water, low visibility and temporary obstacles.
- Vehicle-centric floodwater depth and road passability, but not generic image-only depth estimation.
- Vehicle-specific water-ingress / underbody / battery thermal or electrical hazard monitoring; needs clear sensors and safety boundaries.
- Sensor disagreement and uncertainty when camera, radar, wheel-speed, IMU and water-level cues conflict.

### Research disposition
Generic vehicle-based flood depth, wheel/vehicle submersion, surface-water hazard detection and broad road-hazard detection are crowded. SUV-specific water-ingress or underbody risk is only an engineering direction until sensor observability, datasets and prior art are checked. Do not claim it is novel.

## 5. AI Step-Through Scooter — rider and two-wheel detection

### New evidence
- “VLM-Based Advanced Rider Assistance System for Motorcycle Safety” (arXiv, May 2026) combines VLM semantic hazard reasoning with segmentation-based dense risk maps, including pothole severity, puddle slipperiness, size and depth, and motorcycle-specific stability implications.
- “A Proximity-Aware Framework for Enhancing Rider Safety Through Real-Time Road Hazard Detection” (IEEE 2026) uses camera object detection and speed-aware warning activation for two-wheelers.
- The December 2026 RoadGuard system detects potholes, cracks and speed breakers using smartphone camera and motion/GPS/speed signals.
- Flood-depth-from-vehicle-image research is extensive, but its vehicle reference geometry and stability assumptions do not automatically transfer to a small scooter wheelbase, rider mass shift, and two-wheel dynamics.

### Candidate detection functions
- Rider-view pothole, debris, road-edge, open-drain and water-puddle detection with distance/uncertainty.
- Water depth and current/flow hazard only when supported by a calibrated geometric/physical reference; camera appearance alone must not imply a safe crossing.
- Two-wheel stability risk under braking/turning, uneven traction, water, gravel, metal plates and side-slope.
- Distinguish road-surface hazard from rider maneuver/vehicle instability using IMU, wheel speed, steering angle and braking signals, if those sensors exist.
- Flood exposure alert and stop/avoid recommendation must be conservative; no automatic crossing or stability guarantee.

### Research disposition
Generic motorcycle ARAS, semantic hazard maps, puddle slipperiness, road hazard detection and vehicle-image flood depth are already occupied. A scooter-specific dynamics/ground-truth protocol may differ, but that alone is not novelty. A viable research gap would need independent two-wheel physics GT and strong motorcycle baselines; no such free, eligible, verified benchmark was established in this screen.

## 6. Cross-product detection architecture opportunity

The five products can share an engineering pattern without claiming one shared research contribution:
1. Detect observable event or hazard.
2. Estimate severity and uncertainty.
3. Check sensor health, timestamp quality and shared dependencies.
4. Decide whether evidence supports a conclusion.
5. Return supported / no support / insufficient evidence.
6. Trigger product-specific warning or safe fallback.

This is an architecture/product capability pattern, not a paper topic and not proof that a common model works across all products. The sensor inputs, ground truth, risk costs and validation must remain product-specific.

## 7. PUI89 decisions

- Do not promote any candidate to Novelty PASS.
- Keep existing canonical topic IDs/titles unchanged.
- Do not force one paper per product.
- Highest practical engineering value: NOMAD handling-event sensing; HOME evidence sufficiency and sensor-health; Sentinel contact/traction prediction; SUV road/water risk sensing; Scooter rider-specific stability-aware hazard assessment.
- Highest prior-art saturation: generic smart-home anomaly/occupancy, quadruped terrain recognition/slip, vehicle-based flood-depth, and motorcycle road-hazard maps.
- Potentially worth a deeper research audit: NOMAD non-identifying handling-event observability and HOME correlated sensor-dependency failures. These are not yet candidates.
- All China-origin/China-controlled model, weight, hardware, sensor, compute and platform exclusions remain in force. Do not adopt restricted sources just because they appear in a paper.

## 8. Execution boundary

Literature discovery only. No dataset download, rights approval, SHA-256 verification, simulator execution, code implementation, model training, experiments, validation, or physical testing. No paid resources, no Kaggle, no GitHub Actions, no merge, no deployment.
