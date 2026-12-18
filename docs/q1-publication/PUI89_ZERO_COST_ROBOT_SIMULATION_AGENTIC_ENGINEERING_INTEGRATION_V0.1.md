# PUI89 Zero-Cost Robot Simulation & Agentic Engineering Integration v0.1

**Status:** DOCUMENTED + SIMULATION-INDEPENDENT CONTRACT IMPLEMENTED. Simulator installation, simulator execution, model training, and robot validation are NOT YET VERIFIED.
**Scope:** research infrastructure for the six existing PUI89 products; this is not a seventh product.

## 1. Decision

Adopt a staged, adapter-based research integration rather than installing or depending on three large platforms at once.

| Layer | Candidate | Initial PUI89 status | Role |
|---|---|---|---|
| Physics / multi-physics | [Genesis World](https://github.com/Genesis-Embodied-AI/genesis-world) | SCREENED — CONDITIONAL | Candidate for complex multi-physics, sensors, parallel scenes and synthetic scenarios |
| Robot dynamics / locomotion | [MuJoCo](https://github.com/google-deepmind/mujoco) and [MuJoCo Playground](https://github.com/google-deepmind/mujoco_playground) | SCREENED — CONDITIONAL | Candidate for articulated dynamics, quadruped locomotion and controlled robot tasks |
| Agentic robotics workflow | [Robotics Antigravity Plugin](https://github.com/google-deepmind/robotics-antigravity-plugin) | SCREENED — HOLD for execution | Optional developer-agent workflow; not a required runtime dependency |

The repositories' upstream source-code licences are Apache-2.0. This does not automatically clear every bundled asset, robot model, skill, dependency, model weight, API call, or generated artifact. Recheck exact pinned revisions and all transitive components before adoption.

## 2. Zero-cost and supply-chain gates

- No paid API, metered service, hosted inference, cloud GPU, subscription, or hardware purchase.
- No installation, package download, model/weight download, simulator asset download, or external execution is authorized by this implementation.
- Prefer CPU-first local execution. GPU acceleration is optional only when existing hardware is available at no cost.
- Screen software, skills, model weights, robot assets, datasets, cloud/services and dependencies separately for licence, commercial-use rights, provenance and PUI89's non-China-origin/control technology restriction.
- The Robotics Antigravity Plugin README describes optional Gemini API-backed skills and runtime downloads of third-party software/robot models. Those paths are disabled/out of scope unless separately reviewed and explicitly approved.
- Do not enable GitHub Actions, deploy, merge, or modify the default branch.

## 3. PUI89 architecture

Human research objective → PUI89 orchestrator → task agents (Research, Scenario Design, Simulation Adapter, Data & Ground Truth, Evaluation, Independent Validation) → evidence gate → reproducible artifact.

The simulator adapter returns observations and simulator-state evidence. The Data & Ground Truth agent may create labels only from deterministic scene geometry, explicit simulator state, physics parameters, direct sensor measurements, deterministic rules and traceable metadata. AI predictions are never ground truth. If evidence is missing or ambiguous, emit UNKNOWN.

Agent outputs are proposals. They cannot directly actuate physical hardware or approve their own validation.

## 4. First implementation target: Sentinel synthetic terrain perception

Start with a simulator-neutral scenario contract and deterministic synthetic labels. The initial scenario dimensions are:
- terrain slope;
- surface friction coefficient;
- surface roughness;
- obstacle coverage;
- sensor-dropout fraction.

The current standard-library utility at `research_tools/robot_simulation_contract.py` validates scenario metadata and derives a transparent *synthetic rule label*. It is not a physics engine, robot controller, learned model, or physical traversability oracle. Thresholds are explicit experimental placeholders and must be pre-registered/calibrated for a later study.

Recommended first experimental comparison after a simulator is approved:
1. deterministic geometry/physics baseline;
2. perception-only baseline;
3. perception with sensor-health/missingness awareness;
4. uncertainty/abstention and out-of-distribution stress tests.

Keep synthetic train/validation/test scenes grouped by terrain-family and scenario seed. Never split near-identical variants across partitions. Report simulator version, asset hashes, random seeds, hardware, runtime, sensor settings, label rule version, failures and uncertainty.

## 5. Product applicability

| Product | Simulation research use | Priority |
|---|---|---|
| Sentinel | Quadruped terrain, contact, balance-recovery scenarios; terrain-perception labels | First |
| AI HOME | Indoor mobility, obstacle and sensor-fault scenarios | Later |
| AI NOMAD | Compact four-wheel mobility, terrain and route scenarios | Later |
| Coconut Harvest AI | Arm kinematics, reachability and collision scenarios; no harvesting hardware assumed | Later |
| AI Global SUV | Road-scene simulation only where it directly supports an approved perception study | Later |
| AI Step-Through Scooter | Rider-view / road-hazard scenarios; no autonomous vehicle actuation | Later |

This mapping does not imply that robot models, CAD, calibrated sensors or physical configurations exist.

## 6. Evidence gates

- G0 — DOCUMENTED: architecture and source links recorded.
- G1 — SCREENED: exact upstream revision, licence, origin/control, dependencies and assets reviewed.
- G2 — APPROVED: Founder authorizes the exact installation/assets and compute plan.
- G3 — IMPLEMENTED: adapter and scenario code present.
- G4 — TESTED: local tests and simulator smoke tests actually run and recorded.
- G5 — EVALUATED: baselines, ablations, uncertainty and failure analysis completed.
- G6 — INDEPENDENTLY VALIDATED: separate review and (where applicable) physical safety/field evidence.

Current state: G0 and a simulator-independent portion of G3. G1 is partial; G2–G6 are not complete. No simulator was installed or executed in this change.

## 7. Reproducibility commands

Run the dependency-free contract tests:

```bash
python -m unittest research_tools.test_robot_simulation_contract -v
```

Generate a deterministic scenario JSONL file:

```bash
python research_tools/robot_simulation_contract.py --output /tmp/pui89_sentinel_scenarios.jsonl
```

The output is synthetic scenario metadata and rule-derived labels, not simulator output or real-world ground truth.
