# PUI89 — 12-Topic Research Protocols
**Version:** 1.0  
**Date:** 16 December 2026  
**Portfolio:** 6 products × 2 primary topics = 12 research topics  
**Research mode:** synthetic-first, zero-cost/local-first, evidence-gated

## 1. Shared research rules

### 1.1 Ground-truth policy
Permitted automatic ground-truth sources:
- Procedural scene geometry and known object transforms.
- Simulator state, physics equations and deterministic event rules.
- Known camera intrinsics/extrinsics, depth buffers and calibrated synthetic sensor models.
- Sensor measurements only where the measurement is independently defined and its provenance/calibration is retained.
- Deterministic feature extraction and thresholds for explicitly operational labels.

Not permitted:
- Human annotation or manual correction of labels.
- Pseudo-labels or model-generated predictions treated as ground truth.
- Inferring biological maturity, internal quality or harvest readiness from appearance.
- Converting unknown or unobservable states into negative labels. Use `UNKNOWN` or exclude from the relevant metric with a reported count.

Every generated record must retain: source scene/sequence ID, seed, generator version, timestamp, coordinate frame, units, label source, formula/rule version, known/unknown status, sensor/configuration metadata and SHA-256. Keep synthetic GT distinct from physical measured GT.

### 1.2 Experimental design
- Split by scene, tree, terrain layout, route, environment seed or simulator episode—not random adjacent frames—to prevent leakage.
- Keep a locked test split and report all exclusions and unknown targets.
- Compare simple deterministic/classical baselines before larger neural models.
- Use multiple seeds and report mean, dispersion and confidence intervals where sample size permits.
- Report performance by condition, not only aggregate scores: lighting, occlusion, weather, terrain, load, sensor dropout, range and speed.
- Include counterfactual and out-of-distribution (OOD) tests.
- Report coverage/abstention together with accuracy. A system that abstains on difficult examples must not hide them.
- Establish acceptance thresholds before final test evaluation; do not tune thresholds on the locked test set.
- Model names below are candidates for study, not approved dependencies or proof of suitability. Verify each model's current license, commercial-use rights, AI-training/adaptation terms, provenance, origin/control and hardware requirements before use.
- No paid API, paid cloud/GPU, paid service, purchase or Kaggle dependency. Prefer deterministic Python/OpenCV/scikit-learn and local simulation first.



## 1.4 Topic identity correction and source of truth
The canonical 12-topic product mapping is 2 topics per product. For AI NOMAD, the active identities are **N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data** and **N02 — Privacy-Preserving Context-Aware Travel Environment Perception**. The former wheel–terrain interaction and traversability/mobility-failure definitions previously present under N01/N02 are **deprecated legacy scope**, not active AI NOMAD topics. They must not be used to select AI NOMAD datasets, ground truth, models, metrics or manuscripts. This correction changes topic identity/scope only; it does not imply implementation, training, testing, novelty clearance or validation. See `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` for the portfolio-wide source of truth.

### 1.3 Evidence states
`PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED`

A method in this document is a research plan, not evidence that code, training, tests or validation have been completed. Never advance a status without logs, hashes, artifacts and reproducible commands.

---

# 2. Coconut Harvest AI

## C01 — Automatic Coconut Appearance-Stage Classification

**Research question:** Can deterministic visual appearance descriptors and temporal evidence consistently assign coconuts to four explicitly defined external-appearance groups under changing imaging conditions?

**Scope boundary:** The four groups describe observable appearance only. Do not claim biological maturity, internal quality, cultivar, harvest readiness or safe harvesting decisions.

### Method
1. Define the four operational appearance groups with measurable synthetic attributes (colour ranges, surface texture and visible pattern parameters). Record the rule version and parameter ranges.
2. Generate procedural coconut-like objects with controlled colour, roughness/texture, highlights, shadows, background, camera angle, distance, blur and occlusion. Generate sequences with gradual and abrupt appearance changes.
3. Derive labels directly from the generator's known material parameters and deterministic HSV/colour-statistics/GLCM thresholds. Keep ambiguous boundary cases `UNKNOWN`.
4. Extract handcrafted features: HSV histograms, colour moments, GLCM contrast/homogeneity/energy/correlation and explicitly documented texture statistics.
5. Establish baselines: deterministic rule classifier, SVM and Random Forest.
6. Study DINOv2 embeddings and a small CNN/ResNet-style classifier only after candidate license and local compute checks. Freeze the encoder first; compare linear probe vs limited fine-tuning if permitted.
7. Build temporal descriptors per track/sequence. Compare frame-wise prediction with temporal smoothing, TCN and LSTM/GRU where compute allows.
8. Add confidence calibration on a validation split and abstention for low confidence, out-of-range appearance or conflicting observations.

### Automatic ground truth
- Generator material/appearance parameters and their deterministic class mapping.
- HSV and texture descriptors computed from the rendered image using versioned deterministic code.
- Time-linked appearance state emitted by the generator.
- No model output is used to create or repair labels.

### Model candidates
HSV/GLCM; SVM; Random Forest; CNN/ResNet; DINOv2 embeddings; TCN; LSTM/GRU; calibration methods such as temperature scaling or isotonic calibration where data volume supports them.

### Evaluation
- Macro-F1, per-class precision/recall and confusion matrix.
- Group consistency across views of the same generated object.
- Temporal stability (unjustified class flips per sequence).
- Robustness by illumination, shadow, angle, distance, blur and occlusion.
- Calibration error / Brier score where probabilities are meaningful.
- Coverage, selective risk and abstention rate.
- Synthetic-to-real gap reported separately; synthetic success is not physical validation.

### Ablations
Handcrafted vs embedding features; RGB vs HSV; with/without texture; frame-only vs temporal; clean vs lighting augmentation; with/without abstention.

### Main risks / controls
Synthetic appearance may not represent real coconut variability. Do not call groups maturity stages. Test split must hold out generator parameter combinations and object identities. If the operational class boundaries cannot be defined without subjective annotation, mark the boundary `UNKNOWN` and revise the research question.

## C02 — Coconut Detection, Range Estimation and Harvest-Target Localization

**Research question:** Can geometry-supervised perception localize visible coconut targets in 3D and quantify range/position uncertainty in orchard-like scenes?

### Method
1. Build procedural 3D orchard scenes with trunks, fronds, branches, coconut clusters, background clutter, camera poses and controlled occlusion.
2. Render RGB, depth, object instance masks, 2D boxes, 3D object centres, visible surface points and camera-to-target range from the same scene state.
3. Create deterministic labels by projecting known 3D geometry through known camera intrinsics/extrinsics. Mark fully occluded or truncated targets according to a documented visibility rule.
4. Establish classical geometry and simple detector baselines.
5. Study DETR/D-FINE candidates for detection; SAM 2.1 for optional mask proposals/segmentation; DINOv2 embeddings for representation.
6. Compare direct RGB-D localization against RGB-only depth candidates such as Depth Pro or DPT. RGB-only depth is an estimate, never the ground truth.
7. For multi-view localization, use calibrated camera poses, triangulation/point-cloud registration and known scene coordinates.
8. Propagate uncertainty from detection, depth and calibration; test range-dependent error and occlusion sensitivity.

### Automatic ground truth
Known 3D object geometry and transforms; camera calibration; z-buffer/depth buffer; projected boxes/masks; exact synthetic range and coordinate-frame transforms. Store units and frame conventions (camera, robot/base and world).

### Model candidates
DETR/D-FINE; SAM 2.1; DINOv2; Depth Pro/DPT; OpenCV calibration; point-cloud and multi-view geometry.

### Evaluation
- Detection AP at declared IoU thresholds and per-range/occlusion AP.
- Range MAE/RMSE and error by distance.
- 3D centre/pose localization error in metres/centimetres with coordinate frame stated.
- 2D box and mask IoU.
- Uncertainty calibration, interval coverage and error-vs-confidence.
- Runtime and memory on declared hardware.
- Report visible-target performance separately from fully occluded/unknown targets.

### Ablations
RGB vs RGB-D; single vs multi-view; detector only vs detector+geometry; predicted depth vs measured synthetic depth; calibration perturbation; occlusion and lighting stress.

### Main risks / controls
Do not equate a localized target with a safe harvest action. Reachability, branch collision, arm dynamics and force limits are separate engineering/safety studies. No physical harvesting claim without controlled hardware evidence.

---

# 3. PUI89 Sentinel — Quadruped Robot

## S01 — Terrain Perception and Uncertainty-Aware Traversability

**Research question:** Can visual and geometric terrain features estimate terrain class and robot-specific traversability while identifying uncertain or unsafe-to-infer regions?

### Method
1. Generate procedural terrain: hard floor, soil, grass, gravel, rocks, slopes, steps, gaps and mixed surfaces. Vary scale, friction, compliance, moisture and obstacle layout independently.
2. Simulate synchronized RGB, depth, LiDAR and IMU streams with documented noise, dropout, extrinsics and timestamps.
3. Derive geometry maps and physics-based labels: local slope, roughness, step height, obstacle clearance, support area and robot-footprint-specific traversability.
4. Define traversability as a function of the robot's declared geometry, gait envelope and physical limits; do not label a terrain universally safe.
5. Compare geometry/physics baseline, handcrafted features and classical classifiers before DINOv2, DETR/D-FINE or SAM 2.1 candidates.
6. Implement sensor calibration and timestamp synchronization before fusion. Preserve missing-sensor flags; do not silently interpolate invalid streams.
7. Compare early/late fusion and temporal aggregation; predict safe/risky/unknown with calibrated uncertainty.
8. Test distribution shifts in terrain, slope, sensor noise, lighting and robot configuration.

### Automatic ground truth
Ground mesh/height map, local plane fits, slope, roughness, obstacle clearance, simulated contact/support and physics constraints. Record robot footprint, centre-of-mass assumptions and gait/configuration used to derive traversability.

### Model candidates
Geometry/physics rules; DINOv2; DETR/D-FINE; SAM 2.1; point-cloud processing; sensor fusion; TCN/temporal models.

### Evaluation
- Terrain classification macro-F1.
- Traversability AUROC/AUPRC and class-wise metrics.
- False-safe rate (unsafe labelled/predicted as safe) as a separately prominent metric.
- Calibration error and unknown/abstention coverage.
- Robustness by terrain, slope, friction, moisture and sensor fault.
- End-to-end latency and memory on target hardware.

### Ablations
RGB vs depth vs LiDAR; single sensor vs fusion; geometry-only vs learned; with/without IMU; calibrated vs perturbed extrinsics; nominal vs degraded sensors.

### Main risks / controls
Traversability is robot- and gait-dependent. A synthetic physics label is only as valid as the simulator assumptions. Physical terrain validation remains separate.

## S02 — Balance-Loss Prediction and Recovery-State Assessment

**Research question:** Can simulator-derived body and contact dynamics provide early warning of balance-loss events and estimate recovery state without confusing prediction with physical safety certification?

### Method
1. Simulate walking, turning, uneven contact, slipping, pushes/disturbances, loss of foot contact, payload shifts and centre-of-mass changes.
2. Log body pose/velocity, angular velocity, joint positions/velocities/torques, foot-contact states, support polygon and centre-of-mass/momentum estimates.
3. Define events deterministically from simulator state and pre-registered thresholds: stable, degraded balance, incipient loss, loss event, recovery attempt, recovered and safe-stop. Retain unknown transitions where rules cannot distinguish states.
4. Create time-series windows with strict episode-level train/validation/test separation.
5. Establish physics/rule and threshold baselines; compare temporal CNN/TCN, LSTM and GRU.
6. Predict event probability/horizon and recovery state separately. Evaluate warning lead time at fixed false-alarm budgets.
7. Inject sensor delay, noise, missing channels and actuator saturation.
8. Keep recovery recommendation separate from actual motor control; hardware tests require independent safety supervision.

### Automatic ground truth
Simulator body state, angular velocity, joint state, foot-contact state, support polygon, centre-of-mass relation and deterministic event definitions.

### Model candidates
Physics-based dynamics; threshold/rule baseline; TCN/temporal CNN; LSTM/GRU; sensor fusion; Kumo-Anomaly only as a candidate for anomaly-screening comparison after license/provenance review.

### Evaluation
- Event precision/recall/F1 and PR-AUC.
- Warning lead-time distribution (not just average).
- Recovery-state macro-F1 and transition confusion matrix.
- False alarms per simulated hour/episode.
- Safe-stop request rate and missed-event rate.
- Robustness under perturbation, payload and sensor faults.

### Ablations
IMU only vs IMU+joint vs all telemetry; physics thresholds vs learned temporal model; window length; sensor dropout; unseen gait and payload.

### Main risks / controls
Simulator dynamics may not capture real contact, compliance or actuator behaviour. A recovery-state estimate is not proof of successful recovery. Real recovery must be tested under controlled, independently supervised hardware conditions.

---

# 4. AI HOME — Safety Robot

## H01 — Privacy-Preserving, Identity-Free Perception

**Research question:** Can a home robot perceive occupancy and obstacles while avoiding creation or retention of identity-bearing representations?

### Method
1. Generate indoor scenes with rooms, corridors, doors, furniture, people-shaped agents, mobility aids, pets where relevant, occlusions and varied lighting.
2. Emit simulator object geometry, occupancy grid, agent position/velocity, obstacle masks and occlusion state.
3. Train/evaluate only task-relevant occupancy and obstacle outputs. Exclude face recognition, identity classification, demographic inference and re-identification objectives.
4. Compare geometry/occupancy baselines with DETR/D-FINE detection and SAM 2.1 segmentation candidates.
5. Study ByteTrack only for short-lived anonymous track IDs needed for collision avoidance; reset IDs at session boundaries and do not link identities across sessions.
6. Evaluate privacy transformations and on-device processing. Minimize raw frame retention; prefer transient features and occupancy maps.
7. Test occlusion, multiple occupants, low light, reflective surfaces and sensor failure.
8. Define data retention, access, pause/cover behaviour and local-only processing before any real home deployment.

### Automatic ground truth
Simulator object geometry, occupancy cells, agent position, obstacle geometry, visibility/occlusion flags and ephemeral track continuity from simulator identity used only for evaluation. Do not expose persistent identity labels to the model.

### Model candidates
DETR/D-FINE; SAM 2.1; DINOv2; ByteTrack for ephemeral anonymous tracking; MediaPipe only for suitable lightweight non-identifying geometry tasks.

### Evaluation
- Occupancy precision/recall/IoU.
- Obstacle detection recall and false-obstacle rate.
- Anonymous track continuity and ID-switch count within a single episode only.
- Privacy leakage audit: confirm no identity output/head, face embeddings, persistent identifiers or cross-session linkage.
- Raw-data retention and deletion tests.
- Latency, memory and offline operation.

### Ablations
Occupancy-only vs detection+tracking; raw vs privacy-minimized input; with/without temporal tracking; lighting and occlusion stress.

### Main risks / controls
A detector can unintentionally encode identity even if no identity label is used. Audit model outputs, logs and storage. Synthetic privacy tests do not establish privacy compliance in real homes; obtain consent and conduct legal/privacy review before collection.

## H02 — Human-Aware Indoor Navigation and Safe-Hold

**Research question:** Can a mobile robot navigate around moving people and obstacles while reliably entering a safe-hold state when clearance, perception or prediction evidence is inadequate?

### Method
1. Simulate indoor maps, narrow corridors, doors, crossing agents, groups, static obstacles and blocked routes.
2. Generate agent positions/velocities, robot pose, route geometry, swept-volume collision checks, minimum clearance and simulator collision state.
3. Use A* and D* Lite as transparent path-planning baselines.
4. Compare perception candidates (DETR/D-FINE, SAM 2.1) and ephemeral tracking (ByteTrack).
5. Predict near-term occupancy/conflict with simple constant-velocity baselines before TCN/LSTM candidates.
6. Compute clearance and collision risk from geometry; implement a separate fail-closed safe-hold rule when sensors are stale, tracks conflict, route clearance falls below a pre-set limit or uncertainty exceeds a validated bound.
7. Test dead ends, occlusion, crossing traffic, sensor dropout, delayed observations and localization drift.
8. Do not allow an AI model alone to release safe-hold or command actuators.

### Automatic ground truth
Simulator agent/person positions and velocities, route geometry, robot footprint, clearance, swept-volume collision and collision state. Rules and thresholds are versioned before evaluation.

### Model candidates
A*/D* Lite; DETR/D-FINE; SAM 2.1; ByteTrack; TCN/LSTM; calibrated uncertainty estimation.

### Evaluation
- Task completion and route efficiency.
- Minimum clearance distribution.
- Collision and near-miss rate.
- Safe-hold trigger recall and false safe-go rate.
- Intervention rate, unnecessary stop duration and recovery after hold.
- Performance under occlusion, crowd density and sensor faults.

### Ablations
Classical planner vs learned risk; tracking vs no tracking; geometry-only vs temporal prediction; nominal vs faulty sensors.

### Main risks / controls
A low simulated collision rate is not a safety guarantee. Safe-hold is the default on unknown or stale evidence. Validate braking distance, stopping time and hardware interlocks separately.

---

# 5. AI NOMAD — Four-Wheel Mobile Assistant

## N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data

**Research question:** Can time-aligned inertial and handling telemetry reconstruct luggage handling events and quantify impact exposure across orientation, payload and transport conditions, without treating impact as proof of physical damage?

### Method
1. Build a procedural rigid-body luggage model with declared dimensions, mass distribution, payload, wheel/contact configuration and sensor mounting.
2. Simulate controlled handling sequences: rolling, lifting, set-down, tilt, drop-like contact events, vibration, stacking/contact and transport transitions. Keep event classes operationally defined and physically bounded.
3. Log simulator pose, linear/angular velocity, acceleration, contact state/impulse, wheel state where applicable, payload and synthetic IMU streams with timestamps, noise, bias, dropout and mounting transforms.
4. Derive event GT directly from simulator contact/state transitions and deterministic event rules. Derive impact exposure descriptors (time, direction, impulse/acceleration bands) from source state; undefined or ambiguous cases are `UNKNOWN`.
5. Compare threshold/rule baselines and classical models before TCN/LSTM/GRU temporal models. Split by episode, payload configuration and handling sequence to prevent leakage.
6. Evaluate event segmentation/reconstruction and exposure estimation separately. Do not infer confirmed damage from impact telemetry.
7. Test counterfactual changes in payload, orientation, impact direction/magnitude, sensor location and missing/delayed samples.
8. Treat any physical damage endpoint as out of scope until independently measured physical damage GT and an approved test protocol exist.

### Automatic ground truth
Simulator rigid-body state, contact events/impulses, acceleration and angular velocity, payload/configuration metadata, sensor transforms and versioned deterministic handling-event rules. An impact event or exposure score is not a damage label.

### Model candidates
Physics/rule event detector; threshold baselines; Random Forest/XGBoost; TCN/temporal CNN; LSTM/GRU; time-series change-point methods.

### Evaluation
- Event macro-F1, precision/recall and event-boundary timing error.
- Impact-event onset/duration error and impulse/exposure MAE/RMSE where defined.
- Event reconstruction error by orientation, payload and sensor placement.
- Calibration, UNKNOWN coverage and selective risk.
- Robustness to sensor bias, dropout, delay and unseen handling sequences.
- Episode-level reproducibility and deterministic replay.

### Ablations
IMU-only vs IMU+wheel/contact telemetry; threshold vs learned temporal model; single-axis vs full inertial signals; nominal vs shifted sensor placement; known vs held-out payload/orientation; clean vs faulty streams.

### Main risks / controls
Simulated impact exposure does not establish actual luggage damage, durability or airline handling outcomes. Keep event detection, exposure quantification and physical damage assessment as three separate concepts. No damage claims without independent physical measurements.

## N02 — Privacy-Preserving Context-Aware Travel Environment Perception

**Research question:** Can a mobile luggage assistant estimate free space and dynamic-obstacle motion in travel environments while minimizing identity-bearing information and exposing uncertainty under crowding, occlusion and context shifts?

### Method
1. Generate travel scenes such as terminals, stations, corridors, lifts, sidewalks and boarding/queue areas with static obstacles, moving agents, luggage, signs and varied lighting/crowd density.
2. Emit scene geometry, camera pose, obstacle positions/velocities, free-space maps, visibility/occlusion and synchronized optional depth/range sensor states.
3. Define task outputs as free space, obstacle geometry and short-horizon motion/conflict estimates. Exclude face recognition, identity classification, demographic inference, persistent person IDs and re-identification.
4. Derive labels from simulator geometry and agent states. Use episode-local simulator identity only to calculate motion continuity GT; never expose persistent identity as a model target.
5. Establish geometry/occupancy and constant-velocity prediction baselines before detector/segmentation and temporal models. Compare privacy-minimized representations against task-appropriate baselines.
6. Evaluate privacy-utility trade-offs using a declared threat model and measurable leakage probes; do not equate absence of an identity head with zero leakage.
7. Inject occlusion, crowd-density changes, camera motion, lighting shifts, sensor dropout and asynchronous timestamps.
8. Include UNKNOWN/abstention when free space or obstacle motion is not sufficiently observable. Keep perception outputs separate from actuator control and safety certification.

### Automatic ground truth
Simulator free-space geometry, obstacle positions/velocities, camera pose, visibility/occlusion and sensor states. Episode-local IDs are retained only in the evaluator's GT process and are not training targets.

### Model candidates
Geometry/occupancy baselines; OpenCV and point-cloud processing; DETR/D-FINE; SAM 2.1; DINOv2; ByteTrack only as an optional within-episode anonymous tracking baseline; constant-velocity, TCN/LSTM motion prediction.

### Evaluation
- Free-space IoU and obstacle precision/recall/AP.
- Dynamic-obstacle velocity/trajectory error and prediction horizon coverage.
- Collision/near-miss proxy metrics in simulation, reported separately from physical safety.
- Privacy leakage under the declared attacker/threat model and representation-retention audit.
- Calibration, UNKNOWN/abstention coverage and selective risk.
- Robustness by crowd density, occlusion, lighting, layout and sensor faults.

### Ablations
Raw vs privacy-minimized inputs; geometry-only vs visual vs fused; static vs temporal prediction; anonymous within-episode tracking vs no tracking; nominal vs crowded/occluded scenes; synchronized vs delayed sensors.

### Main risks / controls
Privacy-preserving robot navigation already has relevant prior art; the contribution must be specific to the mobile luggage-assistant travel context and measured jointly across free-space/dynamic-obstacle utility, uncertainty and identity leakage. Do not claim zero privacy risk or general novelty in privacy-preserving navigation.


---

# 6. PUI89 AI Global SUV

## V01 — Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence

**Research question:** Can multimodal observations and physics-informed temporal prediction anticipate road hazards with useful warning lead time while exposing uncertainty and sensor disagreement?

### Method
1. Generate synthetic driving scenes with roads, vehicles, pedestrians, obstacles, rain, fog, glare, wet surfaces and occlusions.
2. Emit synchronized camera, depth, LiDAR-like and vehicle telemetry streams with calibration, timing, noise and missing-data metadata.
3. Derive object state, trajectories, relative velocity, time-to-collision (TTC) and hazard events from simulator state and pre-registered rules.
4. Establish constant-velocity and physics-based TTC baselines.
5. Compare DETR/D-FINE detection, SAM 2.1 segmentation, DINOv2 features and ByteTrack temporal association candidates.
6. Compare single-sensor, early-fusion and late-fusion pipelines after calibration and timestamp checks.
7. Compare TCN/LSTM/Transformer temporal predictors with physics-based predictions; test hybrid residual learning only after baselines.
8. Evaluate sensor delays, dropout, disagreement, weather, rare hazards and domain shifts.
9. Treat outputs as driver-assistance intelligence only; no autonomous steering/braking control claim.

### Automatic ground truth
Simulator object positions/velocities/trajectories, road geometry, ego vehicle state, TTC derived from declared equations, and simulator hazard-event state. Store coordinate frames and time conventions.

### Model candidates
DETR/D-FINE; SAM 2.1; DINOv2; ByteTrack; TCN/LSTM/Transformer; sensor fusion; physics-based world models.

### Evaluation
- Hazard event recall/precision and PR-AUC by hazard type.
- Warning lead-time distribution.
- TTC MAE/RMSE where TTC is defined.
- False alerts per simulated hour/distance.
- Calibration and risk-coverage.
- Robustness under weather, occlusion, sensor delay/dropout and unseen scenarios.
- Latency/resource profile on named hardware.

### Ablations
Camera only vs camera+depth vs multimodal; physics vs learned vs hybrid; frame vs temporal; with/without tracking; sensor fault stress.

### Main risks / controls
TTC is undefined or misleading for some trajectories; mark those cases unknown. Synthetic driving results do not establish roadworthiness or compliance. No dangerous real-road tests.

## V02 — ECHO-Safe: Evidence-Conditioned Road-Hazard Warnings

**Research question:** Does explicit evidence sufficiency checking reduce unsupported hazard alerts while retaining acceptable recall for known hazards?

### Method
1. Create paired counterfactual scenes: true hazard vs visually similar non-hazard; vary geometry and context while controlling nuisance factors.
2. Simulate sensor noise, missing streams, disagreement, delayed timestamps, occlusion and corrupted calibration.
3. Generate labels for true hazard state, sensor availability, injected fault/noise and evidence sufficiency using pre-registered deterministic rules.
4. Build a rule-based evidence verifier before learned components. Define minimum evidence by hazard class and sensor combination.
5. Compare perception candidates (DINOv2, DETR/D-FINE, optional SAM 2.1) and temporal/fusion candidates.
6. Add uncertainty calibration and an abstention state. Distinguish `HAZARD_SUPPORTED`, `NO_HAZARD_SUPPORTED` and `INSUFFICIENT_EVIDENCE`.
7. Conduct ablations with and without evidence checking, calibration, sensor agreement and OOD screening.
8. Audit unsupported alerts and missed events separately. Do not tune on the locked test set.

### Automatic ground truth
Simulator hazard state; sensor availability; injected noise/fault; timestamp freshness; cross-sensor disagreement; deterministic evidence sufficiency rule. The evidence rule must be fixed before test evaluation.

### Model candidates
DINOv2; DETR/D-FINE; SAM 2.1; TCN/Transformer; sensor fusion; calibration methods; OOD screening; deterministic evidence verification.

### Evaluation
- Unsupported-alert rate (primary safety-oriented metric).
- Missed-event rate / hazard recall.
- Precision and PR-AUC by hazard class.
- Calibration and risk-coverage.
- Abstention coverage and reasons.
- Robustness to sensor dropout, disagreement, delay and counterfactual lookalikes.
- Compare ECHO-Safe vs identical system with evidence checks disabled.

### Ablations
Evidence rule on/off; one vs multiple sensors; with/without temporal context; calibrated vs raw scores; OOD gate on/off.

### Main risks / controls
An evidence rule can suppress real hazards if too strict. Report unsupported alerts and missed hazards together; do not optimize one while concealing the other. This is a warning-support research system, not a vehicle-control authority.

---

# 7. AI Step-Through Scooter

## M01 — Flood-Hazard Perception and Water-Depth Estimation

**Research question:** Can a rider-view perception system identify flood-water regions and estimate water depth relative to the road using explicit geometric references and uncertainty?

### Method
1. Generate synthetic road/flood scenes with road profile, curb/edge geometry, water-surface height, turbidity, reflections, rain, illumination and camera pose.
2. Render RGB, depth and semantic geometry with a known water-surface plane and road reference.
3. Derive water depth from the difference between water-surface elevation and road elevation at the same location in a shared coordinate frame.
4. Create masks/boxes from scene geometry. Keep reflective/transparent/occluded pixels unknown when the renderer cannot provide reliable labels.
5. Compare DETR/D-FINE detection and SAM 2.1 segmentation candidates; DINOv2 features where useful.
6. Compare geometry/calibration-based depth with Depth Pro/DPT RGB-only candidates. Monocular depth is not water depth ground truth.
7. Estimate hazard state from depth, uncertainty and declared vehicle operating envelope; abstain when road reference or water surface cannot be reliably observed.
8. Evaluate sensor faults and reflections. Never test by riding into dangerous floodwater.

### Automatic ground truth
Simulator water-surface level, road geometry/elevation, camera calibration and reference water depth computed geometrically. Record exact sampling location and coordinate frame.

### Model candidates
DETR/D-FINE; SAM 2.1; DINOv2; Depth Pro/DPT; sensor fusion; uncertainty and OOD methods.

### Evaluation
- Water-region segmentation IoU and hazard precision/recall.
- Water-depth MAE/RMSE by depth range and visibility condition.
- Warning lead time in simulation.
- False-alert rate and missed-hazard rate.
- Calibration, abstention and unknown coverage.
- Robustness to reflections, turbidity, rain, night and missing road reference.

### Ablations
RGB vs RGB+depth; segmentation vs geometry; monocular depth vs calibrated reference; clear vs turbid/reflected water; sensor faults.

### Main risks / controls
Water reflections, refraction and hidden road geometry make monocular depth unreliable. Do not infer safe wading depth without validated vehicle-specific limits. No hazardous floodwater riding tests.

## M02 — Action-Conditioned Hybrid World Models

**Research question:** Can a physics-based two-wheeler dynamics model combined with a learned temporal residual predict short-horizon vehicle state under varied actions and road conditions, while identifying OOD regimes?

### Method
1. Build a documented two-wheeler dynamics simulator with explicit assumptions for mass, geometry, tyre/contact, suspension and rider input.
2. Generate action sequences for speed, acceleration, braking, steering/lean input and road conditions within a bounded simulation envelope.
3. Log pose, velocity, acceleration, yaw rate, angular velocity and dynamic state from the simulator.
4. Establish physics-only and simple kinematic baselines.
5. Train temporal candidates (TCN/LSTM/GRU/Transformer) to predict state or residuals. Compare physics-only, learned-only and hybrid physics+residual models.
6. Add sensor fusion and realistic noise/delay after ideal-simulator performance is characterized.
7. Evaluate counterfactual action sequences and unseen combinations of speed, curvature, friction and disturbance.
8. Add OOD screening and uncertainty; abstain outside validated dynamics envelope.
9. LoRA is optional only for an eligible pretrained encoder with adaptation rights, model hash, baseline and confirmed free compute. It is not presumed useful for small structured telemetry.
10. Outputs are predictive estimates and warnings only; never command steering, throttle or brakes.

### Automatic ground truth
Physics simulator vehicle pose, velocity, acceleration, yaw rate and dynamic states, with units, coordinate frames, integrator/time-step and simulator version retained.

### Model candidates
Physics-based vehicle dynamics; TCN/LSTM/GRU; Transformer temporal models; hybrid neural-physics residual models; sensor fusion; OOD screening; optional LoRA for a justified encoder only.

### Evaluation
- State prediction MAE/RMSE by horizon.
- Yaw-rate and lateral/longitudinal acceleration error.
- Calibration and prediction-interval coverage.
- OOD detection AUROC/AUPRC and false acceptance rate.
- Performance under counterfactual actions and parameter shifts.
- Stability/physical-constraint violations in simulation.

### Ablations
Physics-only vs learned-only vs hybrid; short vs long horizon; ideal vs noisy sensors; with/without OOD gate; nominal vs shifted vehicle parameters.

### Main risks / controls
A simplified simulator may omit tyre dynamics, rider behaviour and road interaction. State predictions are not control safety evidence. Do not connect outputs to vehicle actuators.

---

# 8. Shared implementation order and deliverables

## Fast-track order
The order below maximizes reuse while preserving topic-specific validity.

1. **Common synthetic contract:** generator metadata, deterministic seeds, scene/episode IDs, coordinate frames, timestamps, units and hash manifest.
2. **Topic-specific generators:** C01 appearance/temporal; C02 orchard 3D; S01 terrain; S02 dynamics/contact; H01/H02 indoor occupancy/navigation; N01 luggage handling-event reconstruction; N02 privacy-preserving travel perception; V01/V02 driving/hazard counterfactuals; M01 flood geometry; M02 two-wheeler dynamics.
3. **Topic-specific GT validators:** check geometry projections, physical equations, event rules, unknown states, temporal consistency and split leakage.
4. **Classical/physics baselines:** run before pretrained model candidates.
5. **Model candidate screening:** license, origin/control, commercial use, adaptation rights, local resource and model-hash checks.
6. **Training runner:** reproducible config, deterministic seed, dataset hash, split manifest, baseline, checkpoint hash, logs and stop/resume support. Training remains blocked until every gate passes.
7. **Temporal/fusion/uncertainty:** only for topics with justified temporal or multi-sensor inputs.
8. **Evaluation:** locked split, per-condition reports, ablations, confidence intervals and failure analysis.
9. **Edge profiling:** after a valid model artifact exists; record exact device/runtime, latency, memory, power and thermal conditions.
10. **Safety/hardware validation:** separate hazard analysis, independent interlocks and controlled testing. Software metrics alone cannot pass this stage.

## Shared machine-readable output contract
Each topic generator should emit:
- `manifest.json`: generator/version, seed, topic, product, units, coordinate frames, modality inventory, provenance, rights state, file hashes and split assignment.
- `scenes/` or `episodes/`: source simulator states and scene parameters.
- `observations/`: RGB/depth/point cloud/telemetry as applicable.
- `labels/`: deterministic labels, formula/rule version, source state reference and known/unknown flag.
- `validation.json`: checks, counts, failures and validator version.
- `experiment_config.json`: model, seed, split hashes, hyperparameters and environment.
- `metrics.json` and `failure_cases/` for evaluation.

## Portfolio status at document creation
All 12 protocols are **DOCUMENTED / PROPOSED** in this file. This does not mean all 12 generators, validators, models, training jobs or experiments have been implemented or run. Each topic must progress independently through the evidence states. The shared runtime primitives and earlier synthetic vertical slice are reusable foundations, not completed topic pipelines.

## Publication readiness checklist (per topic)
- [ ] Research question and operational target fixed.
- [ ] Label ontology and `UNKNOWN` conditions defined.
- [ ] Generator and GT formula versioned.
- [ ] Split by independent scene/episode/entity.
- [ ] Rights/provenance/privacy/origin screening complete for every real asset/model.
- [ ] Classical/physics baseline run and logged.
- [ ] Candidate model selected with license and compute evidence.
- [ ] Training run reproducible with checkpoint hash.
- [ ] Locked evaluation and ablations completed.
- [ ] Failure analysis and limitations documented.
- [ ] Independent validation and acceptance criteria passed.


## PIRB — mandatory reliability evaluation for all 12 topics

PUI89 adopts the Physical Intelligence Reliability Benchmark (PIRB) as the shared evaluation protocol for all six products and twelve research topics. PIRB is not a new product or research topic. Every topic must consider P1 perception accuracy, P2 physical consistency, P3 counterfactual consistency, P4 uncertainty calibration, P5 fault tolerance, P6 generalization and P7 recovery/abstention. Applicability exclusions require written justification.

The companion specifications define metric formulas and topic-specific test mappings. Thresholds must be pre-registered per task; there is no universal cross-topic score. Synthetic GT must remain separate from physical evidence. No human annotation or pseudo-labels are allowed. UNKNOWN must be retained when evidence is insufficient. No PASS may be declared without executed tests and independent review.

**PIRB status:** DOCUMENTED / PROPOSED. Benchmark implementation, test execution and independent validation are NOT YET VERIFIED.

See the eight PIRB documents linked in the repository README under “Physical Intelligence Reliability Benchmark (PIRB)”.
