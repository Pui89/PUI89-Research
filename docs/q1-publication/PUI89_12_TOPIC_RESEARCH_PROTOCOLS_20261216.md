# PUI89 — 12-Topic Research Protocols
**Version:** 1.1  
**Date:** 17 December 2026  
**Portfolio:** 6 products × 2 primary topics = 12 research topics  
**Research mode:** synthetic-first, zero-cost/local-first, evidence-gated

**ภาษา:** [ฉบับภาษาไทย (Thai version)](./PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.th.md) | [English](./PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md)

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



## 1.3 Topic identity correction and source of truth
The canonical 12-topic product mapping is 2 topics per product. For AI NOMAD, the active identities are **N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data** and **N02 — Privacy-Preserving Context-Aware Travel Environment Perception**. The former wheel–terrain interaction and traversability/mobility-failure definitions previously present under N01/N02 are **deprecated legacy scope**, not active AI NOMAD topics. They must not be used to select AI NOMAD datasets, ground truth, models, metrics or manuscripts. This correction changes topic identity/scope only; it does not imply implementation, training, testing, novelty clearance or validation. See `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` for the portfolio-wide source of truth.

### 1.4 Evidence states
`PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED`

A method in this document is a research plan, not evidence that code, training, tests or validation have been completed. Never advance a status without logs, hashes, artifacts and reproducible commands.

---

# 2. Coconut Harvest AI

## C01 — Automatic Coconut Appearance-Group Classification under Visual Variations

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

## C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction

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

## S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation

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

## S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies

**Research question:** Can synchronized body, IMU, joint and contact signals distinguish terrain-induced vibration from robot/system anomalies across terrain, gait, payload and sensor-condition changes?

**Hypothesis:** A physics-informed temporal model that conditions on terrain/contact excitation will reduce false robot-anomaly alarms and improve injected-fault detection versus vibration-only thresholds and an unconditioned temporal baseline, at a predeclared false-alarm budget.

### Method
1. Simulate nominal quadruped operation across controlled terrain profiles, gait, speed, payload and contact conditions.
2. Record synchronized IMU, body motion, joint position/velocity/torque, foot contact/force, terrain profile and simulator fault state.
3. Create separate deterministic event labels for external terrain excitation, normal robot response, injected robot/system anomaly, sensor fault and UNKNOWN.
4. Inject bounded faults such as actuator degradation, joint friction/torque change, looseness-like parameter shift and sensor bias/dropout. Keep fault parameters distinct from terrain interventions.
5. Establish vibration threshold, spectral-feature and physics-residual baselines before TCN/LSTM/GRU or hybrid models.
6. Compare terrain-conditioned residuals with unconditioned anomaly detection. Preserve timestamps and sensor calibration metadata.
7. Split by terrain layout, gait, payload and episode; hold out combinations for OOD evaluation.
8. Evaluate source attribution, fault detection and anomaly onset separately. Do not claim physical fault diagnosis or autonomous recovery.

### Automatic ground truth
Simulator terrain/contact excitation, body/joint dynamics, actuator/system parameters, injected fault schedule and sensor-fault schedule. Version deterministic rules that distinguish terrain event, robot anomaly, sensor fault and UNKNOWN. AI predictions are never labels.

### Model candidates
Vibration/spectral thresholds; physics residuals; Random Forest/XGBoost; TCN/temporal CNN; LSTM/GRU; hybrid physics-plus-temporal residual models.

### Evaluation
- Robot/system anomaly precision, recall, F1 and PR-AUC.
- Terrain-vs-robot-vs-sensor source-attribution macro-F1.
- Fault/anomaly onset delay and warning lead-time distribution.
- False alarms per simulated operating hour.
- Physics/dynamics residual and consistency under nominal terrain excitation.
- Calibration, UNKNOWN coverage and risk-coverage.
- Generalization to held-out terrain, gait, payload and fault parameters.

### Ablations
IMU-only vs IMU+joint vs full contact telemetry; threshold vs physics residual vs learned temporal model; terrain-conditioned vs unconditioned model; nominal vs sensor-faulted streams; seen vs held-out gait/payload.

### Main risks / controls
Simulator fault injection may not represent real mechanical failure signatures. Terrain excitation and faults can co-occur; preserve multi-cause/UNKNOWN labels rather than forcing a single cause. No physical diagnosis or safety certification from simulation alone.

## H01 — Privacy-Preserving Identity-Free Occupancy Estimation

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

## H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment

**Research question:** Can multimodal home monitoring distinguish supported hazard, supported no-hazard and insufficient evidence while detecting sensor faults and contradictory evidence?

**Hypothesis:** A fault-aware evidence-fusion method will reduce unsupported hazard alerts relative to ordinary score-level fusion while keeping missed-hazard rate below a predeclared bound across sensor dropout, delay, drift and contradiction scenarios.

### Method
1. Generate controlled indoor hazard scenarios: smoke/heat proxy, water leak, abnormal humidity/temperature, electrical-load anomaly, door/window state and proximity events. Treat each as a simulated research signal, not a certified detector.
2. Emit physical-source state, sensor response, room/asset geometry and temporal event sequence from the simulator.
3. Define deterministic hazard states and event precursors. Generate separate sensor fault labels for missing, delayed, stuck, drifting, noisy and contradictory channels.
4. Establish per-sensor thresholds and simple rule/score-fusion baselines.
5. Implement an explicit evidence-sufficiency layer with three outputs: `HAZARD_SUPPORTED`, `NO_HAZARD_SUPPORTED`, `INSUFFICIENT_EVIDENCE`.
6. Compare early/late fusion and temporal models only after sensor timestamps, units and calibration are checked.
7. Inject counterfactual lookalikes and faults; hold out room layouts, event combinations and sensor configurations.
8. Keep alert recommendation separate from emergency response or control of electrical/gas systems.

### Automatic ground truth
Simulator hazard/event source state, source intensity, sensor response models, event timing, injected fault schedule and versioned deterministic evidence rules. Unknown or unobservable hazard state remains UNKNOWN.

### Model candidates
Deterministic sensor thresholds; Bayesian/rule fusion; Random Forest/XGBoost; TCN/LSTM; calibrated multimodal fusion; explicit fault-detection and abstention layer.

### Evaluation
- Hazard precision/recall, macro-F1 and PR-AUC by hazard type.
- Missed-hazard rate and unsupported-alert rate reported together.
- Hazard precursor warning lead time.
- Sensor-fault detection recall and fault-type macro-F1.
- Three-way decision accuracy and insufficient-evidence coverage.
- ECE/Brier score and risk-coverage under faults.
- Robustness to unseen room layouts, source intensity, sensor combinations and fault patterns.

### Ablations
Single sensor vs fusion; ordinary score fusion vs fault-aware fusion; with/without evidence-sufficiency gate; calibrated vs uncalibrated scores; nominal vs faulty sensors.

### Main risks / controls
Synthetic sensor responses are assumptions, not certified physical detector behaviour. The system must not replace smoke, fire, gas, electrical or water-safety devices. Report false negatives and unsupported alerts separately; do not hide one to improve the other.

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

## V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions

**Research question:** Can multimodal perception estimate road geometry, water extent/depth and road hazards under adverse weather while exposing unobservable or uncertain submerged regions?

**Hypothesis:** A geometry-referenced multimodal method will reduce water-depth and road/water hazard error versus RGB-only classification under visibility and weather shifts when a valid road reference is observable.

### Method
1. Generate SUV-view driving scenes with road profiles, shoulders, curbs, water surfaces, puddles/flooding, debris, vehicles and weather/visibility variations.
2. Render RGB, depth, LiDAR-like geometry and vehicle telemetry with known calibration, timestamps and noise.
3. Derive road surface, water surface, road elevation, water depth at declared sampling points and hazard state from simulator geometry.
4. Keep submerged or occluded road geometry UNKNOWN when it cannot be observed or reliably derived.
5. Compare geometric/physics baselines, RGB-only perception and calibrated multimodal fusion.
6. Evaluate segmentation, depth and hazard-state estimation as separate tasks; do not collapse them into one accuracy score.
7. Use counterfactual flood progression, rainfall, visibility, road profile and sensor-fault interventions.
8. Do not infer SUV wading capability, safe crossing depth or roadworthiness from perception results.

### Automatic ground truth
Simulator road elevation/profile, water-surface geometry, camera/vehicle pose, calibration, rendered depth, object geometry, weather state and deterministic hazard rules. Water depth is computed between water surface and road reference in a shared coordinate frame; unobservable geometry is UNKNOWN.

### Model candidates
Geometry/physics rules; OpenCV calibration; DETR/D-FINE; SAM 2.1; DINOv2; depth/point-cloud processing; calibrated sensor fusion.

### Evaluation
- Road/water segmentation IoU and per-class precision/recall.
- Water-depth MAE/RMSE by depth range and visibility condition.
- Road-water geometric consistency error.
- Hazard precision/recall, PR-AUC and false-safe rate.
- Depth interval coverage, calibration and UNKNOWN/abstention coverage.
- Robustness by rainfall, visibility, reflection, road profile and sensor faults.

### Ablations
RGB vs RGB-D vs multimodal; geometry-only vs learned vs hybrid; with/without road reference; nominal vs degraded calibration; clear vs reflective/turbid water.

### Main risks / controls
Flood-depth methods and reference-object approaches already exist; the contribution must be grounded in the precise SUV-view, road/water geometry and adverse-condition evaluation. No safe-wading or vehicle-capability claims.

## V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention

**Research question:** Can asynchronous vehicle sensors produce a calibrated environment/risk state that explicitly exposes timestamp uncertainty, modality contradiction and sensor faults rather than silently fusing unreliable evidence?

**Hypothesis:** Time-aware fusion with freshness, contradiction and fault gates will reduce risk-estimation error and unsupported high-confidence hazard decisions versus naive synchronized-score fusion under controlled latency, dropout, drift and calibration faults.

### Method
1. Simulate vehicle and environment states with camera, depth/LiDAR-like, IMU, wheel and vehicle telemetry streams.
2. Assign independent timestamps, sampling rates, clock offsets, latency, jitter, calibration and dropout to each modality.
3. Derive world/vehicle state, hazard state and deterministic risk target from simulator state and predeclared rules.
4. Establish single-modality and naive late-fusion baselines.
5. Implement timestamp freshness/alignment checks and retain residual alignment error.
6. Add explicit contradiction and sensor-health outputs before risk fusion. Missing or stale data must not be silently imputed as valid evidence.
7. Propagate uncertainty from perception/state estimates to risk; add an `INSUFFICIENT_EVIDENCE` abstention state.
8. Evaluate fault combinations and unseen weather/route/sensor configurations. Outputs are decision support, not vehicle-control authority.

### Automatic ground truth
Simulator world/vehicle states, sensor acquisition timestamps, clock offsets, injected latency/jitter/dropout/drift, calibration state, modality source states and deterministic risk rules.

### Model candidates
Timestamp-aware deterministic fusion; Kalman/robust filtering; Bayesian fusion; Random Forest/XGBoost; TCN/temporal fusion; calibrated uncertainty and fault-detection methods.

### Evaluation
- Risk-state macro-F1/MAE and hazard PR-AUC.
- Temporal alignment residual and stale-data detection recall.
- Modality contradiction detection precision/recall.
- Sensor-fault detection recall by fault type.
- ECE/Brier/NLL and risk-coverage/abstention.
- Unsupported high-confidence risk rate and missed-hazard rate.
- Robustness to asynchronous sampling, latency, jitter, dropout, drift and calibration error.

### Ablations
Naive vs timestamp-aware fusion; with/without freshness gate; with/without contradiction output; with/without sensor-health gate; calibrated vs uncalibrated risk; single vs multiple modalities.

### Main risks / controls
V02 is an evidence-fusion/risk-state topic, not a second road/water perception topic. Keep V01 focused on road/water perception and geometry. No autonomous steering/braking authority or vehicle safety certification.

## M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment

**Research question:** Can rider-view perception estimate water depth relative to local road geometry and assess a two-wheel-specific mobility hazard envelope while abstaining when road or water references are unobservable?

**Hypothesis:** Co-located road-reference geometry with explicit UNKNOWN handling will reduce overconfident water-depth errors and false-safe hazard decisions under reflections, turbidity and camera-pose changes versus RGB-only water classification/depth estimates.

### Method
1. Generate scooter/rider-view scenes with road cross-section, camber, curb/edge, water-surface height, turbidity, reflection, rain, lighting and camera pose.
2. Render RGB, depth and geometric scene state with known road and water surfaces.
3. Compute water depth at declared points from water-surface elevation minus local road elevation in a shared coordinate frame.
4. Define two-wheel hazard-envelope outputs from declared vehicle geometry/clearance assumptions; keep the envelope as a simulation parameter, not a certified safe-riding threshold.
5. Mark reflection/refraction/occlusion cases UNKNOWN when reliable geometry is unavailable.
6. Compare geometry/physics baselines, RGB-only estimates and calibrated RGB-D/multimodal methods.
7. Evaluate counterfactual water level, camber, turbidity, reflection, road profile and viewpoint changes.
8. No dangerous floodwater riding tests and no safe-riding guarantee.

### Automatic ground truth
Simulator road profile/elevation, water-surface geometry, rider-view camera pose/calibration and geometrically computed local depth; declared scooter geometry/clearance parameters and deterministic hazard-envelope rules.

### Model candidates
Geometry/physics rules; OpenCV calibration; DETR/D-FINE; SAM 2.1; DINOv2; depth/point-cloud processing; uncertainty and OOD methods.

### Evaluation
- Water-region IoU and hazard precision/recall.
- Local water-depth MAE/RMSE and road-water elevation consistency.
- Two-wheel hazard-envelope classification macro-F1 and false-safe rate.
- Error by camber, curb, turbidity, reflection, depth and camera pose.
- Depth interval coverage, calibration and UNKNOWN/abstention coverage.
- Robustness to night/rain/reflection and missing road reference.

### Ablations
RGB vs RGB-D; monocular estimate vs calibrated geometry; with/without road reference; geometry-only vs learned; clear vs turbid/reflected water; nominal vs perturbed camera pose.

### Main risks / controls
Generic flood-depth estimation is established prior work. The distinct task is rider-view depth relative to local road profile plus a two-wheel-specific hazard envelope. Do not recommend riding through floodwater or assert a safe crossing depth.

## M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults

**Research question:** Can physics-guided temporal residuals detect incipient two-wheel instability and distinguish physical disturbances from sensor faults within a declared vehicle/rider simulation envelope?

**Hypothesis:** A hybrid physics-plus-temporal residual model will improve instability-event detection and reduce false alarms versus physics-only and learned-only baselines under parameter shifts, road disturbances and injected sensor faults.

### Method
1. Build a documented two-wheel dynamics simulator with explicit mass, geometry, tyre/contact, suspension and rider-input assumptions.
2. Generate controlled speed, steering, braking, lean, road-profile, friction and payload conditions within a declared envelope.
3. Record pose, velocity, acceleration, yaw rate, angular velocity, contact state, rider inputs and simulator stability indicators.
4. Inject sensor bias, drift, delay, dropout and scale faults separately from physical disturbances such as road excitation, friction change and braking/steering transients.
5. Define deterministic instability events from simulator state and pre-registered physical thresholds; keep uncertain transitions UNKNOWN.
6. Compare physics residuals, threshold baselines, learned temporal models and hybrid physics-plus-temporal residuals.
7. Evaluate multi-horizon warning, disturbance-vs-sensor-fault attribution and OOD rejection on held-out parameters/actions/roads.
8. Keep all outputs as estimation/warning only; do not connect to steering, throttle or braking actuators.

### Automatic ground truth
Simulator pose/velocity/acceleration/yaw/roll states, contact state, rider inputs, vehicle parameters, physical disturbance schedule, injected sensor-fault schedule and deterministic instability rules.

### Model candidates
Two-wheel dynamics equations; Kalman/robust state estimators; physics residual thresholds; TCN/LSTM/GRU; hybrid neural-physics residual models; OOD and uncertainty estimation.

### Evaluation
- State MAE/RMSE by prediction horizon.
- Instability event precision/recall/F1, PR-AUC and warning lead-time distribution.
- Physical dynamics residual and constraint-violation rate.
- Physical-disturbance vs sensor-fault attribution macro-F1.
- False alarms per simulated hour and missed-instability rate.
- Calibration, OOD detection and false acceptance outside the declared envelope.
- Robustness by speed, steering/braking input, friction, payload, road and sensor fault.

### Ablations
Physics-only vs learned-only vs hybrid; IMU-only vs IMU+wheel vs full telemetry; with/without sensor-health gate; nominal vs shifted vehicle parameters; physical disturbance vs sensor fault.

### Main risks / controls
Motorcycle state estimation and roll-angle estimation have substantial prior art. Novelty cannot rest on generic state estimation; it must be demonstrated in the precise combination of physics residuals, instability events, disturbance/fault separation and declared OOD envelope. No riding safety certification.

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
