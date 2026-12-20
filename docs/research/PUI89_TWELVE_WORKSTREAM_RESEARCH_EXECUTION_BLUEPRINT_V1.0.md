# PUI89 Twelve-Topic Research Execution Blueprint — Canonical Registry

**Version:** 2.0 | **Date:** 2026-12-20  
**Status:** Research design only; no dataset, training, testing or validation is implied.

**Naming authority:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`

## Active canonical workstreams

| ID | Product | Canonical topic | Synthetic data and automatic ground truth |
|---|---|---|---|
| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations | synthetic appearance attributes, material properties and controlled illumination |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | synthetic scene geometry, camera calibration and occlusion state |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | terrain geometry, robot footprint, gait/capability limits and simulator state |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | known terrain excitation, actuator/structural fault injection and simulated sensor measurements |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation | synthetic occupancy state and scene geometry without identity labels |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | simulator hazard state, deterministic rules and injected sensor faults |
| N01 | AI NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | simulated event state, motion/contact geometry and sensor traces |
| N02 | AI NOMAD | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | thermal-network physics, known heat inputs, ambient/workload state and simulated temperature/power measurements |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | synthetic road/water geometry, vehicle pose and controlled visibility/weather state |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | simulator event time, sensor timestamps, injected faults and deterministic risk state |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | synthetic road-reference geometry, water surface/depth and camera pose |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | two-wheel dynamics, road excitation, simulated vehicle state and injected IMU faults |

## Research execution sequence

1. Define topic-specific simulator variables, scene factors, physical equations and deterministic GT.
2. Generate counterfactual synthetic scenarios with configuration hashes and fixed seeds.
3. Validate physical plausibility, GT consistency, distribution coverage and leakage.
4. Establish simple and strong baselines; predefine primary metrics, ablations and rejection criteria.
5. Evaluate on independent grouped synthetic test sets with uncertainty and UNKNOWN handling.
6. Only then screen real datasets for commercial/AI-training rights, provenance, privacy and SHA-256.
7. Keep synthetic, simulated, bench and physical evidence separate.

## N02 execution specification

N02 is the AI NOMAD thermal-management research topic. Build a parameterized thermal-network simulator for the luggage compute enclosure and passive heat-sink/fan system. Vary ambient temperature, workload/power, fan command/speed, thermal resistance/capacitance and fault conditions independently. Use simulator state and physical equations to label cooling degradation, fan failure, sensor fault and normal ambient/workload variation. Compare residual thresholding, model-based observers and temporal residual learning. Report temperature error, fault classification, detection delay, energy, thermal constraint violations and calibrated UNKNOWN/abstention. Product safety thresholds require separate engineering validation.

## Shared controls

- No human annotation, manual correction or AI pseudo-labels.
- AI predictions are never ground truth; unsupported state = UNKNOWN.
- Preserve source provenance, simulator version, generator hash, random seed and grouped splits.
- No claims of novelty PASS, real-world performance or product validation without evidence.

---

## Appendix A — Archived legacy P01–P12 blueprint

The previous P01–P12 workstream map and its P07/P08 NOMAD wheel-terrain definitions are retained below for traceability only. They are not active specifications.

# PUI89 Twelve-Workstream Research Execution Blueprint
**Version:** 1.0 | **Date:** 2026-12-08 | **Status:** Research design proposal — not experimental evidence

## Purpose and rules
Convert the twelve canonical research directions into falsifiable, Q1-oriented study plans. Each plan must be narrowed by a current literature review before claiming novelty. Q1 publication is an aspiration, not a guarantee. No paper may use a dataset, model, codebase, image, video, or tool until its exact commercial-use rights, provenance, and origin/control pass PUI89 gates. No Kaggle. No China-origin or China-controlled resources.

For each study, report dataset source and licence, sample counts, capture conditions, train/validation/test split logic, leakage controls, annotation agreement, baseline versions, hardware/runtime, random seeds, uncertainty calibration, statistical confidence intervals, failure cases, and limitations. Never fabricate results or citations.

## Portfolio map

| ID | Working research direction | Core scientific question | Main contribution to test |
|---|---|---|---|
| P01 | Grounded, uncertainty-aware four-stage coconut maturity assessment | Can multimodal visual evidence distinguish four agronomic maturity stages under orchard variation and abstain when evidence is insufficient? | Evidence-grounded maturity reasoning with calibrated uncertainty and expert-grounded labels |
| P02 | Multi-instance coconut detection/counting and 3D harvest-target localisation | Can a system count fruit instances and estimate reachable target geometry under occlusion and viewpoint variation? | Joint instance-level perception and uncertainty-aware 3D target localisation |
| P03 | Privacy-preserving, identity-free indoor hazard perception | Can hazards be detected and classified without identifying people or retaining unnecessary identity-bearing imagery? | Identity-free hazard representation and privacy-aware evaluation |
| P04 | Human-aware navigation and uncertainty-triggered safe-hold | Can navigation adapt to human proximity/intent uncertainty and enter safe-hold before unsafe motion? | Risk-conditioned navigation policy with explicit abstention/safe-hold trigger |
| P05 | Terrain/obstacle/slip-aware perception for quadruped locomotion | Can multimodal terrain cues predict traversability and slip risk before a foothold/route decision? | Terrain-conditioned risk estimation with calibrated uncertainty |
| P06 | Dynamic stability, balance-loss prediction and safe-recovery assessment | Can precursors predict loss of stability early enough to choose a safe stop/recovery response? | Temporal stability-risk prediction and recovery-state assessment |
| P07 | Free-space geometry and traversability for compact four-wheel mobility | Can compact-platform perception estimate free space and traversability across thresholds, ramps and clutter? | Geometry-to-traversability representation tailored to compact four-wheel mobility |
| P08 | Wheel–terrain interaction and mobility-failure prediction | Which exact model can predict wheel slip, immobilisation or loss of traction from action, terrain and vehicle-state evidence? | Action-conditioned wheel/terrain prediction; exact original paper title remains NOT RECOVERED |
| P09 | Evidence-grounded uncertainty-aware multimodal temporal world model for road hazards | Can a temporal model predict road/flood hazard evolution while exposing the evidence and uncertainty behind each prediction? | Evidence-grounded temporal world-state prediction with calibrated uncertainty |
| P10 | ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence | Can controlled challenge generation expose unsupported risk claims and improve evidence-conditioned hazard reasoning? | A falsifiable self-challenge/evidence-consistency method with measurable failure reduction |
| P11 | Uncertainty-aware flood-hazard perception and water-depth estimation for rider risk/advisory | Can multimodal road/water cues estimate water-depth intervals and identify out-of-distribution flood conditions? | Calibrated depth/risk intervals and conservative rider-advisory logic |
| P12 | Action-conditioned hybrid world models for predictive two-wheeler mobility | Can action-conditioned multimodal dynamics predict near-future vehicle state and mobility risk under changing road conditions? | Hybrid physical/data-driven predictive state model with uncertainty-aware advisory output |

## Study plans

### P01 — Four-stage coconut maturity
- **Question/hypothesis:** Test whether combining fruit, bunch, canopy/context and temporal cues improves four-stage classification over image-only appearance, while calibrated uncertainty identifies ambiguous or out-of-range samples.
- **Label protocol:** Young Green / Mature Green / Yellow / Brown; define stage by expert agronomic criteria and documented ground truth, not colour alone. Keep maturity stage separate from harvest readiness and internal flesh quality.
- **Data needed:** Orchard RGB images/video, whole-fruit and bunch views, distance/height metadata, cultivar/season/lighting context, expert labels and disagreement records. Post-harvest stem-end images from DOA 2361 are a separate domain and cannot substitute for orchard data.
- **Method candidates:** Grounded visual-language evidence extraction plus a compact visual classifier; compare late/early fusion and an uncertainty/abstention head. Select actual model families only after licence and literature review.
- **Baselines:** Expert-only inter-rater agreement; image-only classifier; conventional visual feature/classifier; strongest rights-cleared published baseline.
- **Metrics:** Macro-F1, balanced accuracy, per-class recall, confusion matrix, calibration error, Brier score, selective risk/coverage, performance by cultivar/lighting/distance.
- **Ablations:** Remove context, remove grounding, remove uncertainty, remove temporal cues, vary label granularity.
- **Next deliverable:** Label handbook and source/rights inventory for orchard imagery; start with DOA 2359/2361 as leads, not approved datasets.

### P02 — Multi-instance detection and 3D harvest targets
- **Question/hypothesis:** Test whether combining instance detection with depth/geometry and camera calibration yields more reliable fruit counts and reachable target positions under occlusion than detection-only counting.
- **Data needed:** Orchard RGB/RGB-D or stereo/LiDAR, per-fruit instance IDs, bunch membership, camera pose/calibration, range/height reference, occlusion and visibility labels, safe-reach envelope.
- **Method candidates:** Instance segmentation/detection followed by multi-view association and geometric localisation; uncertainty propagation from detection, depth and calibration.
- **Baselines:** Image-only detector count; detector plus depth centroid; geometric multi-view baseline; rights-cleared published baseline.
- **Metrics:** AP by size/occlusion, count MAE, identity switches, 3D position error, reachability precision/recall, uncertainty coverage.
- **Ablations:** Single vs multi-view, RGB vs RGB-D, with/without calibration, with/without bunch association.
- **Next deliverable:** Data schema and 3D ground-truth protocol; establish a non-hazardous mock target test before any robotic motion.

### P03 — Privacy-preserving indoor hazard perception
- **Question/hypothesis:** Test whether identity-free features can detect specified hazards while reducing retention/exposure of identity-bearing information without unacceptable loss of hazard recall.
- **Scope:** Condo common areas only; no face recognition, identity tracking, resident scoring, enforcement or remote camera activation.
- **Data needed:** Consented corridor/lobby/door scenes, hazard labels, privacy-sensitive region masks, sensor metadata, clear retention and access policy.
- **Method candidates:** On-device hazard representation with face/person appearance suppression or ephemeral features; evaluate raw-frame versus privacy-transformed pipelines.
- **Baselines:** Conventional hazard detector on raw frames; privacy-transformed detector; non-visual sensor baseline where appropriate.
- **Metrics:** Hazard macro-F1/recall, false alarms, privacy leakage audit, re-identification attack success where lawful and ethical, latency and retention footprint.
- **Ablations:** Masking/transformation variants, sensor modalities, resolution and temporal window.
- **Next deliverable:** Privacy impact assessment, hazard ontology and consented data protocol.

### P04 — Human-aware navigation and safe-hold
- **Question/hypothesis:** Test whether risk-conditioned navigation with calibrated human-motion uncertainty reduces near-miss proxies and unsafe actions compared with static obstacle avoidance.
- **Data needed:** Consent-based, staged indoor trajectories; anonymised human motion/occupancy; robot pose/velocity; obstacle maps; intervention and safe-stop labels.
- **Method candidates:** Separate human occupancy/motion estimation from planner; risk envelope and uncertainty threshold trigger safe-hold; human supervisor remains in control.
- **Baselines:** Static obstacle avoidance; deterministic social-navigation baseline; uncertainty-aware planner.
- **Metrics:** Collision/near-miss proxy, minimum separation, intervention rate, task completion, time-to-safe-stop, false safe-holds, calibration.
- **Ablations:** Remove uncertainty trigger, remove motion prediction, vary risk threshold and sensor modality.
- **Next deliverable:** Hazard analysis and simulation-only scenario suite before any human-robot field trial.

### P05 — Quadruped terrain and slip perception
- **Question/hypothesis:** Test whether fusion of exteroceptive terrain cues and proprioceptive signals predicts slip/traversability better than vision-only classification.
- **Data needed:** Rights-cleared quadruped sensor logs, RGB/depth/LiDAR, IMU/joint state, foot-contact/slip labels, terrain material/slope/moisture, robot configuration.
- **Method candidates:** Terrain segmentation plus temporal slip-risk estimator; uncertainty-aware traversability map; no direct learned policy-to-actuator control.
- **Baselines:** Vision-only terrain classifier; geometric slope/roughness heuristic; proprioception-only slip detector; strongest compatible baseline.
- **Metrics:** Terrain macro-F1, slip AUROC/AUPRC, warning lead time, false warning rate, traversability calibration and safe-route agreement.
- **Ablations:** Sensor modality, temporal window, terrain context, uncertainty module.
- **Next deliverable:** Sensor/label schema and rights audit; use offline logs/simulation first.

### P06 — Dynamic stability and recovery assessment
- **Question/hypothesis:** Test whether temporal dynamics and uncertainty estimates predict balance-loss events early enough to improve safe-stop/recovery assessment over threshold-only monitoring.
- **Data needed:** Synchronized IMU, joint state, foot contact, body pose, commanded motion and annotated perturbation/recovery episodes from a rights-cleared platform.
- **Method candidates:** Temporal state estimator, event prediction, calibrated time-to-instability and recovery-state classifier. Evaluate offline before controlled low-energy tests.
- **Baselines:** Fixed thresholds; classical state estimator; temporal classifier/regressor.
- **Metrics:** Event AUROC/AUPRC, lead time, false alarm rate, time-to-instability error, recovery-state F1, calibration.
- **Ablations:** Sensor subsets, temporal horizon, dynamics features, uncertainty calibration.
- **Next deliverable:** Safe event taxonomy and offline evaluation protocol; no deliberate destabilisation without an approved test safety case.

### P07 — Compact four-wheel free-space and traversability- **Question/hypothesis:** Test whether geometry plus platform-specific footprint/clearance modelling improves passability prediction for a compact four-wheel assistant across thresholds, ramps and clutter.
- **Data needed:** RGB-D/LiDAR, camera/robot pose, wheel odometry, measured footprint/clearance, floor/threshold/ramp geometry, pass/fail labels.
- **Method candidates:** Free-space segmentation, local elevation/geometry map and footprint-aware traversability score.
- **Baselines:** 2D occupancy grid; geometric slope/step heuristic; generic traversability classifier.
- **Metrics:** Free-space IoU, obstacle recall, passability precision/recall, clearance error, route success in simulation, calibration.
- **Ablations:** Footprint model, depth vs LiDAR, local map size, surface/context features.
- **Next deliverable:** NOMAD geometry/clearance specification and labelled simulation scenarios.

### P08 — Wheel–terrain interaction and mobility failure
- **Question/hypothesis:** Test whether action-conditioned prediction of wheel-ground interaction improves early detection of slip/immobilisation over reactive wheel-speed or current thresholds.
- **Data needed:** Wheel speed/torque/current, IMU, odometry, action commands, terrain class/moisture/slope, slip and stuck labels; safe low-speed logs.
- **Method candidates:** Hybrid model combining simplified wheel/vehicle dynamics with learned residual prediction; calibrated failure probability and safe-stop advisory.
- **Baselines:** Wheel-speed discrepancy threshold; classical traction/slip estimator; data-only temporal predictor.
- **Metrics:** Slip/stuck AUROC/AUPRC, prediction lead time, state prediction error, false alarm rate, calibration and recovery success in simulation.
- **Ablations:** Physics prior, action conditioning, terrain input, uncertainty head.
- **Next deliverable:** Recover exact original title from source correspondence, then freeze variables and protocol. Do not invent a title.

### P09 — Predictive road-hazard temporal world model
- **Question/hypothesis:** Test whether evidence-grounded temporal fusion predicts hazard state/evolution better and more reliably than frame-wise perception or ungrounded multimodal fusion.
- **Data needed:** Rights-cleared forward-facing road video and sensor streams with timestamps, weather/lighting, road geometry, hazard onset/evolution, location privacy controls and event labels.
- **Method candidates:** Temporal multimodal state model with evidence references, uncertainty decomposition and explicit unknown state.
- **Baselines:** Frame-wise detector; temporal video model; sensor-fusion model; strongest rights-cleared published baseline.
- **Metrics:** Hazard detection/forecast AP, time-to-event error, Brier score, calibration, selective risk/coverage, performance by weather/night/flood conditions.
- **Ablations:** Remove evidence grounding, temporal memory, modalities, uncertainty decomposition.
- **Next deliverable:** Road-hazard ontology and rights-cleared data-source shortlist; no public-road testing of control functions.

### P10 — ECHO-Safe evidence-conditioned self-challenging
- **Question/hypothesis:** Test whether structured counterexample/challenge generation detects unsupported hazard conclusions and improves evidence consistency compared with a fixed inference pipeline.
- **Data needed:** Curated rights-cleared hazard cases with evidence spans/regions, expert judgements, uncertainty and known counterexamples; avoid using synthetic challenge data as sole validation.
- **Method candidates:** Generate bounded challenges (missing evidence, conflicting sensor, occlusion, temporal inconsistency, distribution shift), require evidence-backed response or abstention, and score consistency.
- **Baselines:** Standard multimodal inference; confidence thresholding; test-time augmentation or conventional consistency checks.
- **Metrics:** Unsupported-claim rate, challenge detection recall, evidence attribution precision, selective accuracy, calibration, compute overhead and robustness.
- **Ablations:** Challenge types, evidence constraints, abstention, independent verifier.
- **Next deliverable:** Formal method definition, threat model and annotation rubric; prove novelty through literature review before claiming a new paradigm.

### P11 — Flood perception and water-depth estimation for scooters
- **Question/hypothesis:** Test whether multimodal visual/vehicle cues estimate conservative water-depth intervals and detect out-of-distribution flood scenes better than single-frame visual classification.
- **Data needed:** Rights-cleared motorcycle/road POV, water-depth ground truth from safe controlled sites, road geometry, rainfall/visibility, vehicle pose/speed and flood hazard labels.
- **Method candidates:** Waterline/scene geometry estimation plus temporal sensor fusion; prediction intervals and out-of-distribution detector; output advisory only.
- **Baselines:** Visual flood classifier; geometric waterline estimate; temporal multimodal estimator.
- **Metrics:** Depth MAE/RMSE, interval coverage/width, hazard recall, false-safe rate, OOD detection, calibration by lighting/rain.
- **Ablations:** Camera geometry, temporal cues, auxiliary sensors, uncertainty and OOD modules.
- **Next deliverable:** Safe water-depth ground-truth protocol and data-rights inventory. Do not conduct rider exposure tests in hazardous water.

### P12 — Action-conditioned hybrid two-wheeler world model
- **Question/hypothesis:** Test whether a hybrid physical/data-driven model conditioned on rider action and vehicle state predicts near-future dynamics and risk better than purely reactive or purely learned prediction.
- **Data needed:** Rights-cleared synchronized vehicle state, speed, acceleration, yaw, wheel speed, braking/drive state, road surface/weather and action inputs; no personally identifying rider data unless strictly necessary and lawfully consented.
- **Method candidates:** Physics-constrained state transition model plus learned residual; multi-horizon prediction, uncertainty and conservative advisory output. No autonomous steering/braking/throttle.
- **Baselines:** Kinematic bicycle/two-wheeler model where appropriate; autoregressive temporal model; reactive rule baseline.
- **Metrics:** Multi-horizon state RMSE/MAE, risk-event recall, calibration, prediction interval coverage, false warning rate and robustness across surfaces.
- **Ablations:** Physics prior, action conditioning, sensor fusion, horizon length and uncertainty head.
- **Next deliverable:** State/action schema and safe simulation benchmark; define applicability limits for scooter geometry and mild-hybrid configuration.

## Shared publication-quality checklist
1. State the gap only after a structured literature review; distinguish a true gap from an untested engineering combination.
2. Register primary and secondary hypotheses, target metrics, statistical tests and stopping criteria before final evaluation.
3. Use group/time/location-separated splits where relevant; prevent orchard, person, route, vehicle or scene leakage.
4. Include strong baselines, ablations, calibration, subgroup analysis, failure analysis and confidence intervals.
5. Record exact dataset/model/tool versions and licence evidence; keep raw data provenance and consent traceable.
6. Publish limitations, negative results and a reproducibility package where rights permit.
7. Never claim Q1 acceptance, product readiness or field validation from a research blueprint.

## Immediate parallel next actions
- P01/P02: source/rights inventory and coconut label/ground-truth protocol.
- P03/P04: privacy impact assessment and staged indoor scenario design.
- P05/P06: sensor schema, terrain/stability labels and offline-only evaluation plan.
- P07/P08: NOMAD footprint/clearance specification; recover P08 title from original correspondence.
- P09/P10: road-hazard ontology, temporal benchmark and ECHO-Safe formalisation.
- P11/P12: safe water-depth ground truth and two-wheeler state/action schema.