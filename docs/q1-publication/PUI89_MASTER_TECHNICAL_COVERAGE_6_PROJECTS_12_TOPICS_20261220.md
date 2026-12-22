# PUI89 Master Technical Coverage — Six Projects × Twelve Research Topics

**Date:** 20 December 2026  
**Scope authority:** [Canonical 12-Topic Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)  
**Naming policy:** [Topic Naming and Scope Lock Policy](PUI89_TOPIC_NAMING_AND_SCOPE_LOCK_POLICY_20261219.md)  
**Automatic-label authority:** [Automatic Label Generation Standard](PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md)  
**Shared-core architecture:** [Unified 11-Stage Master Specification](SHARED_AI_CORE_11_STAGE_MASTER_SPEC.th.md)  
**Status:** DOCUMENTED / TECHNICAL DESIGN. This document does not approve model weights, clear third-party rights, claim training, or establish benchmark or physical-validation results.

> **Portfolio architecture:** One Shared AI Core, six product applications, twelve independent research topics. Shared AI Core is common infrastructure, not a seventh product. Each topic retains its own research question, data, label schema, model configuration, baselines, evaluation and validation evidence.

## 1. Purpose and governing rules

This document consolidates the technical coverage needed to design, implement and evaluate all twelve canonical research topics. It maps the topic-specific AI task, candidate model families, synthetic-data strategy, automatic ground-truth (GT) strategy, physics/geometry/sensor foundations, experimental controls and evaluation.

Mandatory controls:

1. Use the exact topic IDs and titles in the Canonical 12-Topic Registry.
2. Synthetic data is the common early-stage research strategy, but every topic requires its own generator, scenario factors, label schema and validity checks.
3. Automatic labels only: no human annotation, manual label correction, expert-created labels or AI pseudo-labels.
4. Permitted label sources are direct sensor measurements, calibrated geometry, deterministic rules, physics-based constraints and traceable metadata. Simulator-derived labels must be marked **SYNTHETIC/SIMULATED**.
5. AI predictions are never ground truth. Unsupported, ambiguous, conflicting or out-of-calibration cases become **UNKNOWN / ABSTAIN**.
6. Operational labels and independent evaluation references must be separate. A signal/rule cannot independently validate itself.
7. Keep synthetic, permitted real-data, hardware-in-the-loop and physical-field evidence separate.
8. Model names below are **candidates for evaluation**, not approved selections. Exact model revision, developer, origin/control, base-model lineage, weights hash, dependencies, licence, commercial-use rights and AI-training/adaptation rights must pass the PUI89 resource gate before use.
9. Use zero-cost resources only under the current programme constraints. No paid API, paid cloud/GPU, subscription, purchase or Kaggle.
10. Never promote a planned activity to IMPLEMENTED, TRAINED, TESTED or VALIDATED without the corresponding artefact and execution evidence.

## 2. Shared AI Core model and capability map

### 2.1 Candidate model families

| Candidate / family | Intended capability | Appropriate use in this portfolio | Important limitation / gate |
|---|---|---|---|
| DINOv2 | Visual feature representation and transfer features | Coconut appearance; terrain/road/scene representations; privacy-reviewed visual features | Not a task solution by itself; assess origin, licence, training-data provenance and commercial-use rights |
| CLIP | Image-text representation and similarity | Optional appearance/scene retrieval or text-conditioned evaluation support | Similarity score is not a calibrated classifier or ground truth |
| Florence-2 | Vision-language perception and visual task prompting | Optional visual descriptions/region proposals for Coconut and vehicle-scene research | Verify exact checkpoint, lineage, licence and output reliability; predictions cannot label training data |
| SmolVLM2 | Lightweight vision-language / multimodal reasoning candidate | Optional evidence summarisation for HOME, NOMAD and vehicle sensor-context research | Do not use as the numeric sensor-fusion engine or as a source of GT |
| Segmentation models (e.g. SAM-family or task-specific semantic/instance models) | Pixel masks and object/region boundaries | Coconut target geometry, terrain, occupancy-compatible regions, road/water and rider-view water | Proposal masks require deterministic/measurement-derived supervision; check model licence and suitability |
| Depth models (e.g. DPT / Depth Pro candidates) | Monocular relative-depth estimates | Supporting spatial features for orchard, terrain, indoor and road scenes | Monocular estimates are not metric GT; metric claims require calibrated depth/range references |
| Time-series models (TCN, temporal CNN, GRU/LSTM, Transformer, statistical/forecasting baselines) | Temporal patterns, event detection, sensor trends and anomalies | Sentinel vibration; HOME hazards; NOMAD handling/thermal; SUV asynchronous risk; Scooter stability | Choose the simplest fair baseline first; preserve timestamp, sampling-rate and sequence boundaries |
| Robotics / dynamics models and tools | Motion/state estimation, dynamics and physical constraints | Sentinel robot response; NOMAD rigid-body events; vehicle/two-wheel dynamics | Simulation and robotics software do not prove hardware behaviour; no direct actuation authority |
| Classical geometry / signal / statistical methods | Calibrated geometry, filtering, residuals and interpretable baselines | Required comparison methods across the portfolio | Must document units, calibration, assumptions and failure modes |

**Important distinction:** model families are reusable capabilities, not a mandatory stack. A topic may use a classical geometry or signal-processing method as its primary method and use a learned model only as a comparator. Do not force a VLM into a numerical sensor task.

### 2.2 Reusable AI Core services

- **Visual representation:** image feature extraction and visual embeddings.
- **Detection and segmentation:** object/region localization and masks.
- **Depth and 3D geometry:** camera calibration, depth, point clouds, coordinate transforms and reconstruction.
- **Temporal intelligence:** sequence windows, event boundaries, time-series features and temporal models.
- **Sensor intelligence:** freshness, health, calibration, quality, units, timestamps and missingness.
- **Multimodal fusion:** only where modalities are justified; single-modality baselines remain mandatory.
- **Physics-guided inference:** equations, constraints, residuals and simulator-derived state.
- **Reliability:** uncertainty calibration, OOD detection, sensor-fault handling, UNKNOWN and abstention.
- **Evidence records:** dataset/model hashes, provenance, rights, experiment configuration, logs and metrics.

Shared services must use versioned interfaces and topic-specific adapters. A shared component is not automatically valid for every product.

## 3. Six-project / twelve-topic model assignment

| Project | Topic | Primary AI / method candidates | Supporting capabilities |
|---|---|---|---|
| Coconut Harvest AI | C01 | DINOv2; classical colour/texture features; CNN/ViT baseline | CLIP optional similarity baseline; temporal consistency if sequence data justify it |
| Coconut Harvest AI | C02 | Detection + instance segmentation; calibrated RGB-D / multi-view geometry | DINOv2 features; depth candidate as an estimate only |
| PUI89 Sentinel | S01 | Geometry/physics traversability baseline; segmentation/depth; DINOv2 features | Robot-conditioned cost model; uncertainty/OOD |
| PUI89 Sentinel | S02 | Signal processing + time-series anomaly/attribution models | IMU/joint/contact fusion; physics-based residuals |
| AI HOME | H01 | Identity-minimising depth/range occupancy rules; temporal occupancy model | DINOv2 only if privacy leakage is independently tested; avoid identity-bearing features |
| AI HOME | H02 | Multisensor deterministic evidence fusion + time-series fault/hazard model | Sensor health, reliability weighting, UNKNOWN/abstention; SmolVLM2 optional for textual evidence summaries only |
| AI NOMAD | N01 | IMU time-series event classification and temporal segmentation | Rigid-body dynamics; robotics/state estimation |
| AI NOMAD | N02 | Thermal RC model + residual/anomaly detection + energy-aware control logic | Time-series model; sensor-fault detection; SmolVLM2 is optional and not required for numeric thermal estimation |
| PUI89 AI Global SUV | V01 | Road/water segmentation + calibrated geometry/depth | DINOv2 features; adverse-condition robustness; uncertainty |
| PUI89 AI Global SUV | V02 | Asynchronous temporal sensor fusion + risk estimation + abstention | Sensor health, event-time alignment, time-series/robotics state models |
| AI Step-Through Scooter | M01 | Water/road segmentation + camera geometry and calibrated depth | DINOv2 features; rider-view pitch compensation; uncertainty |
| AI Step-Through Scooter | M02 | Two-wheel dynamics + IMU time-series anomaly/residual model | Physics constraints; sensor-fault attribution; uncertainty/abstention |

These assignments are a **PROPOSED evaluation map**. The per-topic protocol and model registry must record exact candidates and selection rationale. No checkpoint is approved merely by appearing here.

## 4. Common synthetic-data and automatic-GT architecture

### 4.1 Synthetic-data methods

Use only methods relevant to the topic, selected and recorded per experiment:

- Procedural parameterized data and 3D scene generation.
- Physics-based simulation and known-state trajectory generation.
- Scenario-based generation and controlled factor variation.
- Parameter randomization and domain randomization.
- Sensor simulation with explicit sampling rate, units, noise and calibration assumptions.
- Noise, occlusion, missing-data, delay and fault injection.
- Boundary/edge-case and rare-event generation.
- Counterfactual pairs where one factor changes while other factors are held fixed.
- Controlled distribution shifts and held-out generator configurations.

Each sample must record topic ID, generator/version, seed, scenario parameters, simulator version, source asset IDs, coordinate frame, units, timestamp and synthetic/physical evidence class.

### 4.2 Automatic ground-truth sources

| Source class | Permitted examples | Required traceability |
|---|---|---|
| Sensor-derived | Calibrated IMU, LiDAR, depth, force, joint, wheel-speed, temperature, humidity, water gauge | Device, calibration, units, timestamp, quality and synchronization |
| Geometry-derived | 3D coordinates, camera projection, depth, slope, roughness, clearance, waterline | Geometry source, intrinsics/extrinsics, coordinate frames, transform version |
| Deterministic rules | Explicit appearance grouping, event boundary, threshold, hazard state | Rule ID/version, threshold rationale, boundary/UNKNOWN policy |
| Physics-derived | Rigid-body state, vibration response, thermal state, two-wheel dynamics | Equation/model version, parameters, assumptions and uncertainty |
| Metadata-derived | Simulator event time, session, capture state, known injected fault | Authoritative record, source ID and timestamp |

**No human annotation, manual label correction, expert labels or pseudo-labels.** A model output may be compared with GT, never used to create it. Where a real-world independent reference does not exist, report synthetic consistency or repeatability only; do not claim real-world accuracy.

### 4.3 Dataset integrity and leakage controls

- Verify file-level commercial-use and AI-training rights, privacy, provenance and technology-origin/control restrictions.
- Quarantine unreviewed assets; HOLD/REJECT assets cannot enter training.
- Generate SHA-256 hashes and preserve immutable source and derived-file relationships.
- Validate schema, units, calibration, timestamps, missing values, duplicates, label coverage and class/scenario distribution.
- Group splits by independent entities and sessions: orchard/tree, robot/site/mission, building/session, luggage/device/session, route/drive/vehicle and scooter/rider/session.
- Keep adjacent frames and measurements from the same event in one partition.
- Hold out generator parameters, environments and scenario families to test generalization.
- Keep operational labels and independent evaluation references in separate registries.

## 5. Topic-specific technical coverage

Each topic entry defines its own synthetic scenarios, automatic labels, AI candidates, non-AI foundations, experiments and metrics. All model entries remain candidates until rights and suitability are checked.

### 5.1 Coconut Harvest AI

#### C01 — Automatic Coconut Appearance-Group Classification under Visual Variations

**Research task:** classify four observable appearance groups under controlled visual variation. Do not claim biological maturity, internal quality or harvest readiness from appearance alone.

- **Synthetic data:** procedural coconut surface/shape/texture and four observable appearance groups; vary illumination, shadow, colour response, camera angle, distance, rotation, blur, resolution, partial occlusion and orchard/background context. Hold out object identities and generator parameter combinations.
- **Automatic GT:** versioned deterministic appearance-feature rules tied to declared group definitions, calibrated colour/texture parameters and generator metadata. Ambiguous boundaries or unsupported appearance become UNKNOWN. Synthetic GT must be marked SYNTHETIC.
- **AI:** DINOv2 visual representation; compare classical colour/texture features, SVM/RF, compact CNN and ViT-style baselines. CLIP may be evaluated as a similarity baseline, not as GT. Florence-2 is optional and not required for this classification problem.
- **Methods:** image classification, feature engineering, colour-space analysis, texture descriptors, augmentation, probability calibration and selective prediction.
- **Evaluation:** macro-F1, per-group precision/recall/F1, confusion matrix, calibration/Brier score where appropriate, UNKNOWN coverage, temporal consistency if sequence inputs are used, and robustness by lighting/viewpoint/blur/occlusion.
- **Ablations:** handcrafted vs learned features; RGB vs alternate colour spaces; texture on/off; augmentation on/off; frame-only vs temporal; abstention on/off.
- **Main validity risk:** if group boundaries cannot be generated without subjective visual judgement, do not invent labels; narrow the operational question or mark uncertain samples UNKNOWN.

#### C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction

- **Synthetic data:** procedural orchard scenes with trunk, branches, leaves, clusters and multiple coconuts; camera intrinsics/extrinsics and poses; multi-view RGB/depth; variable range, visibility, occlusion, lighting and sensor noise.
- **Automatic GT:** known 3D object geometry/transforms, camera calibration, depth buffer, projected boxes/masks, object centres, camera-to-object range, visibility and occlusion ratio. Fully occluded or geometrically ambiguous targets become UNKNOWN.
- **AI:** task-specific detector; segmentation model for instance masks; DINOv2 features as a representation candidate. Depth models may provide estimates but are not metric GT.
- **Methods:** intrinsic/extrinsic calibration, coordinate transforms, projection, triangulation, multi-view geometry, RGB-D alignment, point-cloud registration and uncertainty propagation.
- **Evaluation:** detection AP at declared IoU thresholds, mask IoU, 2D/3D localization error, range MAE/RMSE, reconstruction residual, calibration sensitivity, uncertainty coverage and performance by occlusion/range.
- **Ablations:** RGB vs RGB-D; single vs multi-view; detector only vs detector+geometry; measured synthetic depth vs estimated monocular depth; nominal vs perturbed calibration.
- **Boundary:** localization does not prove arm reachability or safe harvesting. Those require separate kinematics, collision and physical safety evidence.

### 5.2 PUI89 Sentinel

#### S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation

- **Synthetic data:** terrain meshes/height maps for concrete, soil, grass, gravel, rocks, slopes, steps, gaps and mixed surfaces; vary slope, roughness, friction, compliance, moisture, obstacle geometry, robot footprint, gait and sensor conditions.
- **Automatic GT:** terrain geometry, local slope/roughness/step height/clearance, simulated contact/support and physics-based traversability conditioned on declared robot geometry and gait constraints. Preserve unsafe-to-infer areas as UNKNOWN.
- **AI:** segmentation/depth candidates and DINOv2 visual features; geometry/physics baseline first; robot-conditioned cost or classification model; uncertainty/OOD estimation.
- **Methods:** point-cloud/height-map processing, plane fitting, terrain descriptors, contact/friction model, robot capability envelope, sensor calibration and optional RGB-depth-LiDAR fusion.
- **Evaluation:** terrain macro-F1, traversability AUROC/AUPRC, cost error, false-safe rate, false-unsafe rate, calibration, UNKNOWN coverage, unseen-terrain generalization and latency/memory on declared hardware.
- **Ablations:** geometry-only vs learned; RGB vs depth vs LiDAR; single sensor vs fusion; robot capability conditioning on/off; calibrated vs perturbed extrinsics.
- **Boundary:** simulator traversability is not proof that a physical robot can safely traverse that terrain.

#### S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies

- **Synthetic data:** terrain excitation and contact variations; robot/chassis dynamics; synchronized accelerometer/gyroscope, joint and contact signals where modeled; controlled mechanical fault injection and severity; combined terrain-plus-fault scenarios; noise, bias, dropout and sampling-rate variation.
- **Automatic GT:** simulator terrain excitation, dynamic state, injected fault type/severity, contact state and timestamps. Use known injection parameters and simulator state, not model predictions.
- **AI:** time-series anomaly/classification models (TCN, temporal CNN, GRU/LSTM or Transformer candidates); robotics/dynamics model; classical signal and residual baselines.
- **Methods:** signal quality checks, synchronization, filtering, time/frequency/time-frequency features, transfer/dynamic response models, physics residuals and multichannel attribution. FFT is optional where signal stationarity and sampling justify it.
- **Evaluation:** fault detection precision/recall/F1, terrain-vs-fault attribution accuracy, false alarms, detection delay, severity estimation, robustness to noise/dropout and unseen terrain/fault combinations.
- **Ablations:** threshold vs statistical features vs learned temporal model; physics residual on/off; sensor channels removed; terrain-only/fault-only/combined.
- **Boundary:** simulated fault separation does not establish diagnosis of a physical robot without instrumented reference trials.

### 5.3 AI HOME

#### H01 — Privacy-Preserving Identity-Free Occupancy Estimation

- **Synthetic data:** room geometry/layout, furniture and obstacles; empty/single/multiple occupancy; occupant positions and motion; depth/range/thermal/environmental observations; sensor placement, occlusion, noise and missing observations. Avoid generating identity attributes unless strictly needed for a documented privacy attack test.
- **Automatic GT:** simulator occupancy state/count and positions, deterministic room-zone membership, timestamps and sensor state. Store occupancy labels without personal identity.
- **AI:** identity-minimising geometry/range occupancy baseline; temporal occupancy model; depth model only if it improves task utility. DINOv2 is optional and must pass privacy-leakage testing before use. Do not assume an embedding is anonymous.
- **Methods:** spatial occupancy estimation, temporal state transitions, sensor fusion where justified, data minimization, representation-risk testing and UNKNOWN handling.
- **Evaluation:** occupancy precision/recall/F1, count MAE, missed/false occupancy, transition delay, layout generalization, identity leakage/linkability and task utility versus privacy.
- **Ablations:** depth-only vs multimodal; temporal vs frame-wise; feature minimization; privacy filter on/off; unseen layout and sensor-dropout tests.
- **Boundary:** no face recognition, identity inference, resident profiling or storage of identity-bearing features. Privacy claims require explicit attack/evaluation evidence.

#### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment

- **Synthetic data:** home scenarios with water leak/flood, temperature/heat, humidity, electrical/environmental hazards and normal states; vary hazard severity, sensor placement and response; inject bias, drift, stuck-at, dropout, stale, delay and contradictory sensor faults.
- **Automatic GT:** simulated physical hazard state/severity, sensor response, known fault type/parameters, timestamps and simulator metadata. Rule-derived evidence status is versioned; unsupported/conflicting evidence becomes UNKNOWN.
- **AI:** deterministic sensor/evidence fusion baseline; time-series hazard and sensor-fault models; SmolVLM2 only as an optional language/visual evidence summarizer, never as numeric GT or authoritative sensor fusion.
- **Methods:** sensor calibration/response models, sensor-health and freshness checks, temporal anomaly detection, reliability-aware fusion, conflict detection, fault-aware risk and abstention.
- **Evaluation:** hazard precision/recall/F1, false-safe and false-alarm rates, fault identification, detection delay, evidence completeness, conflict handling, calibration, missing-sensor robustness and UNKNOWN/abstention quality.
- **Ablations:** single sensor vs fusion; health-aware vs health-blind fusion; evidence rules on/off; each fault family; simultaneous hazard/fault scenarios.
- **Boundary:** simulated hazard recognition is not a certified home safety system. Sensor and hazard thresholds require independently measured references before real-world claims.

### 5.4 AI NOMAD

#### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data

- **Synthetic data:** rigid-body luggage geometry, mass/inertia and motion sequences for rolling, pulling, lifting, carrying, tilting, placement, contact and impact/drop; vary speed, surface, orientation, payload, sensor mounting, sampling rate, noise and missing/delayed samples.
- **Automatic GT:** simulator position/orientation/velocity/acceleration, contact state, known event type and event boundaries, impulse parameters, sensor transform and timestamps.
- **AI:** time-series event classifier and temporal segmentation model; compare thresholds, statistical features and classical state estimation; robotics/dynamics models support physical state reconstruction.
- **Methods:** IMU calibration, timestamp alignment, coordinate transforms, orientation estimation, filtering, windowing, sequence segmentation and boundary uncertainty.
- **Evaluation:** event macro-F1, per-event precision/recall, event-boundary start/end error, sequence reconstruction accuracy, detection delay, robustness to payload/surface/speed/noise/dropout and unseen sequences.
- **Ablations:** accelerometer vs gyro vs combined; threshold vs learned temporal model; orientation compensation on/off; nominal vs altered sampling rate.
- **Boundary:** an impact event is not proof of luggage damage or internal electronics failure.

#### N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage

- **Synthetic data:** thermal mass/capacity and resistance; heat sources and AI workload; ambient temperature; airflow/ventilation; passive heat sink; fan speed/performance and degradation; blocked airflow; temperature-sensor bias/drift; transient workloads and power.
- **Automatic GT:** simulator temperature states, heat input, thermal parameters, ambient conditions, fan/airflow state, injected degradation and sensor faults, power/energy and timestamps.
- **AI:** physics-based thermal RC model and residual analysis as primary interpretable baseline; time-series degradation/anomaly model as comparator; deterministic energy-aware fan control.
- **Methods:** heat-transfer/thermal RC modeling, parameter identifiability and sensitivity, residual analysis, fan-performance model, workload/ambient confounder analysis and sensor-fault detection.
- **Control concept:** passive heat sink; temperature sensing; low-noise brushless fan activated only when needed; variable-speed control; fan-failure detection; thermal safety mode and workload reduction. This is an approved design direction only, not a built or tested system.
- **Evaluation:** temperature MAE/RMSE, residual error, degradation detection F1, false alarms, detection delay, fan-failure detection, energy use, temperature overshoot, thermal constraint violations and control stability.
- **Ablations:** fixed threshold vs RC residual; fixed-speed vs variable-speed fan; passive-only vs active assist; sensor-fault-aware vs unaware; workload/ambient variation.
- **Boundary:** prove identifiability between cooling degradation, ambient change and workload before claiming reliable degradation diagnosis. Synthetic thermal results are not hardware thermal validation.

### 5.5 PUI89 AI Global SUV

#### V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions

- **Synthetic data:** vehicle-centric road geometry, road boundaries/surface, water regions and water levels; calibrated camera pose; rain, fog, low light, glare, reflection, wet surfaces, occlusion, motion blur and visibility variation.
- **Automatic GT:** scene geometry, road/water masks, water surface/depth where geometrically defined, camera intrinsics/extrinsics, vehicle pose, visibility and scenario metadata.
- **AI:** road/water semantic segmentation; depth/geometry candidates; DINOv2 visual features; detector only for defined objects/hazards. Monocular depth is an estimate, not metric truth.
- **Methods:** camera calibration, road-plane geometry, waterline/boundary estimation, depth reconstruction, adverse-weather augmentation, uncertainty and UNKNOWN.
- **Evaluation:** road/water IoU or Dice, per-class precision/recall, depth MAE/RMSE against known geometry, hazard detection precision/recall, false-safe rate, detection distance, calibration and adverse-condition generalization.
- **Ablations:** RGB vs RGB-D; segmentation-only vs geometry-assisted; depth model vs calibrated geometry; clean vs adverse conditions; uncertainty on/off.
- **Boundary:** this research provides perception/risk evidence only; it does not authorize autonomous steering, throttle or braking.

#### V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention

- **Synthetic data:** vehicle and hazard state with multiple sensor streams at distinct sampling rates; controlled timestamp offset/drift, latency, delay, stale data, dropout, bias, drift, sensor failure and contradictory observations.
- **Automatic GT:** simulator hazard/vehicle state, event time, each sensor sample time, injected timing/fault parameters and predeclared reference risk state. Do not derive risk GT from the model being evaluated.
- **AI:** event-time temporal fusion and risk estimation; compare single-modality, early-fusion and late-fusion baselines; time-series/robotics state models as candidates. SmolVLM2 is not required for numerical risk estimation.
- **Methods:** timestamp alignment, modality-specific calibration, freshness/health checks, event-time representation, cross-sensor consistency, uncertainty calibration and abstention policy.
- **Evaluation:** risk classification/estimation, calibration, false-safe/false-alarm, fault detection, warning delay, coverage-risk, justified abstention, stale/missing-data robustness and modality-wise results.
- **Ablations:** synchronous vs asynchronous; early vs late/event-time fusion; health-aware vs health-blind; abstention on/off; individual and combined fault families.
- **Boundary:** no autonomous vehicle control claim. Risk warnings remain advisory and require separate vehicle-level safety engineering.

### 5.6 AI Step-Through Scooter

#### M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment

- **Synthetic data:** rider-view camera and pose/pitch; road plane, slope and boundaries; water surface and depth; markings/scale references; reflection, glare, rain, lighting, visibility, motion and image noise.
- **Automatic GT:** known road/water geometry, water depth, camera intrinsics/extrinsics/pitch, scale references, segmentation masks and hazard metadata. Store units and camera-to-road transforms.
- **AI:** road/water segmentation and depth/geometry estimation; DINOv2 features as optional representation; deterministic geometric reconstruction and thresholds as essential baselines.
- **Methods:** camera calibration, pitch compensation, road-plane estimation, waterline geometry, scale recovery, depth uncertainty and rider-view hazard classification.
- **Evaluation:** water/road IoU, depth MAE/RMSE by depth range, pitch/scale sensitivity, hazard precision/recall/F1, false-safe rate, calibration and robustness under reflection/rain/low visibility.
- **Ablations:** pitch compensation on/off; known vs missing scale; segmentation-only vs geometry-assisted; clean vs reflective/rainy conditions.
- **Boundary:** image appearance alone cannot establish true water depth. Independent gauge/surveyed references are required for physical depth claims. No hazardous rider exposure for data collection.

#### M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults

- **Synthetic data:** two-wheel dynamics with mass/inertia, lean, steering, speed, acceleration/braking, road slope/roughness/turning and disturbances; IMU bias, drift, noise, dropout, timing errors and combined road-plus-sensor-fault cases.
- **Automatic GT:** simulator lean/steering/angular velocity/acceleration, vehicle state, stability/mobility state, road disturbance, injected sensor fault and event time.
- **AI:** physics-guided time-series residual/anomaly model; compare deterministic dynamics/threshold and conventional time-series baselines; robotics/dynamics models support state estimation.
- **Methods:** two-wheel vehicle dynamics, physical constraints, IMU calibration and synchronization, residual analysis, fault attribution, temporal anomaly detection and uncertainty/abstention.
- **Evaluation:** stability-state F1, fault detection and attribution, warning lead time/delay, false alarms, missed anomalies, robustness to speed/parameter shifts, calibration and UNKNOWN coverage.
- **Ablations:** physics residual on/off; sensor channels; fault separation on/off; nominal vs perturbed dynamics; road-only vs fault-only vs combined scenarios.
- **Boundary:** simulator stability labels do not establish safe real-vehicle operation. No autonomous throttle, steering or braking claim.

## 6. Required experiment and evaluation package for every topic

Every topic must implement and report the following, with task-specific metrics and justified exceptions:

1. **Research gap and contribution:** dated literature/patent search, closest-work comparison and falsifiable contribution claim.
2. **Hypotheses and protocol:** unit of analysis, scenarios, independent groups, primary outcomes and thresholds fixed before locked-test evaluation.
3. **Baselines:** deterministic/rule or geometry/physics baseline; conventional statistical/ML baseline; relevant learned baseline where justified.
4. **Fair comparison:** same data partitions, rights, compute disclosure and preprocessing; record exact model/configuration.
5. **Ablations:** remove or vary each proposed contribution (modality, temporal context, physics residual, calibration, uncertainty, fault handling).
6. **Robustness:** noise, missing data, sensor faults, domain shifts, unseen sites/scenarios and boundary cases.
7. **Uncertainty:** calibration, coverage-risk, selective risk and abstention/UNKNOWN performance where meaningful.
8. **Statistics:** confidence intervals, effect sizes and appropriate grouped/paired tests; avoid frame-level pseudo-replication.
9. **Efficiency:** actual device, runtime, p50/p95 latency where sample size supports it, throughput, peak memory and measured energy/power where possible.
10. **Failure analysis:** false-safe, false alarm, missed events, unknown cases, exclusions and protocol deviations.
11. **Reproducibility:** code/config versions, seeds, data/model hashes, environment, logs, split manifests and metric scripts.
12. **Independent validation:** reference measurements independent from operational label-generation logic; otherwise report consistency only.

## 7. Shared implementation interfaces and registries

The Shared AI Core should provide reusable, topic-agnostic interfaces while each topic supplies its own schema/configuration:

- **SyntheticScenarioSpec:** topic_id, generator_id/version, seed, factors, simulator version, units, coordinate frames and evidence_class.
- **GroundTruthRecord:** topic_id, sample_id, label_schema/version, value, method_type, source IDs/hashes, calibration, synchronization, rule/formula version, timestamp, uncertainty, unknown_reason and synthetic/physical flag.
- **DatasetManifest:** asset ID, provenance, licence, commercial-use permission, AI-training permission, privacy review, origin/control decision, SHA-256, modality, split and status.
- **ModelCard / ModelRegistry:** model ID, developer, exact revision, weight hash, lineage, origin/control, licence, allowed use, dependencies, compute requirements, selection status and known limitations.
- **ExperimentRecord:** topic ID, hypothesis, protocol version, seed, environment, hardware, model/data hashes, split, baselines, metrics, logs, failures and deviations.
- **ValidationRecord:** independent reference method, acceptance criteria, measured result, uncertainty, reviewer and evidence links.

A registry entry is not proof that an asset was downloaded, a licence was approved, a model was run or an experiment passed.

## 8. Status and approval matrix

| Item | Status at document creation |
|---|---|
| Canonical 6-project / 12-topic mapping | DOCUMENTED against the 19 Dec 2026 registry |
| Shared Synthetic Data strategy | APPROVED DIRECTION; topic-specific implementation/evidence tracked separately |
| Zero-human-label / zero-pseudo-label policy | APPROVED POLICY |
| Automatic-GT source framework | DOCUMENTED under approved policy; per-topic generator implementation tracked separately |
| Candidate AI model-to-topic map in this document | PROPOSED |
| Per-topic exact model/checkpoint approval | NOT YET APPROVED |
| Model licence, commercial-use and AI-training rights | NOT YET VERIFIED per exact resource |
| Dataset acquisition and file-level rights | NOT YET VERIFIED per asset |
| Model training/checkpoints | NOT CLAIMED by this document |
| Topic benchmark execution | NOT CLAIMED by this document |
| Physical product validation | NOT YET VERIFIED |

### Promotion rules

- **PROPOSED:** design or candidate only.
- **DISCOVERED:** exact source/model identified with traceable reference.
- **SCREENED:** scope, technical fit and initial provenance reviewed.
- **RIGHTS_APPROVED:** exact asset/model rights and origin/control gates passed.
- **IMPLEMENTED:** code/configuration exists and is linked to a reproducible commit.
- **TRAINED:** actual training run, checkpoint hash and logs exist.
- **TESTED:** actual test execution and outputs exist.
- **VALIDATED:** predefined acceptance criteria met against appropriate independent evidence.

No status promotion is inferred from this document.

## 9. Implementation order — maximum-speed, zero-cost

1. **Freeze canonical IDs and schemas:** generate a machine-readable 12-topic map from the canonical registry; reject stale IDs/titles.
2. **Complete topic-specific synthetic/GT vertical slices:** implement one minimal deterministic generator and validator per topic, beginning with the most executable topic; do not wait for all twelve to be complete before independent paper progress.
3. **Add dataset/model rights gates:** fail closed on missing commercial-use, AI-training, privacy, provenance or origin/control evidence.
4. **Run deterministic baselines first:** geometry, physics, rules and signal-processing baselines before expensive learned-model work.
5. **Evaluate model candidates selectively:** only use exact resources that pass rights and zero-cost constraints; record CPU/runtime feasibility.
6. **Execute locked synthetic experiments:** group-aware splits, held-out scenario families, ablations, robustness, uncertainty and failure analysis.
7. **Add physical evidence only when safe, lawful and affordable:** keep it separate from synthetic results; no purchase or paid service.
8. **Prepare manuscripts independently:** a topic may proceed when its own novelty, rights, methods, results and evidence are sufficient; do not block all papers on the slowest topic.

## 10. Related canonical references

- [Canonical 12-Topic Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)
- [Topic Naming and Scope Lock Policy](PUI89_TOPIC_NAMING_AND_SCOPE_LOCK_POLICY_20261219.md)
- [Automatic Label Generation Standard — 12 Topics](PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md)
- [Q1 Research Quality Standard](PUI89_Q1_RESEARCH_QUALITY_STANDARD_V1.0.md)
- [Six-Project Technology Baseline and Model Map](TECHNOLOGY_BASELINE_AND_MODEL_MAP.md)
- [Shared AI Core Unified 11-Stage Master Specification](SHARED_AI_CORE_11_STAGE_MASTER_SPEC.th.md)
- [Experiment Record Template](EXPERIMENT_RECORD_TEMPLATE.md)

---

**Final boundary:** This Master Technical Coverage is a consolidated design and governance reference. It does not certify novelty, Q1 journal ranking, model suitability, rights clearance, training, benchmark performance, product readiness, safety or physical validation.
