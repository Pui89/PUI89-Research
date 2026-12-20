# PUI89 Shared AI Core — Model and Method Mapping for the 12 Research Topics

**Version:** 1.0  
**Date:** 2026-12-16  
**Status:** DOCUMENTED / PROPOSED. This document is a research-design and model-selection plan. It does not claim that models have been downloaded, approved, trained, tested, or validated.

## 1. Purpose and portfolio structure

PUI89 has six planned products and twelve research topics. Shared AI Core is common research infrastructure, not a seventh product. The twelve canonical topics are:

| Product | Topic | Canonical research focus |
|---|---|---|
| Coconut Harvest AI | C01 | Automatic Coconut Appearance-Group Classification under Visual Variations |
| Coconut Harvest AI | C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| PUI89 Sentinel | S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| PUI89 Sentinel | S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| AI HOME | H01 | Privacy-Preserving Identity-Free Occupancy Estimation |
| AI HOME | H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| AI NOMAD | N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| AI NOMAD | N02 | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| PUI89 AI Global SUV | V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| PUI89 AI Global SUV | V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| AI Step-Through Scooter | M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| AI Step-Through Scooter | M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

The same model may be evaluated in more than one topic only when its input/output contract and task are compatible. Reuse of code or pretrained features does not transfer labels, evidence, performance claims, or validation status between topics.

## 2. Shared research methodology

Every topic follows the same evidence pipeline, with topic-specific generators, references, models and metrics:

1. **Define the question and claim boundary.** Freeze the hypothesis, variables, units, target definition and limitations before experiments.
2. **Generate synthetic scenarios.** Use procedural geometry, controlled rendering, simulation and declared sensor/noise models. Record versions, configuration, asset provenance and random seeds.
3. **Generate automatic ground truth.** Use only deterministic rules, analytic geometry, physics, simulator state, direct sensor measurements or traceable metadata.
4. **Validate the reference generator.** Test units, boundary cases, seed determinism, reference independence and UNKNOWN propagation. Where a target cannot be derived independently, label it UNKNOWN.
5. **Train/evaluate baselines.** Start with deterministic and conventional baselines before adding larger or more complex models.
6. **Compare candidate models and adaptation.** Use frozen inference or feature extraction first; use linear probing and LoRA only where technically supported and justified.
7. **Run robustness and statistical evaluation.** Include grouped splits, repeated seeds, ablations, calibration, OOD, missing-sensor and failure-case tests.
8. **Evaluate edge and safety behavior.** Measure latency and memory; keep safety-critical decisions local and fail-safe.
9. **Reproduce.** Archive manifests, hashes, configurations, commands, checkpoints, logs and metrics.

### Non-negotiable label policy

- No human annotation, manual correction, expert-created labels, AI/VLM-generated labels, pseudo-labels, clustering-derived labels or self-training labels.
- AI predictions are never ground truth.
- Permitted reference sources: deterministic scene geometry, analytic equations, physics constraints, simulator states, direct sensor measurements and traceable metadata.
- Preserve SYNTHETIC, SIMULATED_SENSOR, THIRD_PARTY_REAL and PUI89_HARDWARE evidence as separate strata.
- Unsupported or ambiguous targets remain UNKNOWN/ABSTAIN and are excluded from metrics that require a known reference.
- Never claim real-world, biological, hardware-safety or field validation from synthetic-only experiments.

## 3. Shared AI Core model families

The following are candidates for screening, not an approved or installed inventory.

| Model family / candidate | Intended role | Important limitation |
|---|---|---|
| ResNet-18 | Small image-classification baseline | Baseline, not a universal perception solution |
| DINOv2 | General visual feature extraction; frozen-feature and fine-tuning comparisons | Check exact checkpoint, license, origin and compute needs |
| DETR | Object detection baseline | Measure accuracy/latency for the chosen resolution and hardware |
| D-FINE | Candidate object detector | Verify checkpoint license, architecture compatibility and runtime |
| OWLv2 | Open-vocabulary detection research comparison | Open-vocabulary outputs are predictions, never ground truth |
| SAM 2 | Promptable image/video segmentation | Segmentation masks from the model are predictions, not labels |
| Florence-2 | Vision-language and visual task comparison | Verify task suitability, license and model provenance |
| SmolVLM2 | Lightweight vision-language comparison | Not a replacement for calibrated geometric measurement |
| DPT / Depth Pro | Monocular depth-estimation candidates | Monocular depth may be relative or uncertain; metric depth requires calibration/reference |
| ByteTrack | Multi-object tracking baseline | Requires detector outputs and tracking evaluation protocol |
| Kalman Filter | State estimation and motion filtering baseline | Model assumptions and process/measurement noise must be declared |
| GRU | Time-series and temporal sequence baseline | Compare against simpler temporal/statistical baselines |
| Phi-4-mini, Granite 3.3 2B, Gemma 3 | Text/reasoning model candidates for evidence summaries and structured reasoning | Do not use language-model assertions as physical ground truth or safety authority |
| ACT, Diffusion Policy, SmolVLA | Research candidates for action-conditioned robotics policies in simulation | Simulation-only until separately tested; never bypass independent safety controls |

Model approval requires an exact model and checkpoint identifier, publisher and origin/control review, license and commercial-use review, AI-training/adaptation permission where relevant, dependency review, checksum, hardware profile and local runtime test. A family name alone is not sufficient for approval.

## 4. Topic-by-topic methods and model mapping

> **Canonical-scope correction (2026-12-20):** The table in Section 1 is authoritative. Older topic subsections below are legacy planning text and are superseded wherever their title, target, product, or scope conflicts with the canonical registry. In particular, AI NOMAD N01 is luggage handling-event reconstruction; N02 is thermal-model-residual cooling-degradation diagnosis and energy-aware control. Sentinel S02 is terrain-vibration/robot-anomaly separation; AI HOME H02 is multimodal home-hazard detection; SUV V02 is asynchronous multimodal vehicle-risk estimation with fault-aware abstention. The former V02 label “ECHO-Safe” is obsolete and must not be used.

### C01 — Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features

**Research question:** Can deterministic colour and texture features combined with temporal observations produce stable classification of four observable external-appearance groups across lighting and capture conditions?

**Method**
1. Generate procedural coconut appearances with controlled colour, surface texture, shape variation, illumination, shadow, viewpoint and occlusion.
2. Define four observable appearance groups from explicit measurable visual rules; do not equate these groups with biological maturity, internal quality or harvest readiness.
3. Export labels from the known procedural appearance parameters and deterministic colour/texture rules.
4. Create repeated observations of the same synthetic instance to form temporal sequences.
5. Compare image-only, engineered-feature and temporal approaches.
6. Test lighting shifts, background shifts, occlusion, camera changes and UNKNOWN/abstention behavior.

**Candidate models**
- ResNet-18: compact image-classification baseline.
- DINOv2: frozen visual representation and optional compatible fine-tuning comparison.
- GRU: temporal sequence model over per-frame features.
- Kalman Filter: optional smoothing of a tracked appearance-state estimate; not the classifier.
- Florence-2: optional exploratory visual representation comparison only, not a label source.

**Automatic reference:** procedural appearance parameters, calibrated colour values and deterministic texture descriptors. No human or AI labels.

**Metrics:** macro-F1, balanced accuracy, confusion matrix, calibration error, abstention coverage and cross-condition performance. Split by synthetic instance, scene, lighting family and seed.

**Novelty candidate:** counterfactual pairs that alter illumination or background while preserving the underlying appearance-group reference; test invariance and temporal consistency.

### C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization

**Research question:** How accurately can a vision/depth system detect coconut targets and estimate their 3D location, with calibrated uncertainty under occlusion and viewpoint changes?

**Method**
1. Generate synthetic tree, leaf, bunch and fruit geometry with known camera poses.
2. Render RGB and derive depth/visibility from scene geometry or a declared sensor model.
3. Export independent instance identity, 2D boxes, masks, 3D coordinates, range and visibility from scene state.
4. Compare single-view and calibrated multi-view localization.
5. Propagate calibration and depth uncertainty into target-location uncertainty.
6. Test dense clusters, partial visibility, leaf occlusion, range noise and calibration drift.

**Candidate models**
- DETR or D-FINE: object detection.
- DINOv2: visual feature extraction or detector backbone comparison where supported.
- SAM 2: predicted segmentation comparison; not a ground-truth source.
- DPT / Depth Pro: monocular-depth comparison, not a substitute for metric reference.
- OWLv2: optional open-vocabulary detector comparison.
- Kalman Filter: temporal target tracking and state estimation.
- Calibrated multi-view geometry / RGB-D geometry: essential non-neural reference and baseline.

**Automatic reference:** known 3D scene coordinates, camera calibration, ray-cast depth, visibility and geometric transforms.

**Metrics:** detection AP, range MAE/RMSE, 3D localization error, uncertainty calibration, failure under occlusion and edge latency.

**Novelty candidate:** uncertainty propagation from image detection and depth to the final 3D harvest-target coordinate. Simulated reachability is not proof of physical cutting safety.

### S01 — Automatic Terrain Perception and Uncertainty-Aware Traversability Assessment for Quadruped Inspection Robots

**Research question:** Can multimodal terrain perception estimate traversability while identifying conditions where evidence is insufficient?

**Method**
1. Generate parametric terrain meshes: flat ground, slopes, rocks, steps, rough surfaces, loose material and obstacles.
2. Generate RGB, depth, point clouds and simulated IMU/joint/foot-contact measurements with declared noise.
3. Derive slope, roughness, step height, obstacle clearance, support geometry and friction parameters from the scene/physics state.
4. Compare visual, depth, LiDAR-like geometry and multimodal fusion.
5. Predict traversability and uncertainty; abstain on out-of-range or ambiguous terrain.
6. Test sensor dropout, noise, occlusion, lighting, terrain shifts and unseen scene families.

**Candidate models**
- DINOv2: visual terrain features.
- DPT / Depth Pro: depth prediction comparison.
- DETR / D-FINE: obstacle detection.
- SAM 2: terrain/obstacle segmentation comparison.
- Kalman Filter: state estimation.
- GRU: optional temporal aggregation of sensor/terrain sequences.
- Geometric traversability and physics rules: mandatory interpretable baselines.

**Automatic reference:** terrain geometry, slope, roughness, obstacle clearance, support geometry and declared physics parameters.

**Metrics:** terrain macro-F1/IoU where applicable, traversability AUROC/AUPRC/F1, false-safe rate, calibration, abstention coverage and latency.

**Novelty candidate:** risk-aware traversability with explicit UNKNOWN decisions and cross-condition evaluation. Simulation does not establish physical quadruped capability.

### S02 — Balance-Loss Prediction and Recovery-State Assessment

**Research question:** Can time-series body, joint and contact measurements predict balance-loss events and identify recovery states before failure?

**Method**
1. Simulate a quadruped with documented mass, centre-of-mass, joint and contact parameters.
2. Apply controlled disturbances, slope changes, payload shifts and sensor delays.
3. Export body orientation, angular velocity, joint state, foot contact, support polygon and stability margin from simulator/analytic state.
4. Compare instantaneous thresholds with temporal models.
5. Evaluate warning lead time and recovery-state classification.
6. Test parameter shifts, missing sensors, actuator limits and unseen disturbances.

**Candidate models**
- Threshold/physics baseline: stability margin and support-polygon rules.
- GRU: temporal IMU/joint/contact modelling.
- Kalman Filter: state estimation and noise filtering.
- Temporal forecasting: warning horizon comparison.
- ACT / Diffusion Policy: optional action-sequence research in simulation only, after a separately specified safe simulator protocol.

**Automatic reference:** simulator body state, angular velocity, joint state, foot contact and deterministic balance/recovery events.

**Metrics:** event precision/recall/F1, warning lead time, state prediction error, recovery-state accuracy, false alarm and safe-stop rate.

**Novelty candidate:** compare early-warning value from individual sensors versus synchronized multimodal state. No hardware recovery claim without controlled hardware experiments.

### H01 — Identity-Free Perception in Common Residential Areas

**Research question:** Can common-area occupancy and hazard perception work without identifying or profiling residents?

**Method**
1. Generate synthetic indoor common areas and non-identifying occupancy proxies.
2. Generate object and obstacle configurations, occlusions and lighting changes.
3. Export occupancy, object geometry, location and visibility directly from scene state.
4. Compare detection, segmentation and tracking pipelines.
5. Test privacy leakage, identity-bearing visual details and robustness under occlusion.
6. Keep the system limited to environmental state; exclude face recognition and resident profiling.

**Candidate models**
- DETR / D-FINE: object detection.
- DINOv2: visual features.
- SAM 2: region segmentation.
- ByteTrack: object/occupancy-proxy tracking where appropriate.
- Kalman Filter: trajectory smoothing and state estimation.

**Automatic reference:** object location, occupancy proxy geometry, occlusion and scene-state metadata.

**Metrics:** detection AP, segmentation IoU, occupancy precision/recall, tracking metrics, false alarms and privacy-leakage tests.

**Novelty candidate:** identity-free environmental monitoring with explicit privacy-risk evaluation. Synthetic privacy tests do not establish privacy compliance in real residences.

### H02 — Uncertainty-Aware Human-Aware Indoor Navigation and Safe-Hold

**Research question:** Can an indoor navigation system estimate clearance and collision risk near people/obstacles, and enter safe-hold when perception or intent evidence is insufficient?

**Method**
1. Generate indoor maps, robot footprints, doors, corridors, moving occupancy proxies and obstacle trajectories.
2. Derive routes, clearance, collision events and time-to-collision from simulator geometry.
3. Compare map/geometry planning with perception-assisted planning.
4. Add uncertainty thresholds and deterministic safe-hold rules.
5. Test blocked paths, crossing trajectories, occlusion, sensor dropout and map mismatch.
6. Evaluate in simulation before any controlled physical test.

**Candidate models**
- DINOv2: visual features.
- DETR / D-FINE: person-proxy and obstacle detection.
- SAM 2: segmentation.
- DPT / Depth Pro: depth comparison.
- ByteTrack: temporal tracking.
- Kalman Filter: motion-state estimation.
- GRU: optional trajectory forecasting.
- SmolVLA / ACT / Diffusion Policy: optional simulated action-policy comparisons only; local safety supervisor remains independent.

**Automatic reference:** robot and occupancy-proxy positions, route geometry, clearance, collision and deterministic safe-hold state.

**Metrics:** navigation success, collision rate, minimum clearance, near-miss rate, safe-hold precision/recall, false safe-go and latency.

**Novelty candidate:** uncertainty-triggered safe-hold with explicit separation between learned perception and deterministic safety constraints.

### N01 — DEPRECATED LEGACY SCOPE: Wheel-Terrain Interaction and Slip Estimation

**Research question:** Can wheel, body-motion and optional visual measurements estimate slip under changing terrain and payload?

**Method**
1. Generate four-wheel mobile-platform scenarios with wheel radius, mass, payload, slope, friction and surface compliance.
2. Simulate wheel angular speed, body velocity, contact forces, motor current and IMU.
3. Calculate slip from declared wheel/ground-speed equations.
4. Compare wheel-only, IMU-only, fused and optional vision-assisted estimates.
5. Test friction shifts, payload changes, wheel-radius variation, sensor bias and time synchronization.

**Candidate models**
- Physics equation and wheel-odometry baseline.
- GRU: temporal wheel/IMU/current sequences.
- Kalman Filter: velocity and motion-state estimation.
- Sensor fusion: encoder + IMU + current, with camera/depth only when useful.
- DINOv2: optional surface appearance feature extractor; visual appearance is not a friction measurement.
- DPT / Depth Pro: optional geometry input where depth is relevant.

**Automatic reference:** wheel angular speed, body velocity, wheel radius, contact state and physics-derived slip ratio.

**Metrics:** slip MAE/RMSE, slip-event F1, odometry drift, robustness to load/surface shifts and edge latency.

**Novelty candidate:** physics-grounded slip estimation with explicit uncertainty under friction and payload domain shifts.


**Research question:** Can terrain geometry and vehicle state predict whether a compact four-wheel platform will pass, slip, stall or become immobilized?

**Method**
1. Generate terrain profiles including ramps, thresholds, curbs, gravel, grass-like geometry and wet/dry parameter regimes.
2. Simulate vehicle footprint, wheel-ground interaction, payload and motor limits.
3. Export free-space, clearance, slope, step dimensions, slip and mobility/failure state.
4. Compare geometry-only, physics-only, vision-based and fused prediction.
5. Test narrow passages, depth holes, unseen terrain, loading and sensor errors.

**Candidate models**
- Geometric footprint/clearance rules: baseline.
- DINOv2: terrain appearance features.
- DETR: obstacle detection.
- SAM 2: terrain/obstacle segmentation.
- DPT / Depth Pro: depth comparison.
- GRU: temporal mobility-risk prediction.
- Kalman Filter: state estimation.

**Automatic reference:** terrain geometry, slope, friction/compliance parameters, footprint clearance and simulator mobility/failure state.

**Metrics:** traversability F1/AP, failure-event F1, false-safe rate, slip/stuck recall, calibration and edge latency.

**Novelty candidate:** early mobility-failure prediction that combines footprint geometry with wheel-ground physics. Keep this four-wheel task distinct from Sentinel quadruped foot-ground dynamics.

### V01 — Evidence-Grounded Uncertainty-Aware Multimodal Temporal World Modelling for Road Hazards

**Research question:** Can multimodal temporal state estimation improve predictive road-hazard warnings while quantifying uncertainty and sensor disagreement?

**Method**
1. Generate road scenes and sequences with actors, obstacles, road geometry, weather and visibility variations.
2. Generate camera/range/vehicle-state observations with known synchronization and noise settings.
3. Export object states, trajectories, relative motion, road geometry and hazard-event timelines from simulator state.
4. Compare single-frame detection, tracking-based prediction and multimodal temporal modelling.
5. Calculate TTC and hazard transitions from declared geometry/dynamics.
6. Test weather shift, missing modalities, sensor disagreement, time misalignment and compound hazards.

**Candidate models**
- DETR / D-FINE: object detection.
- DINOv2: visual features.
- SAM 2: segmentation comparison.
- ByteTrack: tracking.
- DPT / Depth Pro: depth comparison.
- GRU: temporal prediction.
- Kalman Filter: motion estimation.
- Sensor fusion: camera + range + vehicle state.

**Automatic reference:** simulator actor states, trajectories, road geometry, relative motion, TTC and deterministic hazard events.

**Metrics:** event recall, warning lead time, TTC error, false alerts per simulated hour, calibration, sensor-dropout robustness and latency.

**Novelty candidate:** evidence-grounded temporal world modelling with explicit provenance and uncertainty. Output is advisory/warning only; no vehicle-control claim.

### V02 — DEPRECATED LEGACY SCOPE: ECHO-Safe Evidence-Conditioned Warnings

**Research question:** Can an evidence-checking layer reduce unsupported warnings by detecting missing, stale, contradictory or corrupted sensor evidence before issuing an alert?

**Method**
1. Generate evidence bundles with supporting, contradicting, missing, stale and corrupted measurements.
2. Define deterministic evidence sufficiency and contradiction rules independently of the models under test.
3. Run perception models and record their outputs as predictions only.
4. Compare single-model decisions, rule-based evidence checks and multimodal evidence fusion.
5. Evaluate WARN, HOLD and ABSTAIN outcomes across controlled evidence conditions.
6. Test adversarial sensor conflicts, timestamp mismatch, source corruption and out-of-distribution scenes.

**Candidate models**
- DINOv2: visual representation.
- DETR / D-FINE: object detection.
- SmolVLM2: optional visual evidence description/comparison.
- Phi-4-mini, Granite 3.3 2B or Gemma 3: optional structured evidence-summary/reasoning comparisons after license and capability screening.
- Calibration and abstention methods: confidence/reliability layer.
- Deterministic evidence rules: mandatory independent reference and safety boundary.

**Automatic reference:** generated sensor availability, noise, disagreement, timestamps, hazard state and predeclared evidence-sufficiency rules. Model/VLM answers must never generate the reference labels.

**Metrics:** unsupported-alert rate, missed-event rate, calibration error, abstention coverage/quality, contradiction detection and false warnings.

**Novelty candidate:** self-challenging evidence sufficiency evaluation. A language model must not be the sole safety judge or physical truth source.

### M01 — Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation

**Research question:** Can road/water geometry and multimodal observations estimate water depth with calibrated uncertainty under reflections, turbidity and poor visibility?

**Method**
1. Generate road profiles and water surfaces with known geometry, camera pose, lighting, turbidity and surface disturbance.
2. Render image/depth observations using documented assumptions.
3. Export water-surface and road-bed geometry plus analytic reference depth.
4. Compare image segmentation, depth estimation and geometry-based depth calculation.
5. Evaluate uncertainty when road-bed visibility or calibration is poor.
6. Test reflection, refraction approximations, turbidity, glare, night conditions and missing sensors.

**Candidate models**
- DINOv2: visual features.
- DETR / D-FINE: object and boundary detection.
- SAM 2: water-region segmentation comparison.
- DPT / Depth Pro: depth comparison, not sole metric-depth authority.
- SmolVLM2: optional scene-description comparison.
- Sensor fusion: camera + calibrated depth/range where available.
- Analytic road/water geometry: reference baseline.

**Automatic reference:** water-surface geometry, road-bed geometry, virtual gauge reference and analytic depth interval.

**Metrics:** water-region IoU, depth MAE/RMSE, uncertainty calibration, error under visibility loss and false-safe rate.

**Novelty candidate:** physics/geometry-grounded water-depth estimation with uncertainty intervals and abstention. Never infer safe riding depth from appearance alone.

### M02 — Action-Conditioned Hybrid World Models for Predictive Two-Wheeler Mobility

**Research question:** Does combining vehicle-dynamics equations with temporal learning improve prediction of two-wheeler state under changing road and rider inputs?

**Method**
1. Define a documented two-wheeler simulation model and parameter ranges.
2. Generate action-conditioned sequences with speed, steering, acceleration, braking, road profile and friction.
3. Export pose, velocity, acceleration, yaw/roll state and deterministic dynamics references.
4. Compare physics-only, learned temporal and hybrid residual models.
5. Evaluate multi-step prediction and uncertainty under parameter mismatch.
6. Test friction shifts, sensor delay, action extremes and unseen road profiles.

**Candidate models**
- Physics-based vehicle dynamics: primary baseline/reference.
- GRU: temporal state prediction.
- Kalman Filter: state estimation.
- Sensor fusion: IMU + vehicle telemetry.
- Hybrid residual model: learn residuals around the physics baseline.
- ACT / Diffusion Policy: optional action-sequence research in simulation only, not scooter control.

**Automatic reference:** simulator pose, velocity, acceleration, yaw rate, steering/action inputs and dynamics state.

**Metrics:** one-step and multi-step state MAE/RMSE, trajectory error, stability-event prediction, calibration and latency.

**Novelty candidate:** physics-informed action-conditioned world modelling with explicit model-mismatch evaluation. Research output is prediction/advisory only, not autonomous steering, throttle or braking.

## 5. LoRA / QLoRA adaptation protocol

LoRA is a parameter-efficient model-adaptation technique, not a standalone AI model and not an automatic requirement for every topic.

1. Establish a deterministic or conventional baseline.
2. Evaluate the selected pretrained model frozen.
3. Run a linear probe when the architecture exposes suitable features.
4. Test LoRA only if the exact architecture and implementation support it.
5. Consider QLoRA only when supported and feasible on approved local hardware.
6. Compare frozen, linear-probe and LoRA results on identical grouped splits.
7. Record exact base-model/checkpoint hash, license, adapter target modules, rank, alpha, dropout, quantization, seed, optimizer, steps, software versions, compute, RAM/VRAM, latency and output hashes.
8. Keep adapters topic-specific unless a controlled multi-task experiment demonstrates transfer without leakage or negative transfer.


Do not claim LoRA training until a real run, adapter artifact, configuration, logs and independent evaluation exist.

## 6. LoRaWAN, Edge AI and safety boundary

LoRaWAN is a communication technology, not an AI model and not the same as LoRA.

- Suitable LoRaWAN payloads: compact telemetry, device health, status summaries and short alerts where the use case and radio regulations permit.
- Unsuitable payloads: raw video, images, high-rate point clouds or high-bandwidth sensor streams.
- Test packet loss, delay, stale/out-of-order messages, clock drift, gateway loss and network outage.
- Do not use LoRaWAN as a real-time safety-control loop.
- Edge AI means inference on local/on-device compute. Measure latency, memory, thermal/power constraints and offline behavior.
- Safety-critical control, emergency stop and safe-state transitions must remain local and independent of wireless connectivity. Learned models may provide perception or advisory signals but must not bypass deterministic safety interlocks.

## 7. Shared evaluation protocol

Use topic-appropriate metrics, not one generic accuracy score for all tasks.

| Evaluation dimension | Candidate metrics |
|---|---|
| Classification | Accuracy, balanced accuracy, macro-F1, confusion matrix |
| Detection | AP/mAP, precision, recall |
| Segmentation | IoU, Dice |
| Depth / geometry | MAE, RMSE, 3D localization error |
| Tracking | IDF1, HOTA or suitable tracking metrics |
| Time-series prediction | MAE, RMSE, horizon-wise error |
| Event prediction | Event precision/recall/F1, warning lead time |
| Reliability | ECE/calibration, Brier score, abstention coverage, OOD detection |
| Safety-related simulation | False-safe rate, collision/near-miss rate, safe-hold accuracy |
| Runtime | Latency, throughput, RAM/VRAM, model size, power where measurable |
| Reproducibility | Seed variance, configuration hashes, data/split manifests and clean rerun |

### Experimental controls

- Split by scene, instance, sequence, route, environment and simulator seed; do not randomly split adjacent frames.
- Keep test manifests fixed before model selection.
- Include deterministic/physics baselines, frozen model, adaptation comparison and ablation.
- Include cross-condition, OOD, missing-sensor, noise, time-sync and failure-case tests as relevant.
- Report repeated-seed variation and confidence intervals where appropriate.
- Do not compare models using different data splits or different reference definitions.
- Keep synthetic and real evidence separate; no synthetic-only result is a real-world validation.

## 8. Model registry approval gates

For each exact checkpoint, record:
- Model name, version, publisher, repository and immutable revision.
- Origin and ownership/control review under PUI89's technology policy.
- Exact license and permission for commercial use, training and adaptation.
- Weight checksum and provenance.
- Dependencies, SDKs, runtime and platform origin/control.
- Input/output schema, supported tasks and known limitations.
- CPU/RAM/VRAM requirements and measured local inference latency.
- Security scan and reproducibility record.
- Decision: PROPOSED, DISCOVERED, SCREENED, APPROVED, IMPLEMENTED, TRAINED, TESTED or VALIDATED.

China-origin or China-controlled models/weights, hardware, sensors, compute, cloud, infrastructure and platform dependencies are excluded under PUI89 policy. Real images/videos/raw data may be considered from any country only after lawful file-level rights, commercial-use and AI-training rights, privacy, provenance and SHA-256 checks pass. No Kaggle, paid APIs/cloud/GPU, purchases or unapproved GitHub Actions.

## 9. Current implementation status and next steps

| Item | Status |
|---|---|
| Twelve canonical topic method/model mappings in this document | DOCUMENTED |
| Shared methodology and label restrictions | DOCUMENTED |
| Candidate model registry approval | NOT YET VERIFIED |
| Model downloads and checkpoint hashes | NOT YET VERIFIED |
| Synthetic generators and independent reference exporters | NOT YET VERIFIED |
| Automatic labels generated and validated | NOT YET VERIFIED |
| LoRA/QLoRA runs | NOT YET VERIFIED |
| LoRaWAN hardware/network deployment | NOT YET VERIFIED |
| Model training and inference for all topics | NOT YET VERIFIED |
| Independent evaluation and real-world validation | NOT YET VERIFIED |

**Recommended execution order:** first audit exact model licenses/origin and the existing repository registry; then implement deterministic synthetic/reference generators and tests; then run CPU-feasible baselines on one selected topic; only after baseline evidence should larger models or LoRA be considered. No training, download or hardware deployment is implied by this plan.

## 10. Research contribution statement

The shared contribution is not merely combining many model names. It is a reproducible, zero-human-labeling research protocol that links deterministic/physics-grounded references, topic-specific model comparisons, uncertainty and abstention, counterfactual and cross-condition tests, compute-aware adaptation, and explicit claim boundaries. Each paper must establish its own literature gap, hypothesis, baseline superiority or new insight, statistical evidence and limitations before any Q1 publication claim.


## 11. Current canonical N01 and N02 method addendum

### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data
- **Inputs:** synchronized IMU, orientation, contact/pressure, wheel/handling motion and optional camera-derived measurements; do not infer damage from impact alone.
- **Synthetic references:** rigid-body pose/velocity, contact state, applied forces, payload and deterministic lift/tilt/pull-roll/set-down/impact event rules.
- **Baselines:** threshold/event rules, IMU-only temporal model, multimodal fusion; evaluate event-boundary uncertainty and missing-modality behavior.
- **Stress tests:** payload, orientation, contact surface, handling sequence, sensor bias/dropout/delay and unseen luggage configurations.

### N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage
- **Inputs:** temperature sensors, workload/power telemetry, ambient conditions and fan/airflow state.
- **Synthetic references:** declared thermal-network equations, known heat inputs/boundary conditions, simulator state and deterministic injected cooling faults.
- **Baselines:** calibrated thermal model, residual thresholds, observer-only diagnosis and energy-aware control comparison.
- **Stress tests:** fan degradation/stall, blocked airflow, workload/ambient shifts, temperature-sensor bias/dropout and unseen device configurations.
- **Metrics:** residual error, cooling-fault precision/recall, diagnosis delay, temperature prediction/uncertainty coverage and energy-temperature trade-off.
- **Boundary:** no implementation, training, testing or physical validation is implied; novelty remains HOLD.
