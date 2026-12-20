# PUI89 Synthetic-Only Research Methodology — 12 Topics × 6 Products

Version 1.0 | 2026-12-14  
Status: Protocol implemented; generators, experiments, training and validation are NOT YET VERIFIED.

## 1. Purpose and claim boundary

This protocol governs synthetic-only research across P01–P12 and six products without human annotation and without treating AI predictions as ground truth.

Synthetic-only studies can establish algorithmic behavior under declared simulator assumptions, controlled parameter ranges, reproducible scenario outcomes, sensitivity, ablations and failure modes within the simulated domain. They cannot alone establish real-world accuracy, biological truth, safety, hardware reliability, field generalization, certification or deployment readiness. Every paper must state simulator assumptions and domain limits.

## 2. Mandatory evidence rules

1. No human annotation: no manual boxes, masks, classes, event labels, corrections or expert-labelled synthetic samples.
2. No prediction-derived ground truth: model/VLM outputs, clustering, self-training and pseudo-labels are never references.
3. Permitted references: deterministic simulator state; analytic geometry; known CAD/object poses; ray-cast depth; sensor measurements generated from declared noise models; kinematic/dynamic equations; deterministic event rules; seeded scenario metadata.
4. Use a separate analytic/reference-export path from the model input/render path where feasible. Document shared code and never claim independence where it does not exist.
5. If a target cannot be derived independently and deterministically, store UNKNOWN with a reason and exclude it from metrics requiring a known target.
6. Keep SYNTHETIC, SIMULATED_SENSOR, THIRD_PARTY_REAL and PUI89_HARDWARE evidence strata separate.
7. Exact commercial-use rights and non-China origin/publisher/control screening apply to simulator assets, textures, CAD, models, weights, code and dependencies.
8. Planned experiments and smoke fixtures are not results. Report only executed commands, actual outputs, hashes and logs.

## 3. Common experiment protocol

### Scenario generation
- Define versioned parameter spaces, physical units, valid ranges, boundary cases and excluded regimes.
- Record simulator/version, asset hashes, parameter vectors, random seeds, renderer settings and sensor models.
- Cover nominal, boundary, rare-event, compound-fault, missing-modality and OOD regimes.
- Hold out complete scene families, object configurations, parameter intervals, routes, environments and seeds. Do not randomly split adjacent video frames.
- Domain randomization must remain within documented physical bounds and is not a substitute for real-world validation.

### Sample and reference record
Each sample records sample_id, topic_id, product_id, scenario_id, split, seed, simulator and asset versions/hashes, parameters/units, input modalities, sensor/render configuration, target value, target derivation method (ANALYTIC, GEOMETRIC, PHYSICS, DETERMINISTIC_RULE or SIMULATOR_STATE), noise/calibration assumptions, evidence stratum, rights status, timestamp, software version and UNKNOWN reason where applicable.

Keep rendered/model inputs separate from authoritative simulator-state/reference exports. Store predictions separately; prediction fields must never overwrite reference fields.

### Leakage, baselines and evaluation
- Split by scenario lineage; hold out layouts, instances, parameter bands and seeds.
- Fit preprocessing, normalization, calibration and thresholds on train/validation only; freeze test manifests before model selection.
- Hash samples/manifests and audit duplicates, temporal overlap, scene leakage and target leakage.
- Compare analytic/deterministic baselines, conventional learned baselines where permitted, and the proposed method.
- Include modality ablations, sensor-noise/dropout tests, parameter shifts, OOD/abstention tests and failure analysis.
- Report repeated-seed variation, confidence intervals, calibration, coverage/abstention, runtime and compute. Use task metrics only where independent targets are well-defined.
- Archive exact commands, environment, seeds, manifests, split definitions, model/checkpoint hashes, logs, metrics and statistical scripts.

## 4. Topic-specific synthetic design

| Topic | Primary product | Synthetic input and independently derived reference | Stress tests and claim boundary |
|---|---|---|---|
| P01 Grounded, uncertainty-aware four-stage coconut maturity assessment | Coconut Harvest AI | Procedural fruit appearance, controlled light/occlusion/viewpoint; reference only to rendered appearance parameters and deterministic calibrated colour-chart bin. Biological maturity is UNKNOWN unless separately measured. | Lighting, appearance shifts, occlusion, mixed-stage bunches. No agronomic maturity/harvest-readiness claim from synthetic colour alone. |
| P02 Multi-instance coconut detection/counting and 3D harvest-target localisation | Coconut Harvest AI | Procedural tree/bunch geometry and camera trajectories; exact instance IDs, CAD poses, 3D coordinates, visibility, ray-cast depth and reach-envelope geometry. | Dense overlap, partial visibility, range/pose noise, calibration drift. Simulated reachability is not safe physical cutting. |
| P03 Privacy-preserving, identity-free indoor hazard perception | AI HOME | Procedural common-area rooms, non-identifiable occupancy proxies and hazards; scene-state occupancy/object geometry, visibility and privacy-mask coverage. | Occlusion, lighting, RGB/thermal mismatch and identity-leakage probes. No real-home privacy claim without separate tests. |
| P04 Human-aware navigation and uncertainty-triggered safe-hold | AI HOME | Indoor maps, robot paths, moving occupancy proxies and uncertain sensors; simulator trajectories, separation, time-to-collision, clearance and deterministic safe-hold outcomes. | Sudden motion, blocked exits, sensor dropout and uncertain intent. No real human-robot safety claim. |
| P05 Terrain/obstacle/slip-aware perception for quadruped locomotion | PUI89 Sentinel | Parametric terrain meshes, slopes, steps, loose surfaces, obstacles and simulated depth/IMU; surface geometry, friction parameter, contact and physics-simulator outcomes. | Terrain shift, noise, occlusion and payload changes. Simulation is not physical quadruped capability. |
| P06 (legacy mapping; superseded by S02 canonical scope) | PUI89 Sentinel | Rigid-body quadruped model, mass/CG variation, disturbances and simulated IMU/joint/contact; analytic pose/velocity, support polygon, contact, stability margin and deterministic recovery transitions. | Payload/CG shift, sensor delay, actuator limits and disturbance magnitude. No hardware recovery/safety claim. |
| P07 Free-space geometry and traversability for compact four-wheel mobility | AI NOMAD | Suitcase-scale four-wheel robot, procedural maps, ramps, curbs, thresholds and clutter; occupancy/free-space, footprint clearance, slope, step dimensions and collision state. | Narrow passages, footprint changes, depth holes and map shift. Simulation does not establish real NOMAD mobility. |
| P08 (deprecated AI NOMAD legacy scope; not a current canonical topic) | AI NOMAD | Wheel/ground contact simulation with mass, wheel radius, friction, compliance, slope and motor limits; slip ratio, wheel/ground speed, contact force, stall and immobilisation. | Friction/compliance shift, loading, sensor bias and motor limits. Keep distinct from quadruped foot-ground dynamics. |
| P09 Evidence-grounded uncertainty-aware multimodal temporal world model for road hazards | PUI89 AI Global SUV | Procedural road/weather/hazard sequences with synthetic camera/range/vehicle-state inputs; simulator event timeline, actor/obstacle state, road geometry, relative motion and deterministic hazard transitions. | Weather shift, sensor disagreement, compound hazards and missing modalities. No real-road safety claim. |
| P10 (legacy label retired; superseded by V02 canonical scope) | PUI89 AI Global SUV | Evidence bundles with generated supporting, contradicting, stale, missing and corrupted measurements; provenance, injected conflict flags and deterministic rule-based support/abstain outcomes. | Adversarial conflicts, temporal mismatch, source corruption and unsupported claims. Generator must not use the model under test to create references. |
| P11 Uncertainty-aware flood-hazard perception and water-depth estimation for rider risk/advisory | PUI89 AI Step-Through Scooter | Procedural road profiles/water surfaces, camera pose, turbidity, light and virtual gauges; water-surface/road-bed geometry, gauge depth and analytic depth interval. | Refraction, visibility, calibration, road-bed uncertainty and sensor dropout. Image appearance alone is not water depth. |
| P12 Action-conditioned hybrid world models for predictive two-wheeler mobility | PUI89 AI Step-Through Scooter | Two-wheeler dynamics simulation with actions, road friction/profile, speed, lean, braking and powertrain; state transitions, analytic kinematics, yaw/roll/acceleration and deterministic mobility/stability events. | Parameter uncertainty, tyre-friction shift, sensor delay, action extremes and model mismatch. No real-vehicle safety claim. |

## 5. Six-product mapping

Primary mapping: P01–P02 Coconut Harvest AI; P03–P04 AI HOME; P05–P06 PUI89 Sentinel; P07–P08 AI NOMAD; P09–P10 PUI89 AI Global SUV; P11–P12 PUI89 AI Step-Through Scooter.

Cross-product reuse applies only to methods/software/generic representations after compatibility review. It does not transfer task labels, physical validity or validation status. The canonical 72-row applicability matrix remains authoritative for supporting, transfer and not-core relationships.

## 6. Acceptance gates

| Gate | Evidence required | Initial status |
|---|---|---|
| S0 Protocol | Hypothesis, variables, units, simulator assumptions and claim boundary frozen | SPECIFIED |
| S1 Generator | Deterministic generator, versioned configs, seeds and output manifest | NOT YET VERIFIED |
| S2 Reference | Independent reference derivation, formula/unit tests and UNKNOWN handling | NOT YET VERIFIED |
| S3 Dataset | Leakage audit, grouped splits, hashes, scenario coverage and rights audit | NOT YET VERIFIED |
| S4 Baselines | Baselines and frozen evaluation scripts | NOT YET VERIFIED |
| S5 Experiments | Repeated runs, ablations, calibration, statistics and failure cases | NOT YET VERIFIED |
| S6 Reproduction | Clean rerun from documented commands and archived artifacts | NOT YET VERIFIED |
| S7 External validity | Independent real-data/hardware evaluation matched to the intended claim | NOT YET VERIFIED |

This protocol alone marks no topic TRAINED or VALIDATED.

## 7. Journal metric register

For each target journal, record source and year separately:
- SJR numerical indicator, year and subject category.
- Scimago quartile and JCR quartile as separate fields; they are not interchangeable.
- H-index source and retrieval date; contextual journal-level information, not article quality.
- APC amount, currency, taxes/waivers and subscription/hybrid/full-OA model. APC+1 must be resolved to the exact fee item and source; do not guess its meaning.
- Scopus and Web of Science/JCR indexing, category and year checked independently.

Quartile is a journal/category/year classification, not a guarantee that an individual article meets every institution's assessment rules. Journal metrics do not replace methodological quality or peer review.

## 8. Implementation status and next increment

- Protocol and topic-specific design: IMPLEMENTED in this document.
- Canonical P01–P12 titles and primary product mapping: carried forward from the existing research register and applicability matrix.
- Synthetic generators, independent reference exporters, unit tests, full experiments, training, checkpoints and metrics: NOT YET VERIFIED.
- Real-world validation and deployment readiness: NOT ESTABLISHED.

Next engineering increment: add a common scenario manifest and per-topic deterministic generator adapters, starting with analytic geometry and sensor-state tasks. Tests must prove seed determinism, reference independence, units, boundary behavior, UNKNOWN propagation, split isolation and absence of a prediction-to-reference data path. Use approved local/CPU execution only; no paid compute, unapproved Actions or real-data intake in this synthetic-only increment.


## 9. Canonical 12-topic mapping correction — 2026-12-20

The P01–P12 taxonomy in the original design table is a legacy synthetic-workstream taxonomy, not the current canonical topic-ID registry. Use the following exact mapping for active research design and reporting:

| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | AI NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | AI NOMAD | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

### Required synthetic design for AI NOMAD
- **N01 luggage handling events:** simulate luggage rigid-body motion, payload, orientation, contact surfaces and lift/tilt/pull-roll/set-down/impact sequences. Export event labels, event boundaries, pose/velocity and contact impulses from simulator state and deterministic rules. Impact exposure is not damage confirmation.
- **N02 thermal cooling degradation:** simulate thermal networks with known heat inputs, ambient boundary conditions, workload/power profiles, fan/airflow states and injected cooling faults. Export temperature trajectories, thermal residuals, fault state and energy/control state from simulator state and deterministic equations. Test fan degradation/stall, blocked airflow, ambient/workload shifts and sensor faults.

### Retired scope assignments
The prior AI NOMAD P07/P08 wheel-terrain and mobility-failure concepts are not current N01 or N02. Prior SUV “ECHO-Safe” wording is not current V02. Prior Sentinel balance-loss and AI HOME navigation scopes are not current S02/H02. Retain these entries only as legacy provenance; do not train, evaluate or publish them as current canonical topics without a separately approved registry change.
