# PUI89 — 12-Topic Research Alignment Matrix

**Version:** 1.1 (N02 reopened for fast-track screening)  
**Date:** 19 December 2026  
**Status:** DOCUMENTED / PROPOSED — design alignment only. No experiment is claimed executed.  
**Source of truth:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`  
**Protocol:** `PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md`

## 1. Purpose and decision rule

This matrix connects each canonical topic to one falsifiable research question, a directional hypothesis, controllable independent variables, automatic ground truth, primary outcomes and a falsification/stop condition. It is intended to prevent title drift, target leakage, invalid labels and duplicate topics.

A hypothesis is not supported merely because a model obtains high accuracy on synthetic data. A topic advances only if:
- The closest-work review supports a defensible research gap (G1).
- The target and GT are independently defined, deterministic, rights-cleared and reproducible (G2/G3).
- Baselines, splits, metrics and thresholds are frozen before locked testing (G4).
- Results beat relevant baselines with uncertainty and failure analysis (G5).
- Independent reproduction supports the stated claim (G6).

## 2. Topic alignment

### C01 — Automatic Coconut Appearance-Group Classification under Visual Variations
- **Research question:** Can deterministic visual descriptors and temporal evidence classify four operational external-appearance groups consistently under lighting, viewpoint, texture, blur and occlusion changes?
- **Hypothesis:** A calibrated appearance representation with temporal consistency and abstention will reduce worst-condition group error and unjustified class flips versus a deterministic HSV/texture baseline, without increasing forced classification of ambiguous samples.
- **Independent variables / interventions:** Illumination, shadow, camera angle, distance, blur, texture/material parameters, occlusion, sequence duration and held-out object/generator parameters.
- **Automatic GT:** Procedural material/appearance parameters and versioned deterministic four-group mapping; ambiguous boundaries are UNKNOWN.
- **Primary outcomes:** Macro-F1; worst-condition F1; paired nuisance-condition consistency; unjustified temporal flips/sequence; ECE/Brier; selective risk and UNKNOWN coverage.
- **Falsification / stop:** Stop or redefine if the four groups cannot be specified without subjective human judgement, if deterministic boundaries are unstable, or if the proposed method does not improve on simple rules under predeclared conditions.
- **Boundary:** External appearance only; not biological maturity, internal quality, cultivar, harvest readiness or safe harvesting.

### C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction
- **Research question:** Can geometry-supervised perception localize visible coconut targets in 3D and quantify range/position uncertainty under occlusion and multi-view changes?
- **Hypothesis:** Calibrated multi-view geometry with visibility-aware uncertainty will reduce 3D localization error and false acceptance under partial occlusion versus single-view and detector-only baselines.
- **Independent variables / interventions:** View count/baseline, camera pose/calibration perturbation, target range, occlusion fraction, lighting, clutter and visible surface fraction.
- **Automatic GT:** Known 3D object geometry/transforms, camera intrinsics/extrinsics, z-buffer/depth buffer, projected masks/boxes and exact camera/world coordinates.
- **Primary outcomes:** 3D centre/range MAE/RMSE; reprojection error; detection AP by range/occlusion; uncertainty interval coverage; fully-occluded false acceptance.
- **Falsification / stop:** Stop the multi-view contribution if calibrated multi-view geometry does not outperform single-view/geometry baselines on held-out occlusion and calibration conditions.
- **Boundary:** Localization is not reachability, collision-free manipulation or safe harvesting.

### S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation
- **Research question:** Can terrain geometry and sensor observations estimate traversability conditional on a declared quadruped geometry, gait and operating envelope while abstaining outside that envelope?
- **Hypothesis:** Robot/gait-conditioned physics features plus calibrated uncertainty will reduce false-safe predictions versus generic terrain classification and geometry-only baselines on held-out terrain/configuration combinations.
- **Independent variables / interventions:** Terrain slope, roughness, step/gap, friction, compliance, moisture, robot footprint, gait, speed, payload and sensor degradation.
- **Automatic GT:** Terrain mesh/height map, local geometry, contact/support state, simulator robot configuration and deterministic traversability rules.
- **Primary outcomes:** Traversability PR-AUC; false-safe rate; terrain-class macro-F1; physics constraint violations; calibration/risk-coverage; UNKNOWN coverage.
- **Falsification / stop:** Stop if labels are not tied to explicit robot/gait assumptions, simulator outputs cannot support reproducible contact/clearance GT, or the method fails to reduce false-safe errors versus physics baselines.
- **Boundary:** No universal safe-terrain label and no physical traversability validation claim.

### S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies
- **Research question:** Can synchronized body, IMU, joint and contact signals distinguish terrain-induced vibration from robot/system anomalies across terrain, gait, payload and sensor-condition changes?
- **Hypothesis:** Terrain-conditioned physics residuals will reduce false robot-anomaly alarms and improve injected-fault detection versus vibration-only thresholds and unconditioned temporal baselines at a predeclared false-alarm budget.
- **Independent variables / interventions:** Terrain excitation, gait, speed, payload, actuator/system parameter shifts, sensor bias/drift/dropout/delay and fault onset.
- **Automatic GT:** Simulator terrain/contact excitation, body/joint dynamics, actuator/system parameters, injected fault schedule and sensor-fault schedule; deterministic multi-cause/UNKNOWN rules.
- **Primary outcomes:** Anomaly PR-AUC/F1; terrain-vs-robot-vs-sensor attribution macro-F1; onset delay; false alarms per simulated hour; physics residual; fault recall; calibration.
- **Falsification / stop:** Stop the claimed separation if the model cannot distinguish terrain-only disturbance from injected robot faults on held-out combinations or only improves by suppressing all alarms.
- **Boundary:** No physical fault diagnosis or autonomous recovery certification.

### H01 — Privacy-Preserving Identity-Free Occupancy Estimation
- **Research question:** Can a home robot estimate occupancy and obstacles without identity recognition, persistent identifiers or cross-session tracking while measuring privacy leakage and task utility?
- **Hypothesis:** A task-specific identity-free occupancy representation will retain occupancy/obstacle utility while reducing measurable identity leakage versus an unrestricted visual representation under a declared threat model.
- **Independent variables / interventions:** Occupant count/position, room layout, occlusion, lighting, sensor modality/resolution, privacy transformation and session reset.
- **Automatic GT:** Simulator occupancy cells, agent geometry/position, obstacle geometry, visibility and sensor state; simulator identity is evaluator-only and never a model target.
- **Primary outcomes:** Occupancy IoU/recall; obstacle recall; privacy leakage under declared attacker probes; privacy-utility frontier; retention/session-isolation audit; calibration.
- **Falsification / stop:** Stop privacy claims if leakage probes still recover identity-bearing attributes above predeclared limits, or occupancy utility collapses without a measurable privacy benefit.
- **Boundary:** No face recognition, demographic inference, cross-session identity or legal-compliance claim.

### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment
- **Research question:** Can multimodal home monitoring distinguish supported hazard, supported no-hazard and insufficient evidence while detecting sensor faults and contradictory evidence?
- **Hypothesis:** Fault-aware evidence fusion will reduce unsupported hazard alerts versus ordinary score fusion while keeping missed-hazard rate below a predeclared bound under sensor faults.
- **Independent variables / interventions:** Hazard source/type/intensity, room layout, event precursor, sensor availability, delay, drift, stuck values, noise and cross-sensor contradiction.
- **Automatic GT:** Simulator hazard/event source state, source intensity, sensor response models, event timing, injected fault schedule and versioned evidence rules.
- **Primary outcomes:** Hazard PR-AUC/recall; missed-hazard and unsupported-alert rates; precursor lead time; fault detection recall; three-way decision accuracy; ECE/Brier/risk-coverage.
- **Falsification / stop:** Stop if the three-way decision is not better than simple fault-aware rules, or if reducing unsupported alerts violates the predeclared missed-hazard bound.
- **Boundary:** Not a replacement for certified smoke/fire/gas/electrical/water safety devices or emergency response.

### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data
- **Research question:** Can time-aligned inertial and handling telemetry reconstruct luggage handling events and quantify impact exposure across orientation, payload and transport conditions without treating impact as proof of physical damage?
- **Hypothesis:** Temporal features plus payload/configuration-aware physics indicators will improve event reconstruction over peak-acceleration thresholds under sensor noise, missing samples and held-out handling sequences.
- **Independent variables / interventions:** Handling sequence, impact direction/magnitude, orientation, payload, sensor placement, vibration, sampling rate, bias, delay and dropout.
- **Automatic GT:** Rigid-body simulator state, contact events/impulses, acceleration/angular velocity, sensor transforms, payload and deterministic event rules.
- **Primary outcomes:** Event macro-F1; event boundary/onset/duration error; impact exposure/impulse MAE; calibration; UNKNOWN coverage; robustness to held-out handling sequences.
- **Falsification / stop:** Stop if the method does not beat threshold/rule baselines for event reconstruction, or if labels cannot distinguish ordinary handling from defined impact events.
- **Boundary:** Impact exposure is not confirmed damage. Damage diagnosis requires independent physical damage GT and a separate approved protocol.


### V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions
- **Research question:** Can multimodal perception estimate road geometry, water extent/depth and road hazards under adverse weather while exposing unobservable or uncertain submerged regions?
- **Hypothesis:** Geometry-referenced multimodal perception will reduce water-depth and road/water hazard error versus RGB-only classification under weather/visibility shifts when a valid road reference is observable.
- **Independent variables / interventions:** Water level, road profile, rainfall, visibility, reflection, turbidity, vehicle pose/speed, camera/LiDAR calibration and sensor faults.
- **Automatic GT:** Simulator road elevation/profile, water-surface geometry, camera/vehicle pose, calibration, depth, weather and deterministic hazard rules.
- **Primary outcomes:** Road/water IoU; water-depth MAE/RMSE; road-water geometric consistency; hazard PR-AUC/recall; false-safe rate; depth interval coverage and UNKNOWN coverage.
- **Falsification / stop:** Stop if geometry reference does not improve depth/hazard performance over relevant flood-depth baselines, or if unobservable submerged regions are forced into known labels.
- **Boundary:** No SUV wading capability, safe-crossing-depth or roadworthiness claim.

### V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention
- **Research question:** Can asynchronous vehicle sensors produce a calibrated environment/risk state that explicitly exposes timestamp uncertainty, modality contradiction and sensor faults?
- **Hypothesis:** Timestamp freshness, contradiction and sensor-health gates will reduce risk error and unsupported high-confidence hazard decisions versus naive fusion under controlled asynchronous faults.
- **Independent variables / interventions:** Sampling rates, clock offsets, latency, jitter, dropout, drift, calibration error, weather, route and modality disagreement.
- **Automatic GT:** Simulator world/vehicle state, sensor acquisition timestamps, clock offsets, injected latency/jitter/dropout/drift, calibration state and deterministic risk rules.
- **Primary outcomes:** Risk-state macro-F1/MAE and hazard PR-AUC; alignment residual; stale-data and contradiction detection; fault recall; ECE/Brier/NLL; unsupported high-confidence rate; risk-coverage.
- **Falsification / stop:** Stop if the method does not outperform naive and established fusion baselines under predeclared asynchronous fault conditions, or if abstention hides missed hazards.
- **Boundary:** V02 is evidence fusion/risk estimation, not road/water perception or autonomous steering/braking authority.

### M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment
- **Research question:** Can rider-view perception estimate water depth relative to local road geometry and assess a two-wheel-specific mobility hazard envelope while abstaining when road or water references are unobservable?
- **Hypothesis:** Co-located road-reference geometry and explicit UNKNOWN handling will reduce overconfident depth errors and false-safe decisions under reflection/turbidity versus RGB-only estimates.
- **Independent variables / interventions:** Water level, road cross-section/camber, curb, turbidity, reflection, rainfall, camera pose, visibility and declared scooter geometry/clearance.
- **Automatic GT:** Simulator road profile/elevation, water-surface geometry, rider-view camera pose/calibration, local geometric depth and deterministic two-wheel hazard-envelope rules.
- **Primary outcomes:** Water IoU; local depth MAE/RMSE; road-water consistency; hazard-envelope macro-F1; false-safe rate; depth coverage/calibration; UNKNOWN coverage.
- **Falsification / stop:** Stop if rider-view road-reference geometry does not improve depth/false-safe outcomes over generic flood-depth baselines, or if the two-wheel envelope cannot be defined from explicit parameters.
- **Boundary:** Distinct from SUV V01 by rider viewpoint, local road-profile GT and two-wheel hazard outcome. No dangerous floodwater riding or safe-riding guarantee.

### M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults
- **Research question:** Can physics-guided temporal residuals detect incipient two-wheel instability and distinguish physical disturbances from sensor faults within a declared vehicle/rider simulation envelope?
- **Hypothesis:** Hybrid physics-plus-temporal residuals will improve instability detection and reduce false alarms versus physics-only and learned-only baselines under parameter shifts, road disturbances and sensor faults.
- **Independent variables / interventions:** Speed, steering/braking/lean input, road profile, friction, payload, vehicle parameters, physical disturbance, sensor bias/drift/delay/dropout.
- **Automatic GT:** Simulator pose/velocity/acceleration/yaw/roll, contact state, rider inputs, vehicle parameters, disturbance schedule, sensor-fault schedule and deterministic instability rules.
- **Primary outcomes:** State MAE/RMSE by horizon; instability F1/PR-AUC/lead time; dynamics residual/constraint violations; disturbance-vs-sensor-fault attribution; false alarms; OOD false acceptance; calibration.
- **Falsification / stop:** Stop if hybrid residuals do not outperform physics-only and learned-only baselines on held-out parameter/fault combinations, or if sensor faults are confused with physical instability.
- **Boundary:** Not generic roll-angle estimation, actuator control or riding safety certification.

### N02 — Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage\n- **Research question:** Under controlled simulated luggage motion and environmental exposure, does motion-conditioned multimodal compensation improve event-level environmental hazard attribution and reduce false alarms versus non-compensated and threshold baselines under a declared energy budget?\n- **Hypothesis:** Conditioning environmental sensor interpretation on synchronized IMU motion state, sensor response dynamics and timestamp uncertainty will improve attribution and calibration under motion-induced artefacts versus otherwise identical methods without motion compensation.\n- **Independent variables / interventions:** Environmental exposure pattern; translation/rotation/vibration; payload and sensor orientation; response lag/cross-sensitivity; timestamp offset/jitter; sampling/duty cycle; noise, drift, dropout and stuck-at faults.\n- **Automatic GT:** Separate simulator latent state for true environmental exposure, luggage pose/motion, sensor transfer/lag, sensor faults and observed measurements; versioned deterministic event rules; ambiguous cases are UNKNOWN.\n- **Primary outcomes:** Event-level macro-F1; false alarms per simulated luggage-hour; event delay; per-class precision/recall; calibration; risk-coverage/UNKNOWN rate; robustness on held-out motion × exposure × fault combinations; measured energy or explicitly labelled proxy.\n- **Falsification / stop:** Stop if the method does not outperform the strongest simple baseline on pre-registered held-out conditions, if performance collapses under timestamp/fault shifts, or if gains require unacceptable energy cost.\n- **Boundary:** Environmental-event attribution under motion, not N01 handling-event reconstruction, generic travel-scene perception, confirmed damage diagnosis, certified hazard detection or real-world safety.\n\n## 3. Cross-topic separation and anti-duplication controls

| Pair | Required separation |
|---|---|
| C01 / C02 | Appearance-group classification vs 3D target localization and geometry. |
| S01 / S02 | Terrain traversability conditional on robot/gait vs temporal attribution of terrain excitation and robot/system anomaly. |
| H01 / H02 | Identity-free occupancy/privacy utility vs multimodal hazard state and sensor-fault evidence. |
| V01 / M01 | SUV-view all-weather road/water perception vs rider-view local water depth and two-wheel hazard envelope; distinct viewpoint, GT sampling and primary outcome. |
| V01 / V02 | Road/water perception and geometry vs asynchronous sensor integrity and risk fusion. |
| M01 / M02 | Floodwater/road geometry and mobility hazard vs dynamic stability/anomaly under disturbances and sensor faults. |
| S02 / M02 | Quadruped terrain-vibration/system anomaly vs two-wheel instability and disturbance/fault separation; different dynamics, GT and event definitions. |

## 4. Common experimental safeguards

- Use episode/scene/configuration-disjoint splits; never split adjacent frames randomly.
- Freeze definitions, thresholds, baselines and test split before final evaluation.
- Report unknown/abstained samples and coverage; do not convert UNKNOWN into negative.
- Use paired counterfactual interventions and multiple seeds where feasible.
- Report confidence intervals and worst-condition results, not only aggregate accuracy.
- Separate synthetic GT from any future physical measurements.
- Keep model outputs out of the GT pipeline.
- Check dataset/model rights, provenance, privacy, origin/control and SHA-256 before use.
- No human annotation, manual label correction or pseudo-labels.
- No paid services, paid API, paid cloud/GPU, Kaggle or unapproved GitHub Actions.

## 5. Status

All 11 remaining entries are research-design proposals aligned to the canonical registry. This matrix does not show that generators, datasets, experiments, training or validations have been completed. G1 remains HOLD for all 11 until systematic/full-text closest-work review is complete. G2–G8 remain evidence-gated and must not be marked PASS without artifacts.
