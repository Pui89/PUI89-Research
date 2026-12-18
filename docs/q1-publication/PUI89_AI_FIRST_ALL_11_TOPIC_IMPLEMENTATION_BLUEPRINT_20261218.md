# PUI89 — AI-First Implementation Blueprint for All 11 Active Research Topics

**Version:** 1.0 | **Date:** 18 December 2026  
**Status:** DOCUMENTED / PROPOSED. This is an implementation contract, not evidence of completed models, training, tests or validation.  
**Principle:** AI-FIRST, ENGINEERING-SECOND.

## 1. Governing principle

Start with the intelligence problem: input representation, learning objective, model architecture, output contract, uncertainty/abstention, baselines and evaluation. Build only the engineering, simulation and sensor infrastructure required to generate trustworthy evidence for that AI problem.

Do not build a large physics engine merely because it is technically impressive. Select the minimum adequate simulation fidelity for each experiment, then increase fidelity only when a measured error or research hypothesis requires it.

## 2. Common AI implementation sequence

1. Define the AI task contract: inputs, outputs, operating envelope, unsupported cases and falsifiable research question.
2. Define modalities, spatial/temporal representation, provenance and leakage-resistant splits.
3. Generate automatic ground truth from procedural geometry, simulator state, physics, independently defined sensor measurements or deterministic rules.
4. Implement deterministic and lightweight classical baselines.
5. Compare compact learned models appropriate to the task; select by evidence, not model size.
6. Add calibration, uncertainty, fault awareness and UNKNOWN/abstention.
7. Add only the required geometry, kinematics, dynamics, rendering, contact and sensor fidelity.
8. Evaluate on locked tests, condition-wise metrics, ablations, counterfactual/OOD and resource use.
9. Independently verify code, data rights, simulator assumptions and results.

No human annotation, manual label correction or pseudo-labels. AI predictions are never ground truth. Unknown or unobservable states remain UNKNOWN.

## 3. AI-first implementation contracts by topic

### C01 — Automatic Coconut Appearance-Group Classification under Visual Variations
- **AI task:** classify four operational groups of observable external appearance; not biological maturity or harvest readiness.
- **Inputs:** RGB crops, optional HSV/texture descriptors, view/sequence and imaging-condition metadata.
- **Model ladder:** deterministic appearance rules → SVM/Random Forest → compact CNN → frozen visual encoder/linear probe → temporal model only if sequence evidence helps.
- **Outputs:** class probabilities, calibrated confidence and UNKNOWN.
- **Engineering support:** procedural appearance/material renderer, camera/light variation, occlusion and deterministic appearance parameters; no robot dynamics required.
- **Automatic GT:** generator material/appearance parameters and versioned deterministic group mapping.
- **Metrics:** macro-F1, per-class recall, cross-view consistency, temporal class-flip rate, calibration, selective risk and condition-wise robustness.
- **Falsification:** if groups cannot be operationally defined without subjective judgement, retain UNKNOWN boundary cases and revise the task.

### C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction
- **AI task:** localize visible targets in 3D and estimate uncertainty under occlusion and multi-view changes.
- **Inputs:** RGB, synthetic depth, camera calibration and optional multi-view frames.
- **Model ladder:** projection/triangulation baseline → classical detector → compact detector → learned visual representation; compare RGB-only depth estimates with geometry-derived depth.
- **Outputs:** 2D detection, 3D centre/range, visibility state, uncertainty and UNKNOWN.
- **Engineering support:** calibrated cameras, procedural orchard geometry, depth buffers and multi-view transforms.
- **Automatic GT:** object meshes/transforms, camera intrinsics/extrinsics, z-buffer and projected geometry.
- **Metrics:** AP by range/occlusion, 3D localization error, range MAE/RMSE, uncertainty coverage, calibration and runtime.
- **Boundary:** localization does not establish reachability, collision-free manipulation or safe harvesting.

### S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation
- **AI task:** infer terrain properties and traversability conditional on a declared quadruped, gait and operating envelope.
- **Inputs:** RGB, depth, LiDAR/point cloud, IMU, terrain geometry and robot configuration.
- **Model ladder:** geometry/physics baseline → classical classifier → modality-specific encoders → multimodal fusion → temporal model if justified.
- **Outputs:** terrain attributes, robot-conditioned traversability, uncertainty and UNKNOWN.
- **Engineering support:** terrain mesh/height map, robot footprint and declared gait; contact simulation only as required.
- **Automatic GT:** mesh geometry, slope, roughness, obstacle clearance, support/contact state and robot configuration.
- **Metrics:** terrain macro-F1, traversability AUROC/AUPRC, false-safe rate, calibration, coverage, OOD robustness and edge cost.
- **Boundary:** no universal safe-terrain label; synthetic traversability is not physical validation.

### S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies
- **AI task:** separate external terrain excitation from robot/system anomalies using synchronized temporal telemetry.
- **Inputs:** tri-axial IMU, joint/actuator telemetry, foot contact, terrain context and sensor-health metadata.
- **Model ladder:** physics/statistical residual baseline → tree/SVM → temporal CNN/TCN → GRU/LSTM comparator → multimodal temporal fusion.
- **Outputs:** event class/boundaries, source-attribution confidence, sensor-fault state and UNKNOWN.
- **Engineering support:** robot/terrain excitation model, contact dynamics, synchronized sensor simulation and controlled fault injection.
- **Automatic GT:** simulator excitation, contact forces, injected internal faults and deterministic event rules.
- **Metrics:** macro-F1, onset error, false alarms per simulated hour, attribution accuracy, fault robustness and latency.
- **Boundary:** detection is not certified diagnosis or autonomous recovery authority.

### H01 — Privacy-Preserving Identity-Free Occupancy Estimation
- **AI task:** estimate occupancy/environmental state without identifying people or maintaining persistent identity.
- **Inputs:** privacy-filtered visual features and/or non-identifying proximity, motion, thermal or environmental signals where lawful and available.
- **Model ladder:** deterministic sensor rules → classical temporal classifier → compact CNN/temporal model → multimodal fusion.
- **Outputs:** occupancy state/count band only where observable, context, uncertainty and UNKNOWN.
- **Engineering support:** room geometry, anonymous agent trajectories, occlusion and sensor-response simulation; no face/identity pipeline.
- **Automatic GT:** simulator occupancy geometry, agent positions, obstacles and sensor state.
- **Metrics:** occupancy precision/recall, count error where defined, transition delay, false occupancy, privacy leakage audit, calibration and fault robustness.
- **Boundary:** no face, identity or demographic inference and no legal-compliance claim.

### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment
- **AI task:** distinguish supported hazard, supported no-hazard and insufficient evidence under sensor faults and modality conflicts.
- **Inputs:** time-aligned water/leak, smoke/heat, vibration, electrical/environmental and proximity signals, subject to approved sensor availability.
- **Model ladder:** deterministic hazard rules → classical anomaly classifier → modality-specific temporal models → fault-aware multimodal fusion.
- **Outputs:** hazard category, evidence trace, sensor-health state, confidence and UNKNOWN; missing data never silently means safe.
- **Engineering support:** room/hazard event simulation, sensor response, timestamps, calibration and fault injection.
- **Automatic GT:** simulator hazard/event state, source parameters, sensor response and injected faults.
- **Metrics:** hazard recall, false alarms, detection delay, false-safe rate, evidence completeness, calibration, abstention and fault robustness.
- **Boundary:** not a certified detector or emergency-response replacement.

### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data
- **AI task:** reconstruct event classes/boundaries and estimate impact exposure across payload/orientation changes.
- **Inputs:** synchronized accelerometer, gyroscope, contact/impact channels, timestamps, calibration and sensor-health metadata.
- **Model ladder:** deterministic physics/rule baseline → Random Forest/SVM → compact 1D CNN → TCN primary candidate → GRU comparator.
- **Outputs:** event class/boundaries, impulse-exposure estimate, confidence, fault state and UNKNOWN.
- **Engineering support:** retain current 2D analytic prototype as baseline; advance to 3D/6-DoF rigid-body dynamics and contact mechanics only where required for orientation, impacts and payload effects. Compare established simulators before writing a full engine.
- **Automatic GT:** rigid-body state, contact events/impulses, sensor transforms and deterministic event rules.
- **Metrics:** event macro-F1, onset/offset error, event IoU, impulse MAE/RMSE, unseen-payload/orientation generalization, calibration, abstention and drift/dropout robustness.
- **Boundary:** impact exposure is not proof of physical damage; synthetic GT is not physical validation.

### V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions
- **AI task:** perceive road geometry, water-surface geometry and road hazards under adverse weather/visibility.
- **Inputs:** RGB/video, optional depth/range modalities, camera calibration, vehicle pose and environmental context.
- **Model ladder:** geometric vision baseline → compact detector/segmenter → depth/geometry model → temporal scene model and multimodal fusion.
- **Outputs:** road/water geometry, hazard regions, range/depth uncertainty and UNKNOWN.
- **Engineering support:** road elevation, water-surface geometry, camera/vehicle transforms, weather rendering and sensor degradation.
- **Automatic GT:** scene geometry, water surface, camera calibration and simulator hazard state.
- **Metrics:** detection/segmentation, depth/range error, hazard recall, calibration, adverse-condition robustness and runtime.
- **Boundary:** no wading capability, roadworthiness or safe-crossing-depth claim.

### V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention
- **AI task:** estimate vehicle risk despite asynchronous timestamps, sensor conflicts, faults and incomplete evidence.
- **Inputs:** timestamped camera/range/vehicle telemetry and modality-health metadata; preserve native clocks and timing uncertainty.
- **Model ladder:** time-alignment/risk rules → modality-specific models → late-fusion baseline → asynchronous temporal fusion → fault-aware calibrated estimator.
- **Outputs:** risk state/score, evidence provenance, timing uncertainty, modality conflict, fault state and UNKNOWN.
- **Engineering support:** multi-clock simulation, calibration transforms, vehicle/world state and controlled delay/dropout/bias injection.
- **Automatic GT:** simulator world/vehicle state, event timestamps, calibration state and injected faults.
- **Metrics:** risk discrimination, false-safe rate, calibration, event lead time, time-skew/dropout robustness and abstention coverage.
- **Boundary:** no autonomous steering/braking authority or vehicle safety certification.

### M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment
- **AI task:** estimate water depth relative to rider-view road geometry and assess a declared two-wheel mobility hazard envelope.
- **Inputs:** rider-view RGB/video, camera pose/calibration, road geometry and optional range/depth signals.
- **Model ladder:** geometric waterline/road-plane baseline → segmentation/depth model → temporal estimation → hazard-envelope classifier.
- **Outputs:** water depth, uncertainty, road reference geometry, hazard state and UNKNOWN.
- **Engineering support:** road profile/elevation, water-surface geometry, rider-view camera pose and controlled visibility/weather variation.
- **Automatic GT:** road/water geometry and calibrated camera transforms.
- **Metrics:** depth MAE/RMSE, waterline error, hazard recall, false-safe rate, calibration and condition-wise robustness.
- **Boundary:** no dangerous floodwater riding tests or safe-riding guarantee.

### M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults
- **AI task:** detect incipient instability and distinguish road disturbances from sensor faults within a declared two-wheel dynamics envelope.
- **Inputs:** IMU, wheel speed, steering/rider input where available, vehicle state and sensor-health metadata.
- **Model ladder:** dynamics/residual baseline → classical classifier → temporal CNN/TCN → GRU comparator → fault-aware multimodal model.
- **Outputs:** stability anomaly, onset/horizon, disturbance/fault evidence, uncertainty and UNKNOWN.
- **Engineering support:** two-wheel dynamics model, tire/road contact assumptions, rider/vehicle state and controlled sensor fault injection.
- **Automatic GT:** simulator vehicle/rider state, contact state, inputs, parameters and deterministic instability rules.
- **Metrics:** event recall, warning lead time, false alarms, disturbance-vs-fault discrimination, calibration, abstention and robustness.
- **Boundary:** no actuator control, riding safety certification or claims beyond the declared simulation envelope.

## 4. Engineering fidelity is selected by the AI question

- **E0 — Analytic/procedural:** deterministic geometry, simple kinematics, rules and sensor generation.
- **E1 — Calibrated perception simulation:** camera/range rendering, coordinate transforms, visibility and measurement noise.
- **E2 — Rigid-body/contact dynamics:** mass/inertia, 6-DoF state, contact, friction and impact where physical interaction matters.
- **E3 — Multibody/robot/vehicle dynamics:** articulated joints, gait/actuation, tire/road or rider/vehicle dynamics where required.
- **E4 — Physical correlation:** independent reference cases and controlled measurements. Simulation alone cannot claim E4.

Do not default every topic to 6-DoF. C01 and H01 may need no rigid-body dynamics. C02 primarily needs geometry and calibrated perception. S01/S02, N01, V02 and M02 may need different dynamics fidelity. Choose by a documented error budget and ablation.

## 5. Shared AI Core contracts

Each topic adapter should reuse existing repository schemas and expose:
- Task contract: topic ID, scope, inputs, outputs, unsupported cases and operating envelope.
- Dataset manifest: provenance, rights, hashes, split identity, generator/version and seed.
- Ground-truth record: value/label, source type, rule/formula version, frame, units and UNKNOWN reason.
- Model card: architecture, weights/source, license, origin/control review, intended use and limitations.
- Experiment record: code/model/data hashes, command, environment, split, hardware, metrics, failures and logs.
- Prediction record: output, calibrated confidence, uncertainty, evidence references, sensor-health state and abstention reason.

These are interface requirements, not authorization to create duplicate schemas. Reuse and extend existing contracts after repository audit.

## 6. Implementation waves and acceptance

**Wave A — Contract reconciliation:** align all 11 topics with the canonical registry, protocols, schemas and shared runtime. No topic title/scope drift.

**Wave B — AI baselines:** implement deterministic and lightweight classical baselines per topic where feasible; add synthetic fixtures and reproducible manifests. Unit tests must be authored and actually executed.

**Wave C — Learned models:** add compact model candidates only after data/GT integrity and license checks. Training is a separate evidence state.

**Wave D — Engineering fidelity:** upgrade geometry/simulator/sensor layers only where measured failure analysis requires it.

**Wave E — Evaluation:** run leakage audits, locked splits, ablations, OOD/fault tests, resource measurements and independent verification.

Per-topic acceptance: canonical scope preserved; deterministic GT provenance; no prohibited annotation/pseudo-labeling; meaningful baseline comparison; measured UNKNOWN/abstention and fault handling where relevant; executed tests and retained logs. No novelty/Q1/physical-validation/safety claim without independent evidence.

## 7. Resource, rights and safety controls

- Zero-cost/local-first: no paid APIs, paid cloud/GPU, paid services, purchases or Kaggle.
- No GitHub Actions without explicit approval. No merge, deployment, release or changes to main without Founder approval.
- Data/model/code candidates remain PROPOSED until commercial-use and AI-training/adaptation rights, provenance, privacy, SHA-256, origin/control and dependency checks pass.
- Worldwide images/videos/raw datasets may be discovered and considered only after file-level rights/privacy review. Origin/control exclusions for hardware, models, compute, infrastructure and platform dependencies remain in force.
- Synthetic GT and physical measured GT must remain separately typed.
- Never claim tests, training, validation or novelty clearance without evidence artifacts.

## 8. Evidence status

This document is a portfolio-level implementation specification only. It does not assert that the 11 topic-specific learned models, generators, training runs, tests or validations are complete. Existing implementations and the separate N01 prototype retain their own evidence status and must be individually inspected and tested.

**Next execution step:** audit the repository against these contracts, reuse existing shared-runtime components, then create small topic-specific implementation PRs. Do not mass-generate duplicate code or count this blueprint alone as implementation completion.
