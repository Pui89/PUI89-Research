# PUI89 — 12-Topic Parallel Research Implementation Sprint

**Date:** 21 December 2026  
**Branch:** `implementation/12-topic-methodology-sprint-20261221`  
**Status:** IMPLEMENTATION PLAN ADDED; source-code execution and scientific validation remain NOT YET VERIFIED.  
**Authority:** Canonical 12-Topic Registry, active v1.1 Research Protocols, Q1 Research Quality & Evidence Standard, and Technical Implementation Blueprint.

## 1. Purpose and evidence boundary

This sprint converts the approved 12-topic protocols into a traceable implementation sequence. It is synthetic-first, CPU/local-first and zero-cost. It does not authorize paid services, Kaggle, GitHub Actions, deployment, merging, physical testing or publication submission.

The repository blueprint identifies existing implementation components:
- `src/pui89_core/topics.py` — canonical runtime topic map.
- `src/pui89_core/topic_generators.py` — deterministic topic generators and automatic-GT records.
- `src/pui89_core/synthetic_semantics.py` — topic-aware semantic and oracle-leakage checks.
- `tests/test_topic_generators.py`, `tests/test_synthetic_semantics.py`, `tests/test_topic_registry.py` — regression tests.
- `config/q1_experiments/C01.yaml` through `M02.yaml` — experiment specifications.
- `research_tools/run_q1_portfolio.py` — local portfolio preflight and orchestration.

**Important:** source files existing is not evidence that they execute correctly. No generator, validator, test, dataset run, training job or experiment is marked PASS by this plan.

## 2. Parallel topic implementation matrix

| Topic | Synthetic implementation target | Automatic ground-truth authority | First benchmark | Required topic-specific acceptance |
|---|---|---|---|---|
| C01 | Procedural coconut-like appearance with controlled hue, saturation, brightness, texture, illumination, viewpoint, blur, occlusion and background | Generator appearance parameters mapped by a versioned four-group observable-appearance rule | HSV/colour-texture rules; SVM or Random Forest | Four-group label invariants; boundary cases become UNKNOWN; held-out object and appearance-family split; no maturity/harvest-readiness inference |
| C02 | Orchard clusters, known 3D target geometry, calibrated multi-view cameras, depth and controlled partial/full occlusion | Mesh/transform, camera intrinsics/extrinsics, depth and visibility state | Calibrated geometry/triangulation and RGB-D centroid | Projection/reprojection consistency; invisible targets UNKNOWN; simulator 3D target/range excluded from model inputs |
| S01 | Terrain meshes/height maps with slope, roughness, steps, gaps, friction, clearance, gait, payload and robot-geometry variation | Terrain geometry, declared robot envelope, contact/support and simulator state | Geometric thresholds, support polygon and clearance | Robot-conditioned rule invariants; false-safe rate; operating envelope explicit; no universal safety claim |
| S02 | Separate and joint terrain excitation, gait harmonics, contact impulses, robot faults and sensor faults with timing/noise variation | Simulator dynamics, source components, contact forces, joint/motor state and injected-fault state | Signal statistics/frequency rules and physics-residual thresholds | Observable input excludes latent source components and injected fault labels; source reconstruction audit remains GT-only; sensor-quality abstention enforced |
| H01 | Room layouts, anonymous agent presence/position, occupancy transitions, occlusion and sensor placement | Simulator occupancy geometry, agent presence and sensor state | Geometric occupancy count and range/motion thresholds | No face, voice, biometric, demographic or persistent identity fields; identity-leakage tests; room/layout-disjoint split |
| H02 | Bounded leak/smoke/temperature/electrical/humidity events, nuisance events, drift, dropout, stuck-at, stale readings and sensor conflict | Simulator event state, declared physical-source parameters, sensor response and injected faults | Per-sensor thresholds and deterministic evidence fusion | Three states: hazard-supported, no-hazard-supported, UNKNOWN; sensor-specific observability and fault rules; no certified-safety claim |
| N01 | Rigid-body luggage episodes: lift, tilt, roll/pull, set-down, drop/impact and stationary; payload/COM/orientation/sensor placement variation | Rigid-body pose/velocity/acceleration, contact events/impulses, transforms and deterministic event rules | Threshold/state machine and signal-feature classifier | Time-alignment and event-order invariants; handling event is not physical damage; latent event state excluded from inputs |
| N02 | Declared multi-node thermal network with workload, ambient, heat sources, fan/airflow and cooling-degradation/fault scenarios | Thermal-network state, heat inputs, boundary conditions, declared fan assumptions and injected fault state | Fixed thresholds, healthy-model residual, EWMA/CUSUM | Thermal equations/units and parameter provenance explicit; oracle temperatures/degradation labels excluded from inputs; NOVELTY HOLD remains until claim-level review |
| V01 | Road/water geometry under rain, fog, lighting, reflections, obstacles and visibility variation | Road elevation/mesh, water-surface geometry, camera calibration and simulator hazard state | Geometric road/water estimation and classical segmentation/depth | Water depth and road geometry consistency; adverse-condition strata; no wading or safe-crossing guarantee |
| V02 | Asynchronous camera/radar/wheel/IMU episodes with latency, drift, dropout, calibration error and modality conflict | Simulator world/vehicle state, true event state, source timestamps/calibration and injected faults | Timestamp-window alignment plus deterministic rule fusion | No latent hazard score in inputs; timestamp perturbation and missing-modality tests; risk estimate must abstain when evidence is insufficient |
| M01 | Rider-view road profile and water surface with camera height/pitch, slope, reflection, visibility and waterline occlusion | Road elevation/profile, water-surface geometry, camera pose/calibration and visibility state | Road-plane/waterline geometry; calibrated depth comparator if admitted | Depth target only when geometrically observable; UNKNOWN for occluded/ambiguous waterline; rider-view/two-wheel scope retained |
| M02 | Declared two-wheel dynamics with speed, curvature/steering, friction, disturbances and IMU/wheel-speed/timestamp faults | Simulator vehicle/rider state, wheel/contact state, control inputs, parameters and deterministic instability rules | Physics-residual thresholds and kinematic/dynamic rules | Stability/fault labels derived from simulator physics; true friction/yaw and injected fault state excluded from model inputs; no actuator-control/safety claim |

## 3. Shared implementation gates

All 12 topics use the same gate order, but each topic must pass independently.

### G0 — Canonical alignment
- Topic ID, product, exact title, scope, automatic-GT source and boundary match the canonical registry.
- Protocol, dossier and YAML configuration identify the same topic.
- Any mismatch blocks that topic; do not silently repair scope.

### G1 — Generator smoke and determinism
- Run each topic with at least two fixed seeds and a small smoke sample.
- Verify deterministic output for identical code/config/seed.
- Verify different seeds produce variation without breaking invariants.
- Record command, environment, commit, seed, record count and elapsed time.

### G2 — Label and semantic integrity
- Every record has canonical topic ID, product, target name, source and rule version.
- Status is exactly KNOWN or UNKNOWN; UNKNOWN has null target value.
- Check topic-specific physical/geometry invariants and units.
- Check no human annotation, manual correction, pseudo-label or AI-prediction ground truth.
- Check simulator oracle variables are stored only in audit/GT fields and never in model inputs.

### G3 — Dataset and split integrity
- One immutable dataset package per topic, generator revision and seed.
- Group-disjoint train/validation/test partitions by the true independent unit (object, scene, episode, route, layout or scenario family).
- All frames/views/windows from one group stay in one partition.
- Seal test groups before model selection; detect duplicate and near-duplicate leakage.
- Produce JSONL, manifest, split manifest, semantic audit, integrity audit and SHA-256.

### G4 — Baselines and controlled experiments
- Implement a transparent deterministic/classical baseline first.
- Add statistical or learned models only after licensing, provenance, origin/control, resource and task-fit review.
- Freeze primary endpoint, practical effect threshold, split, baseline, ablations, negative controls and sample-size rationale before opening the test set.
- Report per-condition performance, UNKNOWN coverage, calibration, confidence intervals, effect sizes, resource use and failures.

### G5 — Independent verification and physical boundary
- A clean rerun or independent evaluator reproduces the package and metrics.
- Synthetic-only findings remain explicitly synthetic.
- Physical validation requires separate calibrated real-sensor/hardware evidence; it cannot be inferred from synthetic success.

### G6 — Publication readiness
- Claim-level literature and patent review; novelty remains HOLD until supported.
- Verify current journal scope, indexing, category-specific quartiles and the actual zero-cost route: $0 APC, $0 submission fee and no mandatory page/publication charges.
- Every claim in the manuscript maps to a traceable artifact or cited source.

## 4. Execution order and parallelism

**Wave A — all 12 in parallel:** G0 alignment audit, inspect topic generator/config/dossier interfaces, and write topic-specific model/label contracts.

**Wave B — all 12 in parallel:** generator smoke tests, deterministic-seed checks, semantic invariants and oracle-leakage audits. Fix only evidenced defects.

**Wave C — all 12 in parallel:** dataset generation, group-disjoint splits, manifests, SHA-256 and integrity audits.

**Wave D — all 12 in parallel:** classical baselines, negative controls, ablations, OOD/robustness and statistical analysis.

**Wave E — all 12 in parallel:** evidence-based figures, complete manuscript sections, independent reruns and journal screening.

Do not generate large datasets before Wave B passes. Do not train models before G0–G3 pass. Do not write numerical Results before G4 experiments execute.

## 5. Evidence ledger — initial state at sprint creation

| Evidence item | Portfolio status | Rule |
|---|---|---|
| Canonical topic definitions and protocols | DOCUMENTED | Does not prove execution |
| Existing generator source files | IMPLEMENTATION PRESENT / NOT YET VERIFIED | Must execute and pass topic tests |
| Existing semantic-check source | IMPLEMENTATION PRESENT / NOT YET VERIFIED | Must execute; inspect coverage |
| Existing YAML experiment specifications | DOCUMENTED / TBD VALUES REMAIN | Freeze TBD values before confirmatory runs |
| Generator smoke tests | NOT YET VERIFIED | No PASS without logs |
| Deterministic multi-seed tests | NOT YET VERIFIED | No PASS without hashes/output comparison |
| Dataset files and manifests | NOT YET VERIFIED | No download/generation claim without files |
| Rights/provenance checks | NOT YET VERIFIED | Synthetic assets still need generator provenance; external assets need asset-level rights |
| Baselines/training/experiments | NOT RUN / NOT YET VERIFIED | No results may be written |
| Scientific plots/results figures | NOT YET AVAILABLE | Create from verified outputs only |
| Physical validation | NOT PERFORMED | Separate future evidence gate |
| Novelty | HOLD / NOT CLEARED | N02 explicitly remains novelty HOLD |
| Q1 journal and $0 route | NOT YET VERIFIED | Must be checked close to submission |

## 6. Known engineering cautions to resolve during Wave A/B

1. The technical blueprint warns that generic P01–P12 task adapters are not automatically equivalent to canonical C01–M02. Require an explicit, tested mapping before reuse.
2. Inspect the complete `topic_generators.py` and semantic checks for each topic; a generator record existing does not prove the sensor model is physically plausible or labels are scientifically adequate.
3. Review all `TBD` fields in experiment YAMLs before any confirmatory run.
4. Verify S02 latent decomposition is retained only in audit/ground-truth channels and excluded from model features.
5. Verify every UNKNOWN rule is triggered by a real observability/calibration/quality precondition, not merely a convenient random label.
6. Preserve N01/N02 as research tracks only; this sprint does not initiate AI NOMAD 2027 product development or import its design assumptions.

## 7. Definition of done for one topic

A topic is not called complete until:
- G0–G6 evidence exists for that topic;
- source and configuration revisions are pinned;
- dataset and split hashes are recorded;
- baseline, ablation, negative-control, OOD and robustness outputs are reproducible;
- statistics and failure analysis are complete;
- independent rerun agrees within declared tolerance;
- manuscript claims and figures trace to those artifacts;
- journal route and author charges are verified.

Until then, retain the highest actually evidenced stage and report the next blocker. Never average a planned task into a completion percentage.
