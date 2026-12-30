# PUI89 Canonical 12-Topic Research Protocols

**Version:** 1.1  
**Date:** 20 December 2026  
**Authority:** [Canonical 12-Topic Research Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)  
**Status:** DOCUMENTED / PROPOSED — protocol design only; execution evidence is tracked separately.  
**Portfolio:** 12 active topic IDs across six products. Shared AI Core is infrastructure, not a product.

> This document replaces the superseded topic definitions in the 16 December protocol. The exact topic ID, product, title, scope, primary automatic ground truth and boundary in the canonical registry take precedence.

## 1. Mandatory common protocol

- Synthetic-first and zero-cost/local-first. No paid API, paid cloud/GPU, paid service, purchase or Kaggle dependency.
- No human annotation, expert-created labels, manual label correction, manual box/mask drawing, pseudo-labels, clustering-derived labels or AI predictions treated as ground truth.
- Permitted GT sources: deterministic synthetic scene geometry, simulator states, physics, independently defined sensor measurements, calibrated geometry, versioned deterministic rules and traceable metadata.
- Use UNKNOWN / abstain when the target is unobservable, calibration is insufficient, modalities conflict or rule validity conditions are not met.
- Keep synthetic GT, physical measured GT and operational labels separate.
- Record source, rights, provenance, generator/simulator version, seed, timestamps, coordinate frames, units, calibration, formula/rule version, uncertainty and SHA-256.
- Split by independent scene/object/episode/site/route, not adjacent frames. Lock the test set. Report baselines, ablations, per-condition results, uncertainty, failures, UNKNOWN coverage and resource use.
- Evidence states: PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. A written protocol is not implementation; no status advances without reproducible evidence.

## 2. Topic-specific protocols

### C01 — Automatic Coconut Appearance-Group Classification under Visual Variations
- **Question:** Can deterministic appearance features classify four operational external-appearance groups under controlled imaging variation?
- **Synthetic data:** Render coconut-like surfaces while varying colour, texture, illumination, shadows, specular response, viewpoint, distance, blur, occlusion and background. Hold out object identities and parameter combinations.
- **Automatic GT:** Generator material/appearance parameters mapped by versioned deterministic rules. Calibrated colour targets may support separate physical checks; predictions never create labels.
- **Baselines / metrics:** Colour/texture rules, HSV/GLCM, SVM or Random Forest; optional eligible compact visual model. Macro-F1, per-group precision/recall, confusion matrix, view consistency, calibration and UNKNOWN coverage.
- **Ablations:** Colour vs texture; RGB vs HSV; single vs multi-view/temporal; lighting/occlusion shifts; abstention on/off.
- **Boundary:** Observable appearance only; not biological maturity, internal quality, cultivar, harvest readiness or harvesting safety.

### C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction
- **Question:** Can visible coconut targets be localized in 3D with calibrated uncertainty under occlusion and multi-view changes?
- **Synthetic data:** Procedural orchard scenes with known coconut geometry, clusters, branches/fronds, calibrated camera poses, depth rendering and controlled partial/full occlusion.
- **Automatic GT:** Known 3D transforms, mesh geometry, camera calibration, depth buffer and deterministic projections. Fully unobservable targets are UNKNOWN.
- **Baselines / metrics:** Geometry/triangulation and RGB-D centroid baselines; optional eligible detector/segmenter. 2D AP/IoU, 3D centre/range MAE/RMSE, reprojection error, uncertainty coverage and error by range/occlusion.
- **Ablations:** RGB vs RGB-D; single vs multi-view; occlusion; calibration perturbation; uncertainty on/off.
- **Boundary:** Localization is not arm reachability, collision-free manipulation or safe harvesting.

#### C02 approved subordinate work packages — coconut harvest research

The Founder-approved amendment dated 30 December 2026 retains C02's canonical title and ID while authorizing two subordinate manuscript work packages. These are not additional topic IDs.

**C02-R — Geometric reachability (Paper 02 extension)**
- **Question:** Given a deterministically localized bunch pose, can a declared robot model reach a target tool pose without violating joint limits, collision constraints or predeclared geometric margins?
- **Method:** Define the robot-base pose, link/tool geometry, kinematic chain, joint limits, target approach poses, collision scene and clearance threshold. Solve inverse kinematics and perform independent swept-volume or sampled-path collision checks. Include unreachable, boundary, occluded, invalid-transform and uncertain-pose cases.
- **Ground truth:** Known robot/target transforms, kinematic parameters, joint constraints, collision meshes and deterministic geometric feasibility rules. Perception predictions are evaluated against these references, never used to create them.
- **Metrics:** False-reachable rate (primary safety-oriented metric), false-unreachable rate, reachable-target recall, minimum clearance, joint-limit margin, pose error, solver failure rate and runtime. Report results by target distance, occlusion, pose uncertainty and boundary condition.
- **Boundary:** Reachability is model-specific geometric feasibility, not safe manipulation, structural integrity, actuator capability or successful harvesting.

**C02-S — Safety-aware planning and fault recovery (Paper 03 system-level extension)**
- **Question:** Within a declared synthetic robot/orchard model, can a safety supervisor constrain harvesting plans and handle injected faults without unsafe restart?
- **Method:** Define safety invariants and a state machine with continue, slow/constrained motion, stop, retreat, guarded recovery and terminal abort. Planner commands must be vetoable by an independent safety monitor. Recovery requires explicit preconditions and fresh valid state.
- **Ground truth:** Deterministic world/robot state, collision geometry, fault injection state, controller state transitions and invariant evaluations.
- **Metrics:** Collision/contact events, invariant violations, minimum clearance, safe-stop success, fault detection delay, recovery success/time, abort rate and unsafe-restart rate. Report all fault classes and failed episodes.
- **Boundary:** Simulation-only evidence; no physical machinery safety, regulatory compliance, risk reduction or certification claim.

### S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation
- **Question:** Can terrain geometry and robot configuration estimate traversability within a declared quadruped geometry, gait and operating envelope?
- **Synthetic data:** Terrain meshes/height maps with slope, roughness, steps, gaps, loose/wet surfaces and obstacles; vary robot geometry, gait, payload, clearance and contact parameters.
- **Automatic GT:** Terrain mesh, local slope/roughness/step geometry, robot configuration, contact/support state and deterministic simulator outcomes.
- **Baselines / metrics:** Geometric thresholds, support-polygon/clearance checks, classical classifier/regressor. Traversability macro-F1, false-safe rate, simulated route/step success, calibration and UNKNOWN coverage.
- **Ablations:** Geometry-only vs contact-aware; robot-conditioned vs generic; sensor dropout; gait/payload/friction shifts.
- **Boundary:** No universal terrain-safe label; simulation is not physical traversal validation.

### S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies
- **Question:** Can synchronized dynamics distinguish terrain excitation from robot/system anomalies under changing terrain and injected faults?
- **Synthetic data:** Simulate terrain excitation, gait harmonics, contact impulses and robot faults separately and jointly; vary speed, gait, terrain, payload and sensor timing/noise.
- **Automatic GT:** Simulator excitation source, contact forces, joint/motor state, injected fault state and deterministic event rules. Physical references require separate calibrated IMU/joint/force telemetry.
- **Baselines / metrics:** Signal-statistics/frequency rules, physics-residual thresholds, Random Forest or temporal classifier. Event macro-F1, source-attribution accuracy, detection delay, false alarms, calibration and UNKNOWN coverage.
- **Ablations:** IMU vs IMU+joints/forces; residuals on/off; single vs multi-sensor; timing drift; unseen gait/terrain.
- **Boundary:** Not certified fault diagnosis or autonomous recovery authority.

### H01 — Privacy-Preserving Identity-Free Occupancy Estimation
- **Question:** Can occupancy be estimated without identity recognition or persistent cross-session identifiers?
- **Synthetic data:** Simulate room geometry, anonymous agent positions, occlusion, lighting, sensor fields of view and occupancy transitions; vary layouts and sensor placement.
- **Automatic GT:** Simulator occupancy geometry, agent presence/position, obstacle geometry and sensor state. Physical evaluation uses separate privacy-safe instrumented references.
- **Baselines / metrics:** Geometric occupancy counting, depth/range thresholding, classical state estimator. Occupancy precision/recall/F1, count MAE, transition delay, calibration, UNKNOWN and identity-leakage tests.
- **Ablations:** Sensor modality; occlusion; room layout; temporal smoothing; privacy transformation.
- **Boundary:** No face recognition, identity inference, demographic inference or persistent tracking.

### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment
- **Question:** Can the system distinguish supported hazard, supported no-hazard and insufficient evidence under sensor faults and contradictory modalities?
- **Synthetic data:** Simulate bounded water/leak, humidity, temperature, electrical-load and environmental events; add normal nuisance events, drift, dropout, stuck-at and cross-sensor conflict.
- **Automatic GT:** Simulator hazard/event state, physical-source parameters, deterministic sensor response and injected fault states. Real-world references require independent calibrated instruments and controlled safe tests.
- **Baselines / metrics:** Per-sensor thresholds, rule-based evidence fusion, logistic/Random Forest. Hazard precision/recall, false alarms, detection lead time, fault detection, evidence-state accuracy, calibration and UNKNOWN coverage.
- **Ablations:** Single vs fused sensors; fault injection; missing modality; conflict handling; abstention.
- **Boundary:** Not a substitute for certified safety detectors or emergency response.

### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data
- **Question:** Can time-aligned inertial/contact telemetry reconstruct handling events and quantify impact exposure across payload and orientation changes?
- **Synthetic data:** Rigid-body luggage simulation with lift, tilt, pull/roll, set-down, drop/impact and handling transitions; vary payload, centre of mass, orientation, surface and sensor placement.
- **Automatic GT:** Rigid-body pose/velocity/acceleration, contact events/impulses, sensor transforms and deterministic event rules.
- **Baselines / metrics:** Threshold/state-machine event detector, signal-feature classifier, temporal model only after baseline. Event macro-F1, sequence accuracy, timing error, impulse error, calibration and UNKNOWN.
- **Ablations:** IMU vs IMU+contact; payload shift; sensor misalignment; temporal context; overlapping events.
- **Boundary:** Impact exposure is not proof of physical damage; damage diagnosis requires independent physical damage GT.

### N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage
- **Status:** PROPOSED / DOCUMENTED; NOVELTY HOLD pending claim-level literature and patent screening.
- **Question:** Can thermal-model residuals identify cooling degradation and support energy-aware fan/load control within a declared portable-luggage thermal envelope?
- **Synthetic data:** Deterministic multi-node thermal network with declared heat sources, thermal capacitances/resistances, ambient boundary conditions, enclosure assumptions, fan/airflow assumptions and workload profiles. Inject fan degradation/failure, airflow blockage, thermal-interface degradation, sensor drift/dropout and workload transients. Vary ambient temperature, payload, enclosure and workload; hold out parameter combinations.
- **Automatic GT:** Known simulator node temperatures, heat inputs, boundary conditions, component parameters and injected fault states. Physical GT, when available, requires independent calibrated temperature references plus measured fan RPM/current and power telemetry. Model residuals and AI predictions are never GT.
- **Baselines / metrics:** Fixed temperature thresholds, first-principles thermal-network residual thresholds, EWMA/CUSUM residual detector and rule-based controller. Fault macro-F1/PR-AUC, detection delay, false alarms, thermal-limit violations, energy per inference/task, throughput, calibration and UNKNOWN.
- **Ablations:** Model complexity; residual vs raw temperature; single vs multi-node sensing; fault type; ambient/workload shift; fan-only vs fan+load control.
- **Boundary:** Simulation is not hardware validation. No safe thermal-control claim before instrumented testing and hazard review. Reject or redesign if novelty cannot be defended.

### V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions
- **Question:** Can vehicle-centric perception estimate road/water geometry and road hazards under adverse weather and visibility?
- **Synthetic data:** Generate road scenes with elevation, lane/edge geometry, obstacles, water surfaces, rain/fog/lighting and calibrated vehicle camera poses.
- **Automatic GT:** Road meshes/elevation, water-surface geometry, object transforms, camera calibration and simulator hazard states.
- **Baselines / metrics:** Geometric road/water estimation and classical segmentation/depth baselines; eligible learned perception only after rights review. Road/water IoU, depth MAE/RMSE, hazard precision/recall, warning lead time, calibration and UNKNOWN by condition.
- **Ablations:** RGB vs depth; weather severity; viewpoint; calibration error; temporal context.
- **Boundary:** No wading capability, roadworthiness or safe-crossing-depth claim.

### V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention
- **Question:** Can vehicle risk be estimated while accounting for asynchronous timestamps, sensor contradiction, sensor faults and insufficient evidence?
- **Synthetic data:** Simulate synchronized world/vehicle state then perturb timestamps, sampling rates, latency, dropout, calibration, transforms and modality values; include hazard and non-hazard episodes.
- **Automatic GT:** Simulator world/vehicle state, true event state, timestamps, calibration state and injected sensor-fault metadata.
- **Baselines / metrics:** Time-window alignment plus rule fusion, late-fusion classifier and uncertainty-aware risk baseline. Risk/event F1, calibration, timestamp sensitivity, fault detection, false alerts, abstention coverage and risk–coverage.
- **Ablations:** Synchronous vs asynchronous; alignment method; modality dropout; sensor conflict; abstention on/off.
- **Boundary:** Advisory risk estimation only; no autonomous steering/braking or vehicle safety certification.

### M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment
- **Question:** Can calibrated rider-view geometry estimate observable floodwater depth and assess a two-wheel-specific hazard envelope?
- **Synthetic data:** Render road profiles, water surfaces, rider camera poses, waterline visibility, reflections and adverse lighting; vary road slope and water depth.
- **Automatic GT:** Road elevation/profile, water-surface geometry, camera pose/calibration and simulated water depth. Physical references require independent gauges or calibrated depth instruments.
- **Baselines / metrics:** Geometric waterline/road-plane method and calibrated stereo/depth baseline where available. Depth MAE/RMSE, waterline localization, hazard precision/recall, calibration and UNKNOWN when references are occluded.
- **Ablations:** Camera height/pitch; road slope; reflections; visibility; calibration perturbation.
- **Boundary:** Images alone do not prove true depth. No dangerous flood riding or safe-riding guarantee.

### M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults
- **Question:** Can physics-guided state residuals detect incipient two-wheel instability and separate road disturbances from sensor faults within a declared dynamics envelope?
- **Synthetic data:** Simulate two-wheel vehicle/rider dynamics over declared speed, curvature, friction and disturbance ranges; inject IMU bias/drift/dropout, wheel-speed faults and timestamp faults.
- **Automatic GT:** Simulator vehicle/rider state, wheel/contact state, inputs, physical parameters and deterministic instability/fault rules.
- **Baselines / metrics:** Physics residual thresholds, kinematic/dynamic rules and classical anomaly classifier. Instability event F1, warning lead time, false alarms, state error, fault attribution, calibration and UNKNOWN.
- **Ablations:** Physics residual on/off; sensor modality; fault severity; speed/curvature/friction shift; temporal context.
- **Boundary:** No autonomous actuation, riding safety certification or claim outside the declared simulation envelope.

## 3. Portfolio-wide acceptance gates

IMPLEMENTED requires generator/validator code, configuration, deterministic label provenance and a reproducible local run command. TRAINED requires a traceable training run and checkpoint hash. TESTED requires locked splits, baselines, metrics, ablations and failure reports. VALIDATED requires independent review and evidence appropriate to the claim; physical claims require instrumented physical evidence.

## 4. Current portfolio status

| Gate | Status |
|---|---|
| Canonical IDs and product mapping | DOCUMENTED in registry |
| Topic-specific protocol descriptions | DOCUMENTED in this file |
| Novelty clearance | HOLD for all 12 unless separately evidenced |
| Rights-approved real datasets | NOT YET VERIFIED |
| Dataset downloads and file-level SHA-256 intake | NOT YET VERIFIED |
| Topic-specific generators and labels | NOT YET VERIFIED unless separately evidenced |
| Training/checkpoints | NOT YET VERIFIED |
| Independent evaluation | NOT YET VERIFIED |
| Physical validation | NOT YET VERIFIED |

Protocol text is not evidence that a dataset was acquired, a model trained, an experiment run, novelty established or a product physically validated.
