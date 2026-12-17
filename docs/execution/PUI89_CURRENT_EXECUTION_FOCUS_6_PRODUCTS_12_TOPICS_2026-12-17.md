# PUI89 — Current Execution Focus: 6 Products × 12 Topics
**Date:** 17 December 2026  
**Status:** DOCUMENTED / EXECUTION CONTROL — this plan does not claim that tests, data acquisition, training, physical prototypes or validation have been completed.

## 1. Decision

Freeze the portfolio at exactly six products and twelve canonical research topics. Do not add products, topics, model families or parallel dashboards during this execution cycle. Use the Canonical 12-Topic Research Registry, Research Alignment Matrix, topic protocols, Master Gap Register and existing execution board as authorities; this document only sequences work and clarifies the next actions.

**Operating principle:** complete and evidence the existing portfolio before expanding scope.

## 2. Canonical portfolio — do not rename or reassign IDs

| Product | Topic 1 | Topic 2 |
|---|---|---|
| Coconut Harvest AI | C01 — Automatic Coconut Appearance-Group Classification under Visual Variations | C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| PUI89 Sentinel | S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| AI HOME | H01 — Privacy-Preserving Identity-Free Occupancy Estimation | H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| AI NOMAD | N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data | N02 — Privacy-Preserving Context-Aware Travel Environment Perception |
| PUI89 AI Global SUV | V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| AI Step-Through Scooter | M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

Shared AI Core, PIRB, data/ground-truth tools, simulation and verification are reusable infrastructure; they are not additional products or research topics.

## 3. Execution waves

The waves are a scheduling choice, not a change to topic priority in the canonical registry and not a claim that later topics are unimportant.

| Wave | Topics | Purpose | Exit evidence |
|---|---|---|---|
| 0 — Portfolio control | All 6 products / 12 topics | Reconcile IDs, titles, requirements, dependencies, status and evidence links | Canonical registry and product/topic map agree; blockers recorded |
| 1 — First executable vertical slices | N01, H02, C01 | Exercise three distinct pipelines: inertial/contact event reconstruction; fault-aware multimodal hazard evidence; deterministic visual appearance groups | Generator/GT/manifest/validator and baseline test records for each pilot; no unsupported labels |
| 2 — Perception and spatial extension | C02, S01, H01, N02 | Extend geometry, depth, occupancy, privacy and dynamic-scene evaluation | Topic-specific synthetic scenarios, deterministic GT and locked evaluation plans |
| 3 — Vehicle and mobility extension | S02, V01, V02, M01, M02 | Extend temporal dynamics, water/road geometry, asynchronous sensor fusion and two-wheel stability | Topic-specific simulator/measurement contracts, failure tests and risk boundaries |
| Continuous — Product engineering | All 6 products | Maintain measurable requirements, system architecture, safety, privacy, cost and verification plans | Requirement-to-test traceability for every product |

## 4. One execution pipeline for every topic

1. **Scope lock:** use the canonical ID, title, product owner, research question and explicit exclusions.
2. **G1 novelty screen:** compare the precise task, target, context, ground truth, method and evaluation with closest prior work. Current G1 status remains HOLD until the literature evidence supports a decision.
3. **G2 data/model screen:** verify exact asset/model/weight provenance, origin and control, commercial-use and AI-training/adaptation rights, privacy, restrictions and zero-cost access.
4. **G3 deterministic GT:** use procedural geometry, simulator state, physics, calibrated sensor measurements or deterministic rules. No human annotation, manual label correction or pseudo-labels. AI predictions are never ground truth; unsupported states are UNKNOWN.
5. **G4 baseline and test design:** freeze grouped splits, simple baselines, metrics, ablations, counterfactuals, robustness cases, acceptance criteria and locked test set before final evaluation.
6. **G5 implementation and execution:** record exact command, source revision, environment, seed, inputs, outputs, failures, resource use and hashes. Code presence is not a test pass.
7. **G6 independent validation:** use an independent reference or reproduction, report limitations and keep synthetic results separate from physical measurements.
8. **Product transfer gate:** translate only supported findings into product requirements; conduct product-specific safety and integration review before any deployment claim.

## 5. Immediate work order

| Order | Action | Required artifact / evidence | Gate |
|---:|---|---|---|
| 1 | Reconcile README, canonical registry, alignment matrix, protocols, migration index, completeness matrix and publication board | Cross-document consistency check; legacy N01/N02 wheel-terrain wording marked deprecated for AI NOMAD | P0 |
| 2 | Audit all six product requirements and architecture records | Six product requirement/architecture status rows with evidence links, exclusions and missing measurements | P0 |
| 3 | Run existing local/offline software tests without GitHub Actions | Full command, environment, exit code, test count and failures; attach logs | P0 |
| 4 | Execute the Wave 1 N01/H02/C01 vertical slices | Per-topic deterministic fixture, GT validator report, manifest with hashes and baseline outputs | P1 |
| 5 | Freeze evaluation protocols for all 12 topics | Grouped split plan, baselines, PIRB P1–P7 metrics, ablations, counterfactual and OOD plan | P1 |
| 6 | Continue exact-asset and model rights screening | Per-asset PASS / CONDITIONAL-HOLD / REJECT decision; only PASS may enter training approval | P0 |
| 7 | Train only if every data/model/compute gate passes | Reproducible run, configuration, logs, checkpoint hash and load test | HOLD until prerequisites pass |
| 8 | Transfer validated research findings to product engineering | Requirement-to-test links and product-specific review | After G6 |

### Suggested local test sequence

Run from the repository root in a free local Python environment. Do not use GitHub Actions for this plan. Stop at the first environment/dependency failure, record it, and do not report unexecuted later commands as passed.

```bash
python -m pytest -q tests/test_visual_scenes.py
python -m pytest -q tests/test_pirb_engine.py tests/test_pirb_scenarios.py
python -m pytest -q tools/ground_truth/tests/test_engine.py
python -m pytest -q tools/training/tests
```

After tests, inspect the existing synthetic smoke tools and run only those whose prerequisites and resource requirements are confirmed:

```bash
python tools/training/run_canonical_task_contract_smoke.py
python tools/training/run_all_synthetic_smoke.py --help
```

The schematic visual scene generator currently documents 96×72 schematic fixtures, not photorealistic images, calibrated sensor outputs, ROS bags or physical dynamics. Passing its software tests would verify software behavior only, not model accuracy, sensor validity, product safety or real-world performance.

## 6. Mandatory constraints

- Exactly six products and twelve canonical topics. No scope expansion in this cycle.
- Zero-cost first: no paid API, paid cloud/GPU, paid service, purchase or Kaggle.
- No unapproved GitHub Actions; this plan uses local/offline tests.
- Do not edit main, merge PRs, deploy or publish product claims without the required approval.
- Follow the current data-origin/control policy and asset-level commercial-use, AI-training and privacy review. Unknown provenance or rights = HOLD.
- No human annotation, manual label correction or pseudo-labels. AI predictions are not ground truth.
- Separate synthetic GT from physical measured GT.
- Do not claim training, checkpoints, runtime tests, physical prototypes, certification, customer acceptance or validation without direct evidence.

## 7. Status reporting template

For every topic and product, report:
- **Status:** PROPOSED / DISCOVERED / SCREENED / APPROVED / IMPLEMENTED / TRAINED / TESTED / VALIDATED / HOLD / NOT YET VERIFIED.
- **Evidence:** exact repository path, commit/PR, command/run ID, artifact and SHA-256 where applicable.
- **Blocker:** exact missing prerequisite; name the owner role.
- **Next action:** one executable task with an observable exit condition.

A document, open PR, source file or authored test is not proof that a command ran. Synthetic pipeline success is not physical validation. No topic is publication-ready until its novelty, rights, method, experiments and independent evidence gates pass.

## 8. Definition of done for this execution cycle

The cycle is complete only when:
1. The six product requirements and twelve canonical topic identities are consistent across authoritative documents.
2. All twelve topics have explicit research questions, automatic-GT sources, exclusions, grouped splits, baselines, metrics and falsification criteria.
3. The three Wave 1 vertical slices have executed, reproducible software evidence and honest limitations.
4. Every dataset/model used has passed exact-asset rights, provenance, origin/control and privacy gates.
5. No training, physical validation or product capability is claimed without its own recorded evidence.

**Next operating decision:** execute the first unblocked action in the work order; do not create another strategy document or broaden the portfolio.
