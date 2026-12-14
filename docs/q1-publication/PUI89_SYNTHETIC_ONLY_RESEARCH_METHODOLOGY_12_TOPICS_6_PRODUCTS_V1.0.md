# PUI89 Synthetic-Only Research Methodology — 12 Topics × 6 Products

Version 1.0 | 2026-12-14
Status: IMPLEMENTED AS RESEARCH PROTOCOL; synthetic generation, experiments, model training and validation are NOT YET VERIFIED.

## 1. Purpose and claim boundary

This protocol defines how PUI89 may conduct rigorous synthetic-only research across P01–P12 and six products without human annotation and without turning AI predictions into ground truth.

Synthetic-only experiments can support claims about correctness under explicitly defined simulator assumptions; algorithmic behavior on controlled parameter ranges; sensitivity, ablation, robustness and failure discovery inside the simulated domain; and reproducibility of the simulation and evaluation pipeline.

Synthetic-only experiments cannot, by themselves, establish real-world accuracy, safety, biological truth, hardware reliability, field generalization, certification readiness or deployment readiness. Every paper must state the simulator's assumptions and domain limits.

## 2. Non-negotiable evidence rules

1. No human annotation: no manual image/video boxes, masks, classes, event labels, corrections or expert-labelled synthetic samples.
2. No prediction-derived ground truth: model outputs, VLM answers, clustering, self-training and pseudo-labels are never ground truth or evaluation references.
3. Permitted synthetic references: deterministic simulator state; analytic geometry; known object poses; ray-cast depth; generated sensor measurements with known noise parameters; rigid-body/kinematic/dynamic equations; deterministic event rules; seeded scenario metadata.
4. Independent implementation: where feasible, generate evaluation references through a separate analytic or simulator path from the model input/rendering path. Record shared dependencies and avoid claiming independence when the same code computes both.
5. Unknown is valid: if a target cannot be derived independently and deterministically, store UNKNOWN with a reason and exclude it from metrics requiring a known reference.
6. Evidence strata stay separate: SYNTHETIC, SIMULATED_SENSOR, THIRD_PARTY_REAL, and PUI89_HARDWARE are separate strata. Never pool them without reporting each stratum.
7. No rights shortcut: simulator assets, textures, CAD, pretrained weights, code and dependencies require exact commercial-use rights and non-China origin/publisher/control screening under PUI89 policy.
8. No fabricated results: planned experiments and generated fixtures are not results. Report only executed commands, actual outputs, hashes and test logs.

## 3. Common experimental design

### 3.1 Scenario generation
- Define a versioned parameter space, physical units, valid ranges, boundary cases and excluded regimes for every topic.
- Use deterministic seeds and record simulator/version, scene/CAD asset hashes, parameter vector, random seed, renderer settings and sensor model.
- Sample nominal, boundary, rare-event, compound-fault, missing-modality and out-of-distribution regimes.
- Reserve entire scene families, parameter bands, object instances, routes, environments and seeds for held-out testing. Prevent near-duplicate frames and shared scenario ancestry across splits.
- Use domain randomization only within documented physical bounds; do not use randomization as a substitute for real-world validation.

### 3.2 Data and labels
Each sample must contain sample_id, topic_id, product_id, scenario_id, split, seed; simulator and asset versions/hashes; parameter values and units; input modality and sensor/render configuration; target value and target derivation method (ANALYTIC, GEOMETRIC, PHYSICS, DETERMINISTIC_RULE, SIMULATOR_STATE); uncertainty/noise model and calibration assumptions; evidence stratum, rights status, generation timestamp and software version; and UNKNOWN reason where a target is not independently derivable.

Keep input render products separate from the authoritative simulator-state/reference export. Model predictions are stored in a separate prediction table and must never overwrite reference fields.

### 3.3 Splits and leakage controls
- Split by scenario lineage, not random adjacent frames.
- Hold out complete scene layouts, object configurations, parameter intervals and random seeds.
- Fit preprocessing, normalization, calibration and thresholds on training/validation only.
- Freeze the test manifest before model selection.
- Hash all samples and manifests; audit duplicates, temporal overlap, scene leakage and target leakage.

### 3.4 Baselines, ablations and metrics
For each topic, compare a simple deterministic/analytic baseline, a conventional learned baseline where permitted, and the proposed method. Include modality ablations, noise/missing-sensor ablations, parameter-shift tests, OOD/abstention tests and failure analysis. Report confidence intervals, repeated-seed variation, calibration, coverage/abstention and compute/runtime. Use task-specific metrics only when the independent target is well-defined.

### 3.5 Reproducibility and paper evidence
Archive source/configuration hashes, seeds, exact commands, environment, data manifest, train/validation/test definitions, model/checkpoint hashes, logs, metrics, statistical scripts and limitations. A synthetic smoke test is not a full experiment; a successful training run is not validation.

## 4. Topic-specific synthetic design

| Topic | Primary product | Synthetic scene / input | Independent reference targets | Required stress tests and claim limit |
|---|---|---|---|---|
| P01 Grounded, uncertainty-aware four-stage coconut maturity assessment | Coconut Harvest AI | Procedurally generated coconut/fruit appearances with controlled illumination, occlusion, viewpoint and calibrated colour-chart rendering | Known rendered appearance parameters and deterministic colour-chart bin only; biological maturity is UNKNOWN unless independently established by a validated biological model/measurement | Lighting, cultivar-like appearance shifts, occlusion, mixed-stage bunches. Do not claim agronomic maturity or harvest readiness from synthetic colour alone. |
| P02 Multi-instance coconut detection/counting and 3D harvest-target localisation | Coconut Harvest AI | Procedural tree/crown/bunch geometry, camera trajectories, occlusion and calibrated RGB-D/ray casting | Exact instance IDs, CAD poses, 3D coordinates, visibility, ray-cast depth and reach-envelope geometry | Dense overlap, partial visibility, range/pose noise, calibration drift. Simulated reachability is not physical safe cutting. |
| P03 Privacy-preserving, identity-free indoor hazard perception | AI HOME | Synthetic common-area rooms, generic non-identifiable human-shaped occupancy proxies, household objects and hazard states | Object/occupancy geometry, hazard placement, visibility and privacy-mask coverage from scene state | Occlusion, lighting, thermal/RGB mismatch, identity leakage probes. No identity recognition or claims about real household privacy without separate tests. |
| P04 Human-aware navigation and uncertainty-triggered safe-hold | AI HOME | Indoor maps, robot paths, moving occupancy proxies, obstacle and sensor uncertainty scenarios | Exact trajectories, separation distances, time-to-collision from simulator state, collision/clearance and deterministic safe-hold rule outcomes | Sudden motion, blocked exits, sensor dropout, uncertain intent. Simulation does not prove safe human-robot interaction. |
| P05 Terrain/obstacle/slip-aware perception for quadruped locomotion | PUI89 Sentinel | Parametric terrain meshes, slopes, steps, loose/low-friction surfaces, obstacles and simulated depth/IMU streams | Surface geometry, slope, step height, friction parameter, contact state and physics-simulator slip/traversability outcomes | Terrain composition shift, sensor noise, foothold occlusion, payload changes. Simulator traversability is not physical quadruped capability. |
| P06 Dynamic stability, balance-loss prediction and safe-recovery assessment | PUI89 Sentinel | Rigid-body quadruped model, mass/centre-of-gravity variation, controlled disturbances and simulated IMU/joint/contact streams | Analytic body pose/velocity, support polygon, contact state, stability margin and deterministic recovery-state transitions | Payload/CG shift, delayed sensors, actuator limits, disturbance magnitude. No hardware recovery or safety claim from simulation alone. |
| P07 Free-space geometry and traversability for compact four-wheel mobility | AI NOMAD | Suitcase-scale four-wheel robot in procedural indoor/outdoor maps with ramps, curbs, thresholds and clutter | Occupancy/free-space geometry, footprint clearance, slope, step/threshold dimensions and path collision state | Narrow passages, wheelbase/footprint changes, depth holes, map shift. Simulated passage does not establish real NOMAD mobility. |
| P08 Wheel–terrain interaction and mobility-failure prediction | AI NOMAD | Wheel/ground contact simulation with mass, wheel radius, friction, terrain compliance, slope and motor limits | Simulated wheel slip ratio, wheel speed/ground speed, contact forces, stall and immobilisation state | Friction and compliance shift, wheel loading, sensor bias, motor limits. Keep this topic distinct from quadruped foot-ground dynamics. |
| P09 Evidence-grounded uncertainty-aware multimodal temporal world model for road hazards | PUI89 AI Global SUV | Procedural road scenes and temporal weather/visibility/hazard sequences with synthetic camera/range/vehicle-state inputs | Simulator event timeline, actor/obstacle state, road geometry, relative motion and deterministic hazard-state transitions | Weather shift, sensor disagreement, rare compound hazards, missing modalities. Synthetic prediction quality is not real-road safety evidence. |
| P10 ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence | PUI89 AI Global SUV | Controlled evidence bundles with generated supporting, contradicting, stale, missing and corrupted measurements | Grounded evidence provenance, injected contradiction/missingness flags and deterministic rule-based support/abstain outcomes | Adversarial evidence conflicts, temporal mismatch, source corruption and unsupported claims. The challenge generator must not use the model under test to create reference labels. |
| P11 Uncertainty-aware flood-hazard perception and water-depth estimation for rider risk/advisory | PUI89 AI Step-Through Scooter | Procedural road profiles, water surfaces, camera pose, turbidity/lighting and virtual gauge/range sensors | Water-surface geometry, road-bed geometry, gauge depth and analytically derived water-depth interval | Refraction/visibility limits, camera calibration, road-bed uncertainty and sensor dropout. Image appearance alone is not true water depth; no real flood safety claim. |
| P12 Action-conditioned hybrid world models for predictive two-wheeler mobility | PUI89 AI Step-Through Scooter | Two-wheeler dynamics simulation with action inputs, road friction/profile, speed, lean, braking and powertrain state | Simulator state transitions, analytic kinematics, yaw/roll/acceleration and deterministic mobility/stability events | Parameter uncertainty, tyre friction shift, sensor delay, action extremes and model mismatch. No real-vehicle handling or safety claim without independent vehicle tests. |

## 5. Six-product applicability

The primary mapping is P01–P02 Coconut; P03–P04 AI HOME; P05–P06 Sentinel; P07–P08 AI NOMAD; P09–P10 Global SUV; P11–P12 Step-Through Scooter.

Cross-product reuse is permitted only for methods, software components and generic representations after compatibility review. It does not transfer task labels, physical validity or validation status between platforms. The canonical 72-row applicability matrix remains authoritative for supporting, transfer and not-core relationships.

## 6. Minimum acceptance gates

| Gate | Acceptance evidence | Status |
|---|---|---|
| S0 Protocol | Topic hypothesis, variables, units, simulator assumptions and claim boundary frozen | SPECIFIED |
| S1 Generator | Deterministic generator, versioned configs, reproducible seeds and output manifest | NOT YET VERIFIED |
| S2 Reference | Independent reference derivation, formula/unit tests and UNKNOWN handling | NOT YET VERIFIED |
| S3 Dataset | Leakage audit, grouped splits, hashes, scenario coverage and rights audit | NOT YET VERIFIED |
| S4 Baselines | Baseline implementations and frozen evaluation scripts | NOT YET VERIFIED |
| S5 Experiments | Repeated runs, ablations, uncertainty/calibration, statistical analysis and failure cases | NOT YET VERIFIED |
| S6 Reproduction | Clean rerun from documented commands and archived artifacts | NOT YET VERIFIED |
| S7 External validity | Separate independent real-data/hardware evaluation matched to the intended claim | NOT YET VERIFIED |

No topic is marked TRAINED or VALIDATED by this protocol alone.

## 7. Journal and publication-metric register

For every target journal, record the metric source and year separately:
- SJR: numerical indicator, year and subject category.
- Quartile: SJR/Scimago quartile and JCR quartile as separate fields; never treat them as interchangeable.
- H-index: source and retrieval date; use as contextual journal-level information, not article quality.
- APC: amount, currency, tax/waiver conditions and whether publication is subscription, hybrid or fully open access. APC+1 must be resolved to the exact fee/extra-charge item and source; do not infer its meaning.
- Indexing: Scopus and Web of Science/JCR coverage checked independently, with year and category.

Quartile is a journal/category/year classification, not a guarantee that an individual article satisfies every institution's assessment rules. Journal metrics do not replace methodological quality or peer review.

## 8. Current implementation status

- Protocol and topic-specific design: IMPLEMENTED in this document.
- Canonical P01–P12 topic names and primary product mapping: carried forward from the existing PUI89 research register and applicability matrix.
- Synthetic data generator for all topics: NOT YET VERIFIED.
- Independent reference exporters and unit tests: NOT YET VERIFIED.
- Full 12-topic experiments, training, checkpoints and metrics: NOT YET VERIFIED.
- Real-world validation and deployment readiness: NOT ESTABLISHED.

## 9. Required next engineering increment

Implement a common scenario manifest and per-topic deterministic generator adapters, beginning with analytic geometry and sensor-state tasks. Add unit tests proving seed determinism, reference independence, units, boundary behavior, UNKNOWN propagation, split isolation and no prediction-to-reference data path. Run only in the approved local/CPU environment; do not add paid services, unapproved GitHub Actions, or real-data acquisition to this synthetic-only increment.
