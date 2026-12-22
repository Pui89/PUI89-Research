# PUI89 — 12-Topic Technical Implementation Blueprint

**Date:** 21 December 2026  
**Status:** IMPLEMENTATION MAP / DOCUMENTED. Existing code paths were inspected through the repository. This document does not claim that the generators, validators, tests, baselines or portfolio runner have been executed in this session.  
**Authority:** The [Canonical 12-Topic Registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md) and [Canonical 12-Topic Research Protocols](PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) control topic identity, scope and scientific boundaries.

## 1. Objective and non-negotiable rules

Turn the 12 topic protocols into independently reproducible synthetic-data and evaluation packages, coordinated by the existing local portfolio runner.

- 6 products × 2 topics = 12 canonical topics; the 72 product-topic workstreams remain a separate portfolio-planning layer.
- Synthetic-first, CPU/local-first and zero-cost. No paid API, hosted GPU, metered cloud, paid service or Kaggle dependency.
- No human annotation, expert-created labels, manual label correction, manual boxes/masks, pseudo-labels, clustering-derived labels or AI predictions as ground truth.
- Automatic GT may use only known synthetic geometry, simulator state, physics, independently defined sensor measurements, calibration and versioned deterministic rules.
- Keep simulator-only oracle state out of model inputs. Store it only in the GT/audit channel.
- Use `UNKNOWN` when evidence, visibility, calibration or sensor availability is insufficient.
- Synthetic GT, physical measured GT and any later operational labels must remain separate.
- A code file, config, generated synthetic record or passing synthetic test is not physical validation or novelty clearance.
- N02 remains PROPOSED / DOCUMENTED and NOVELTY HOLD.

## 2. Existing implementation components inspected

| Layer | Existing repository component | Intended responsibility | Evidence boundary |
|---|---|---|---|
| Canonical runtime map | `src/pui89_core/topics.py` | Topic ID, product, title, target and GT-source mirror | Registry mirror; not proof of runtime alignment until tests run |
| Per-topic generators | `src/pui89_core/topic_generators.py` | Deterministic synthetic scenarios, automatic GT, JSONL serialization and manifest hashing | Source code exists for C01–M02; execution not verified here |
| Semantic checks | `src/pui89_core/synthetic_semantics.py` | Topic-aware GT consistency and simulator-oracle leakage checks | Source code exists; runtime coverage not verified here |
| Topic generator tests | `tests/test_topic_generators.py`, `tests/test_synthetic_semantics.py`, `tests/test_topic_registry.py` | Regression coverage for topic generation, semantic rules and registry | Test files exist; not run in this session |
| Experiment specifications | `config/q1_experiments/{C01…M02}.yaml` | Topic-specific protocol, split, metrics and release gates | Configs are subject to the merged fail-closed structural gate |
| Dataset and split utilities | `src/pui89_core/group_split.py`, `src/pui89_core/validation.py`, `src/pui89_core/ood.py`, `src/pui89_core/robustness.py` | Group isolation, data checks, OOD and robustness utilities | Inspect and test each interface before production use |
| Portfolio orchestration | `research_tools/run_q1_portfolio.py` | Governance/config/dossier preflight, 72-workstream planning/screening and multiseed synthetic execution | Local CPU orchestration; no GitHub Actions, downloads or deep-learning training |
| Config gate | `tools/validate_q1_experiment_configs.py` | Fail-closed structural check against canonical registry and policy | Text-level structural validation, not a YAML parser or scientific validation |

**Important interface warning:** `tools/shared_ai_core/task_evaluators.py` currently exposes generic P01–P12 task adapters. Do not silently assume P01–P12 map one-to-one to canonical C01–M02. Create and test an explicit mapping before using those evaluators for canonical paper results.

## 3. Canonical topic implementation matrix

Each row defines the synthetic scenario, GT authority, first baseline, and minimum evaluation contract. Candidate neural models remain unapproved until code, checkpoint, upstream lineage, licence, origin/control, resource and task-fit reviews pass.

| Topic | Synthetic generator and controlled factors | Automatic GT authority | First baseline | Primary evaluation |
|---|---|---|---|---|
| **C01** | Procedural coconut-like appearance; hue, saturation, brightness, texture, illumination, viewpoint, blur and occlusion | Generator material/appearance parameters + versioned four-bin observable-appearance rule | HSV/colour-texture rules; then SVM or Random Forest | Macro-F1, per-group precision/recall, confusion matrix, view consistency, calibration, UNKNOWN coverage |
| **C02** | Procedural orchard clusters; known 3D targets, calibrated camera poses, multi-view projections and partial/full occlusion | 3D mesh/transforms, camera intrinsics/extrinsics, depth and visibility state | Calibrated geometry/triangulation and RGB-D centroid | 3D centre/range MAE/RMSE, reprojection error, IoU/AP where applicable, error by range/occlusion, uncertainty coverage |
| **S01** | Terrain meshes/height maps; slope, roughness, steps, gaps, clearance, friction, gait, payload and robot geometry | Terrain geometry + declared quadruped configuration + contact/support/simulator state | Geometric thresholds, support-polygon and clearance checks | Traversability macro-F1, false-safe rate, simulated step/route success, calibration, UNKNOWN coverage |
| **S02** | Separate and joint terrain excitation, gait harmonics, contact impulses and injected robot/sensor faults; vary speed, gait, terrain and timing | Simulator dynamics, source-separated excitation, contact forces, joint/motor state and injected fault event | Signal statistics/frequency rules and physics-residual thresholds | Event macro-F1, source-attribution accuracy, detection delay, false alarms, calibration, UNKNOWN coverage |
| **H01** | Room/layout/anonymous agent simulation; occupancy transitions, sensor placement, occlusion and lighting | Simulator agent presence/position, room geometry and sensor state | Geometric occupancy count and motion/range thresholds | Occupancy precision/recall/F1, count MAE, transition delay, calibration, privacy-leakage tests |
| **H02** | Bounded leak, smoke, temperature, electrical and humidity events; nuisance events, drift, dropout, stuck-at and stale sensors | Simulator physical event state, declared sensor response and injected sensor-fault state | Per-sensor thresholds, then deterministic evidence-fusion rules | Hazard precision/recall, false alarms, detection lead time, fault detection, evidence-state accuracy, UNKNOWN coverage |
| **N01** | Rigid-body luggage episodes: pickup, set-down, tilt, rolling, impact and stationary; vary payload, centre of mass, orientation and sensor timing | Rigid-body pose/velocity/acceleration, contact events/impulses, sensor transforms and event rules | Threshold/state machine and signal-feature classifier | Event macro-F1, sequence accuracy, event timing error, impulse error, calibration, UNKNOWN coverage |
| **N02** | Multi-node/lumped thermal RC scenarios; workload, ambient, heat sources, fan degradation, airflow obstruction, thermal resistance and sensor faults | Thermal-network state, heat inputs, boundary conditions and injected degradation/fault state; oracle state kept out of inputs | Fixed temperature threshold, healthy-model residual, EWMA/CUSUM | Fault macro-F1/PR-AUC, detection delay, false alarms, thermal-limit exceedance, energy/task, throughput, UNKNOWN coverage |
| **V01** | Road/water scene geometry; road elevation, obstacles, water surface, rain/fog/lighting and vehicle camera pose | Road mesh/elevation, water-surface geometry, camera calibration and simulator hazard state | Geometric road/water estimation and classical segmentation/depth | Road/water IoU, depth MAE/RMSE, hazard precision/recall, warning lead time, calibration, UNKNOWN by condition |
| **V02** | Vehicle/world episodes with asynchronous camera/radar/wheel/IMU streams; vary latency, timestamp drift, dropout, calibration and modality conflict | Simulator world/vehicle state, true event state, source timestamps, calibration and injected faults | Timestamp-window alignment + rule fusion; then late fusion | Risk/event F1, calibration, timestamp sensitivity, fault detection, false alerts, abstention coverage and risk–coverage |
| **M01** | Rider-view road profile and water surface; camera height/pitch, slope, reflections, visibility and waterline occlusion | Road elevation/profile, water-surface geometry, camera pose/calibration and visibility state | Road-plane/waterline geometry; calibrated depth comparator if available | Depth MAE/RMSE, waterline localisation, hazard precision/recall, calibration, UNKNOWN for unobservable references |
| **M02** | Declared two-wheel dynamics; speed, curvature/steering, friction and disturbances; inject IMU bias/drift/dropout and wheel-speed/timestamp faults | Simulator vehicle/rider state, wheel/contact state, inputs, physical parameters and deterministic instability/fault rules | Physics residual thresholds and kinematic/dynamic rules | Instability event F1, warning lead time, false alarms, state error, fault attribution, calibration, UNKNOWN coverage |

## 4. Dataset package contract

One dataset package per topic, seed and generator version. Do not mix topics in a single training dataset.

Recommended layout:

```text
runs/<run_id>/<topic_id>/<seed>/
  records.jsonl
  manifest.json
  split_manifest.json
  semantic_audit.json
  integrity_audit.json
  generation_report.json
```

Minimum record fields:

- Identity: `schema_version`, `record_id`, `topic_code`, `product`, `sequence_id`, `sample_index`.
- Reproducibility: `seed`, `timestamp_s`, `generator_version`, simulator/config version and units.
- Provenance: `data_class=SYNTHETIC`, source/rule identifier, coordinate frames and calibration metadata where relevant.
- Model input: only observable/allowed features; no hidden simulator oracle values or injected fault labels.
- GT: `target`, `value`, `status=KNOWN|UNKNOWN`, `source`, `rule`, and explicit false flags for human annotation, manual correction, pseudo-label and AI-prediction GT.
- Manifest: topic ID, product, record count, seed, generator/config version, policy version, file size, SHA-256 and evidence status.

Use deterministic JSONL serialization and SHA-256 over the exact bytes. A manifest hash proves file integrity, not label correctness, rights, scientific validity or physical realism.

## 5. Mandatory execution gates

1. **G0 — Static alignment:** all 12 topic IDs/products/titles match the canonical registry; all 12 configs and dossiers pass their structural gates.
2. **G1 — Generator smoke:** for every topic and at least two fixed seeds, generate a small sample; require deterministic byte-identical output for identical inputs.
3. **G2 — GT semantics:** run both record-contract and topic-specific semantic audits; check UNKNOWN consistency, label-policy flags, target names, units/ranges and oracle leakage.
4. **G3 — Dataset integrity:** verify non-empty files, counts, SHA-256, unique IDs, seed isolation, group-disjoint splits and sealed test membership.
5. **G4 — Baselines:** run deterministic/classical baselines first; record code/config/seed, train/validation/test group manifests and resource use.
6. **G5 — Robustness:** evaluate declared shifts, sensor dropout/faults, contradictions, OOD and abstention; report condition-specific failures.
7. **G6 — Statistical report:** predeclare primary endpoint; report confidence intervals, effect sizes, class/condition slices and negative results.
8. **G7 — Independent/physical evidence:** independent review is separate; physical claims require calibrated instruments, safe protocols and physical measured GT. Never infer this gate from synthetic success.
9. **G8 — Novelty and publication:** claim-level literature/patent review, rights audit, journal scope/indexing/quartile and all author charges. N02 stays HOLD until defensible novelty is evidenced.

Any failed or missing gate blocks progression; do not silently downgrade a failed gate to PASS.

## 6. Parallel execution design

- Parallelize across independent topic × seed jobs with a bounded shared CPU budget.
- Keep each job's config, random seed, output directory, logs and manifest isolated.
- Avoid nested oversubscription: the portfolio runner's total CPU worker budget must be shared across child jobs, not multiplied by 12 topics × 5 seeds.
- Run governance, dossier and config preflights before generation. If any fails, stop before creating datasets.
- Run per-topic semantic/integrity checks before admitting a dataset to baseline evaluation.
- Never train across topic boundaries unless a separately approved transfer-learning experiment defines the source/target split and leakage controls.
- Preserve failed job logs and partial artifacts; mark incomplete seeds as incomplete rather than averaging them as if complete.

## 7. Local command sequence

From the repository root, after a current checkout:

```bash
# 1. Topic generator and semantic regression tests
python -m unittest tests.test_topic_registry tests.test_topic_generators tests.test_synthetic_semantics

# 2. Group split and portfolio/config safeguards
python -m unittest tests.test_group_split tests.test_validate_q1_experiment_configs tests.test_q1_portfolio_orchestrator

# 3. Safe planning and screening only; no dataset generation
python research_tools/run_q1_portfolio.py --plan-only --output-dir runs/q1_plan_check --workers 12 --workstream-workers 72

# 4. Synthetic generation is a separate explicit run after all gates pass
python research_tools/run_q1_portfolio.py --output-dir runs/q1_synthetic_run --count 1200 --workers 12 --workstream-workers 72
```

The final command generates synthetic evidence only; it does not authorize model-weight downloads, deep-learning training, real-data intake, physical trials or publication. Confirm local disk capacity and inspect the runner's preflight report before a large run. Do not reuse a non-empty output directory.

## 8. Current implementation status and next engineering tasks

| Component | Repository evidence | Status in this blueprint |
|---|---|---|
| Canonical 12-topic runtime map | `src/pui89_core/topics.py` | SOURCE PRESENT; tests not run here |
| 12 deterministic topic scenarios | `src/pui89_core/topic_generators.py` | SOURCE PRESENT; execution not verified here |
| JSONL serialization and SHA-256 manifest | Same generator module | SOURCE PRESENT; execution not verified here |
| Topic semantic/oracle-leakage checks | `src/pui89_core/synthetic_semantics.py` | SOURCE PRESENT; execution not verified here |
| Unit-test files | `tests/test_topic_generators.py`, `tests/test_synthetic_semantics.py`, `tests/test_topic_registry.py` | TESTS PRESENT; not executed here |
| Per-topic YAML experiment configs | `config/q1_experiments/` | 12 FILES PRESENT; structural gate merged; runtime tests not run here |
| Portfolio orchestration | `research_tools/run_q1_portfolio.py` | SOURCE PRESENT; full local run not executed here |
| Trained models/checkpoints | No training evidence established by this document | NOT VERIFIED |
| Independent evaluation | No independent report established by this document | NOT VERIFIED |
| Physical validation | No instrumented physical evidence established by this document | NOT VERIFIED |
| Novelty clearance | Canonical registry holds G1; N02 explicitly HOLD | HOLD |

**Next engineering work:** run the small deterministic smoke tests first; repair any generator/semantic failures; then connect the canonical C01–M02 outputs to explicitly mapped, topic-specific evaluators. Do not start deep-learning training until generated dataset contracts, group splits, rights gates and baseline reports pass. N02 novelty review is a separate blocker and cannot be cleared by successful code execution.

## 9. Scope exclusions

This blueprint does not approve hardware purchases, sensors, robotics trials, paid compute, cloud services, package installation, model downloads, dataset downloads, GitHub Actions, merges or deployments. It does not claim that any topic is Q1-ready, novel, trained, tested, physically validated or commercially ready.


## 10. PUI89 360° Engineering overlay

Apply [PUI89 360° Engineering](../../PUI89_360_DEGREE_ENGINEERING_STANDARD_V1_2026-12-22.md) to the existing C01–M02 generators, configurations and dossiers. It introduces no new research IDs. Each topic dossier contains its own product-relevant robustness, fault, privacy/security, resource/energy and durability experiment overlay. Extend the machine-readable topic configurations with the `engineering_360` block and keep its status PROPOSED_NOT_RUN until execution evidence is retained. The shared non-regression rule forbids sacrificing primary task quality or any safety/security/privacy/reliability hard gate to reduce cost, latency or energy.
