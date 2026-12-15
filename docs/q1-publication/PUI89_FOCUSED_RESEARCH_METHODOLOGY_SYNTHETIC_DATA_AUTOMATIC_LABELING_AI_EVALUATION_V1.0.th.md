# PUI89 Focused Research Methodology
## Synthetic Data + Automatic Ground-Truth Labeling + AI Model Evaluation
**Version:** 1.0  
**Status:** IMPLEMENTED AS A PROPOSED RESEARCH METHOD — NOT YET EXPERIMENTALLY VALIDATED  
**Applies to:** the 12 approved research topics across the six PUI89 products.  
**Shared AI Core:** common research infrastructure; not a seventh product.

## 1. Purpose and scope
This document operationalizes one consistent, evidence-controlled methodology for the 12 approved topics. It does not rename, replace, reorder, or broaden the approved research titles or questions. Each paper remains an independent study with its own literature review, protocol, dataset-rights review, primary endpoint, statistical analysis, and evidence trail.

The methodology has three engines:
1. **Synthetic Data Generation** — generate controlled, parameterized scenes and sensor observations for coverage of conditions that are difficult, costly, unsafe, or rare to capture.
2. **Automatic Ground-Truth Labeling** — derive labels only from independent simulator state, geometry, calibrated measurements, deterministic rules, physics, or verifiable source metadata.
3. **AI Model Evaluation** — compare declared baselines and candidate models using locked splits, ablations, robustness tests, uncertainty/abstention analysis, and reproducible metrics.

A shared evidence layer records data rights, provenance, hashes, versions, calibration, synchronization, split membership, experiment configuration, software/model versions, random seeds, metrics, and limitations.

## 2. Non-negotiable evidence and data rules
- Commercial use and ML-training rights must be explicitly verified for every source/file before training. A public URL or downloadable file is not proof of permission.
- Exclude China-origin or China-controlled resources under PUI89 policy. No Kaggle, paid services, paid cloud GPU, unapproved purchases, or unapproved GitHub Actions.
- Legal acquisition into private Quarantine is distinct from approval to train. Training requires the applicable rights/evidence gate and explicit approval.
- No human annotation, manual label correction, expert-created labels, model-generated pseudo-labels, clustering-derived pseudo-labels, or AI prediction used as ground truth.
- Allowed label evidence: (a) simulator state/ground-truth geometry, (b) calibrated sensor measurements, (c) deterministic versioned rules over measurable inputs, (d) physics equations/constraints, and (e) traceable source metadata. The evidence must be independent of the model prediction being evaluated.
- Store label provenance, source hash, timestamp, calibration and synchronization state, rule/formula version, units, uncertainty, and generation software version.
- Use `UNKNOWN`/abstain whenever the evidence is missing, ambiguous, out of calibration, or below a declared quality threshold. Do not force a label.
- Keep synthetic and real-world results separate. Synthetic ground truth validates performance in the simulator domain only; it does not establish physical-world accuracy or product readiness.
- If no independent physical reference exists, report repeatability, consistency, or simulator-domain performance only. Do not call it real-world accuracy.
- Split by independent entities/scenes/routes/orchards/recording sessions as appropriate. Do not randomly split adjacent video frames or correlated samples across train/validation/test.
- Never invent data volume, permissions, novelty, performance, physical validation, author agreement, or publication status.

## 3. Standard experimental workflow
1. **Question and literature gate:** preserve the approved topic; search recent literature reproducibly; record competing methods, gaps, and whether novelty is actually supported.
2. **Rights and privacy gate:** screen source, origin/control, license, commercial use, ML training, redistribution, privacy, consent, and publication rights per file/hash.
3. **Scenario specification:** define factors, ranges, units, valid/invalid states, expected operating domain, and out-of-distribution conditions before generation or capture.
4. **Synthetic generation:** parameterize scenes and sensor models; record simulator/version/configuration/seed; generate only scenarios relevant to the topic; document simulator limitations.
5. **Automatic labels:** derive labels from independent ground-truth state or permitted measurements/rules; attach uncertainty and provenance; abstain when unsupported.
6. **Dataset audit:** deduplicate; check corruption, leakage, class/condition coverage, calibration, synchronization, rights, and split independence.
7. **Protocol lock:** define unit of analysis, inclusion/exclusion criteria, sample-size rationale, primary endpoint, baselines, ablations, robustness suite, statistical method, and stopping rules before test-set evaluation.
8. **Training and evaluation:** use only approved training data; retain configuration, seeds, code/model versions, compute details, and logs. Do not use test data for tuning.
9. **Independent validation:** evaluate on untouched scenes/entities and, only where safely available, independently measured physical data. Report confidence intervals and failure cases.
10. **Paper gate:** link every claim to evidence; report negative results and limitations; verify authorship, ethics, data statements, citations, and target journal status.

## 4. Shared AI Core implementation contract
The three engines exchange versioned, documented records; they must not silently convert a prediction into a label.

**Synthetic Data record:** `sample_id`, `domain`, `scenario_id`, `simulator_name`, `simulator_version`, `config_hash`, `seed`, `sensor_spec`, `ground_truth_state_ref`, `created_at`.

**Label record:** `sample_id`, `task_label`, `label_value`, `label_status` (VALID/UNKNOWN), `evidence_type`, `evidence_ref`, `source_hash`, `calibration_ref`, `sync_ref`, `rule_version`, `uncertainty`, `units`, `generated_at`, `generator_version`.

**Evaluation record:** `experiment_id`, `topic_id`, `dataset_version`, `split_manifest_hash`, `model_name`, `model_version`, `baseline_id`, `config_hash`, `seed`, `metrics`, `confidence_intervals`, `latency`, `resource_use`, `failure_cases_ref`, `evaluation_domain` (SYNTHETIC/REAL), `limitations`.

Minimum controls:
- Immutable source and split manifests; SHA-256 for acquired files and generated artifacts.
- Separate namespaces/tables for synthetic labels and physical reference measurements.
- A label validator rejects missing provenance, invalid calibration/synchronization, unsupported evidence types, and model-prediction dependencies.
- A dataset validator detects duplicates, split leakage, missing rights decisions, and invalid/unknown labels.
- An evaluator reports metrics by domain and condition, not only one aggregate score.
- No automatic publication or product-readiness claim from a passing software test.

## 5. Topic-specific research design matrix
The following are implementation-level study designs aligned to the approved topic statements. Baselines and metrics are candidates to be finalized after the literature review and protocol lock; they are not claims that experiments have been run.

### Coconut Harvest AI

#### C01 — Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features
- **Question:** How consistently can measurable visual appearance groups be classified across trees, orchards, capture rounds, and lighting using deterministic visual features and temporal evidence?
- **Synthetic scenarios:** controlled illumination, exposure/white balance, viewpoint, occlusion, background/foliage, surface color and texture variation, temporal capture intervals. Synthetic appearances must not be described as biological maturity.
- **Automatic labels:** four observable appearance groups only, derived from measurable color/texture features and predeclared deterministic rules; temporal stability derived from timestamped observations. Insufficient/overlapping evidence = UNKNOWN.
- **Inputs:** RGB images/video and timestamps; measurable color/texture features. No cultivar/DNA inference.
- **Baselines:** deterministic color-threshold/rule baseline; image-feature classical classifier; approved compact image model if license and training rights pass.
- **Ablations:** color only vs texture only vs combined; single-frame vs temporal; with/without illumination normalization; with/without abstention.
- **Robustness:** orchard/tree/capture-round held-out splits; illumination, exposure, viewpoint, occlusion, compression, seasonal/background shifts.
- **Primary outcomes:** group consistency/stability and abstention-aware performance against independent rule-derived reference where valid. Report macro-F1/confusion only when the reference is independent and its limitations are explicit; otherwise report agreement/consistency, not ground-truth accuracy.
- **Boundary:** no claims about biological maturity, internal quality, or harvest readiness; never evaluate against human/expert/pseudo-labels.

#### C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization
- **Question:** How accurately and with what calibrated uncertainty can a target be detected and localized in 3D for a non-climbing crane/arm harvesting system?
- **Synthetic scenarios:** tree spacing, canopy density, target position/height, camera pose, occlusion, depth noise, sunlight/shadow, motion blur, sensor dropout.
- **Automatic labels:** simulator object pose/bounds and coordinate transforms; real labels only from calibrated depth/multi-view geometry or independent measured reference.
- **Inputs:** calibrated RGB + depth and/or synchronized multi-view sensors.
- **Baselines:** geometric detector/range baseline; approved 2D detector plus depth; multiview triangulation baseline.
- **Ablations:** RGB vs depth vs fusion; single vs multiple views; uncertainty estimation on/off; occlusion/noise components.
- **Robustness:** height bands, 5–7 m tree spacing, occlusion, lighting, depth range/noise, camera calibration perturbation.
- **Primary outcomes:** detection AP, range MAE/RMSE, 3D localization error, uncertainty calibration and abstention.
- **Boundary:** software localization does not establish crane/arm safety or harvest success.

### PUI89 Sentinel

#### S01 — Automatic Terrain Perception and Uncertainty-Aware Traversability Assessment for Quadruped Inspection Robots
- **Question:** How well can terrain properties and traversability be estimated with calibrated uncertainty from robot sensors?
- **Synthetic scenarios:** terrain geometry/material proxies, slope, steps, loose/uneven surfaces, wetness proxies, obstacles, sensor noise and missing modalities.
- **Automatic labels:** simulator terrain geometry/contact outcomes; real labels from calibrated geometry and measured robot telemetry only.
- **Inputs:** RGB/depth/LiDAR; IMU/joint/foot telemetry when available.
- **Baselines:** geometry/slope-threshold baseline; single-modality model; multimodal fusion model.
- **Ablations:** RGB/depth/LiDAR contributions; IMU/foot data; uncertainty head; sensor dropout.
- **Robustness:** terrain type, slope, lighting, dust/rain proxies, sensor failure, unseen scenes.
- **Primary outcomes:** terrain macro-F1; traversability AUROC/AUPRC/F1 where independent outcomes exist; false-safe rate, calibration error, abstention coverage, latency.
- **Boundary:** simulation does not prove real quadruped traversability; hardware tests require controlled safety review.

#### S02 — Balance-Loss Prediction and Recovery-State Assessment for Safe Quadruped Inspection
- **Question:** Can sensor time series identify balance-loss precursors and recovery states early enough to support safe stop decisions?
- **Synthetic scenarios:** physics-based perturbations, center-of-mass shifts, foot-contact changes, slope/obstacle disturbances, sensor noise.
- **Automatic labels:** simulator dynamics/contact state; real event labels from independently measured IMU, joint, and foot-contact thresholds validated against instrumentation.
- **Inputs:** synchronized IMU, joint state, foot contact/force, commanded motion.
- **Baselines:** threshold/state-machine baseline; time-series statistical baseline; approved temporal model.
- **Ablations:** individual sensor groups; temporal window length; uncertainty/abstention; disturbance categories.
- **Robustness:** payload, slope, surface, sensor latency/dropout, unseen perturbations.
- **Primary outcomes:** event precision/recall/F1, warning lead time, false alarms, safe-stop rate, recovery-state error.
- **Boundary:** recovery success and autonomous balance claims require physical hardware experiments; simulated events alone are insufficient.

### AI HOME

#### H01 — Privacy-Preserving, Identity-Free Perception for Shared Residential Common Areas
- **Question:** Can occupancy and obstacle perception meet task requirements while minimizing identity-bearing information?
- **Synthetic scenarios:** common-area layouts, occupancy counts/locations, lighting, occlusion, camera angles, privacy transformations and non-identifying sensor modalities.
- **Automatic labels:** simulator occupancy/geometry; real occupancy only from privacy-approved instrumented references or non-identifying sensor ground truth.
- **Inputs:** RGB/depth/thermal as permitted by privacy review; no face identity or resident profiling.
- **Baselines:** depth/geometry occupancy baseline; RGB-only; privacy-transformed or identity-free multimodal method.
- **Ablations:** modality removal; privacy transform; resolution reduction; edge-only processing.
- **Robustness:** crowd density, lighting, occlusion, room layout, sensor placement, demographic appearance variation without identity inference.
- **Primary outcomes:** occupancy/obstacle precision-recall, localization error, latency, privacy leakage/proxy retention.
- **Boundary:** only approved shared common areas; no private-room surveillance, face recognition, or enforcement.

#### H02 — Uncertainty-Aware Human-Aware Indoor Navigation and Safe-Hold Decisions
- **Question:** Do uncertainty-aware navigation decisions reduce unsafe movement near people and obstacles compared with non-abstaining baselines?
- **Synthetic scenarios:** corridor/doorway layouts, moving pedestrian trajectories, occlusions, temporary obstacles, sensor dropout and localization error.
- **Automatic labels:** simulator collision geometry, distance/clearance and dynamic state; real reference from calibrated localization and independently measured clearance.
- **Inputs:** robot pose/velocity, depth/LiDAR, obstacle tracks and uncertainty.
- **Baselines:** geometric planner; standard navigation baseline; uncertainty-aware planner with safe-hold.
- **Ablations:** uncertainty threshold; pedestrian prediction; sensor fusion; safe-hold logic.
- **Robustness:** crowding, narrow passages, unexpected motion, localization drift, missing sensors.
- **Primary outcomes:** task completion, intervention, minimum clearance, near-miss/collision events, false safe-go, safe-hold frequency.
- **Boundary:** simulation results are not evidence of physical safety; physical trials need controlled risk assessment.

### AI NOMAD

#### N01 — Learning Adaptive Wheel–Terrain Interaction for a Compact Four-Wheel Mobile Assistant
- **Question:** How accurately can wheel slip and wheel-terrain interaction be estimated across surfaces and payloads?
- **Synthetic scenarios:** wheel radius/contact, surface friction proxies, payload, slope, wheel speed, motor current, IMU noise and slip conditions.
- **Automatic labels:** simulator wheel-ground relative velocity/contact state; real slip from independently measured wheel and body velocity.
- **Inputs:** wheel encoders/speed, motor current, IMU, RGB/depth, payload and surface metadata.
- **Baselines:** wheel-odometry-only; IMU/odometry fusion; physics-based slip estimator.
- **Ablations:** current, IMU, visual/depth and payload features; temporal window; uncertainty output.
- **Robustness:** grass, gravel, soil, wet/dry surfaces, slopes, payload range, wheel wear proxy.
- **Primary outcomes:** slip MAE/F1, odometry drift, uncertainty calibration and route completion.
- **Boundary:** simulated traction does not establish real mobility or outdoor safety.

#### N02 — Uncertainty-Aware Traversability and Mobility-Failure Prediction for Four-Wheel Outdoor Robots
- **Question:** Can the system predict traversability and mobility-failure risk before entering a route segment?
- **Synthetic scenarios:** grass, gravel, soil, wet/dry surfaces, slopes, curb/threshold geometry, obstacles and sensor failures.
- **Automatic labels:** simulator route/contact outcomes; real stuck/slip outcomes from independent wheel/body telemetry and route measurements.
- **Inputs:** RGB/depth, wheel telemetry, IMU, payload, route geometry.
- **Baselines:** geometric rule baseline; wheel-slip threshold; visual classifier; fused risk model.
- **Ablations:** modality removal; route history; uncertainty/abstention; payload and slope features.
- **Robustness:** unseen routes, surface transitions, payload shifts, rain/lighting, sensor dropout.
- **Primary outcomes:** traversability F1/AP, false-safe rate, stuck/slip event recall, warning lead time, edge latency.
- **Boundary:** maintain the approved four-wheel form; do not generalize to quadruped behavior.

### PUI89 AI Global SUV

#### V01 — Evidence-Grounded, Uncertainty-Aware Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence
- **Question:** Does multimodal temporal context improve early detection and calibrated warning of road hazards over single-frame or single-sensor baselines?
- **Synthetic scenarios:** road geometry, hazard objects, weather/visibility, day/night, sensor degradation, occlusion and temporal hazard evolution.
- **Automatic labels:** simulator object/state trajectories and road geometry; real labels from independent sensor/reference records with traceable timestamps.
- **Inputs:** legally usable synchronized camera/radar/depth/vehicle-state data, as available.
- **Baselines:** single-frame vision; single-modality temporal; rule-based warning; multimodal temporal model.
- **Ablations:** modality removal; temporal context; uncertainty; sensor disagreement handling.
- **Robustness:** weather, lighting, road type, sensor dropout, geographic/route-held-out test.
- **Primary outcomes:** event recall, warning lead time, calibration, false alerts/hour, missed-event rate.
- **Boundary:** advisory-only. No vehicle actuation. The 700 mm wading target remains unverified and is not an experiment claim.

#### V02 — ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence for Reliable Road-Hazard Warnings
- **Question:** Can an evidence-checking stage reduce unsupported warnings under conflicting, missing, or ambiguous sensor evidence without unacceptable missed hazards?
- **Synthetic scenarios:** controlled sensor conflicts, missing channels, stale timestamps, occlusion, ambiguous hazards, adversarial-but-plausible perturbations.
- **Automatic labels:** simulator hazard truth and sensor availability/consistency state; real labels from independent event references.
- **Inputs:** multimodal hazard evidence, timestamps, confidence/uncertainty, sensor-health metadata.
- **Baselines:** conventional fusion; confidence-threshold warning; evidence-conditioned abstaining system.
- **Ablations:** challenge stage; modality agreement; freshness checks; abstention threshold.
- **Robustness:** single/multiple sensor failure, delayed data, domain shift, rare hazards.
- **Primary outcomes:** unsupported-alert rate, missed-event rate, calibration, abstention coverage, warning latency.
- **Boundary:** no claim of safety certification or autonomous driving.

### PUI89 AI Step-Through Scooter

#### M01 — Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation for Rider Risk Assessment
- **Question:** Can rider-view perception detect flood hazards and estimate water depth with calibrated uncertainty when an independent depth reference exists?
- **Synthetic scenarios:** road profile, water surface/depth, reflection, turbidity, rain, lighting, camera pose and safe stationary viewpoints.
- **Automatic labels:** simulator water-depth/road geometry; real depth only from independently measured staff/gauge/reference instrumentation collected safely.
- **Inputs:** rider-view camera, vehicle speed/IMU where appropriate, calibrated water-depth reference.
- **Baselines:** visual hazard rules; monocular depth baseline; multimodal model.
- **Ablations:** visual cues; temporal cues; vehicle telemetry; uncertainty/abstention.
- **Robustness:** glare, night, rain, turbidity, road slope, reflections, unseen locations.
- **Primary outcomes:** hazard precision/recall, depth MAE/RMSE where measured reference exists, warning lead time, false alerts.
- **Boundary:** never drive into hazardous floodwater for data collection. The 20 cm target is proposed, not validated.

#### M02 — Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers
- **Question:** Does combining vehicle dynamics with temporal learning improve prediction of two-wheeler state under rider inputs and changing road conditions?
- **Synthetic scenarios:** validated dynamics parameter ranges, speed/steering/throttle/brake inputs, road friction/grade, payload and sensor noise.
- **Automatic labels:** simulator state and physics outputs; real state from calibrated vehicle telemetry/instrumentation.
- **Inputs:** rider input, speed, IMU, wheel/vehicle-state telemetry and road-condition metadata.
- **Baselines:** physics-only model; temporal ML-only model; hybrid physics-plus-temporal model.
- **Ablations:** physics constraints; action inputs; sensor groups; uncertainty/OOD detection.
- **Robustness:** parameter variation, road surface/grade, payload, sensor latency/dropout, unseen operating conditions.
- **Primary outcomes:** state-prediction MAE/RMSE, calibration, OOD detection, prediction horizon error.
- **Boundary:** advisory only; no steering, throttle, or brake control.

## 6. Minimum evaluation and reporting checklist
For each paper, report:
- approved research question and preregistered primary endpoint;
- data rights and privacy decision for every training/evaluation source;
- independent unit of analysis and leakage-resistant split manifest;
- synthetic/real sample counts separately, with scenario coverage;
- exact label evidence, uncertainty, UNKNOWN rate, and label-validator results;
- baseline definitions, model versions, ablations and robustness matrix;
- per-condition metrics, confidence intervals, calibration, failure cases and latency/resource use;
- synthetic-domain and real-domain results separately;
- limitations, unsupported claims, and what remains NOT YET VERIFIED.

## 7. Execution priority and status
The framework's existing sequencing rule remains in force: literature review and feasibility screening first, then select one research topic at a time for protocol and experiments. Preparation, source screening, design review, and reusable Shared AI Core components may be developed in parallel where independent and safe. Do not run all 12 experimental programs simultaneously merely because this methodology is shared.

**Current implementation status:** methodology and topic-specific design matrix documented in this version. This is not evidence that datasets have been acquired, training rights approved, labels generated, models trained, tests passed, physical validation completed, or Q1 novelty established. Those statuses must be updated only from verifiable evidence.

## 8. Change control
This document supplements, and does not override, the approved 12-topic framework or the PUI89 Automatic Label Generation Standard. Any change to an approved topic title, research question, product scope, data policy, or safety boundary requires Founder approval. Work is proposed through feature branches and Draft PRs; no merge or deployment without explicit Founder approval.
