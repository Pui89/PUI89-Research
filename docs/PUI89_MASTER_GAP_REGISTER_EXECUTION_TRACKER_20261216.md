# PUI89 Master Gap Register — Execution Tracker

**Record date:** 2026-12-16  
**Portfolio:** exactly six products, twelve research topics and the Shared AI Core as infrastructure  
**Purpose:** operational companion to the existing [Six-Product Gap & Upgrade Register v1.0](PUI89_SIX_PRODUCT_GAP_AND_UPGRADE_REGISTER_V1.0.md). This file adds execution control; it does not duplicate or replace the canonical product register, research title register, topic protocols or architecture specifications.

> **Evidence rule:** repository documentation, a merged PR, code presence, a proposed workflow or a synthetic fixture does not prove that a complete test suite ran, a model trained, a dataset was approved, or a physical product was validated. Update a status only when its stated evidence exists.

## 1. Status vocabulary

| Status | Meaning |
|---|---|
| PROPOSED | Work identified; scope or approach not yet approved |
| DOCUMENTED | Policy, requirements or method written; implementation not implied |
| IMPLEMENTED | Traceable code or artifact exists; execution not implied |
| TESTED | Test actually executed; command, environment, result and failures recorded |
| VALIDATED | Independent or product-relevant evidence supports the stated use and conditions |
| HOLD | Blocked by a prerequisite, rights, safety, origin, cost or approval gate |
| NOT YET VERIFIED | Evidence is not available in the reviewed record |
| REJECTED | Explicitly excluded with a recorded reason |

Use both a status and an evidence link. Never promote status based on intention or PR title.

## 2. Current evidence baseline

This baseline is intentionally conservative and reflects the repository records reviewed on 2026-12-16.

| Area | Current evidence | Status / boundary |
|---|---|---|
| Six-product / twelve-topic portfolio | Canonical product register, twelve-topic protocols and gap register exist | DOCUMENTED |
| Cross-product upgrade plan | Twelve-system master plan and P0–P7 roadmap exist | DOCUMENTED |
| Automatic ground-truth policy | Protocol documented; allowed sources include synthetic geometry, simulator state, physics, sensor measurements, deterministic rules and metadata; no human annotation or pseudo-labels | DOCUMENTED; per-topic generators/exporters require verification |
| C01 synthetic baseline | PR #134 reports nine local synthetic-fixture unit tests passed; no approved real C01 assets or real-data experiment reported | LIMITED TEST EVIDENCE; not a validated model |
| C01 counterfactual tests | Code merged in PR #142; PR record says tests were not executed | IMPLEMENTED; NOT YET VERIFIED by execution |
| Defensive runtime security | Code and tests merged in PR #147; PR record says synthetic tests were authored but not executed | IMPLEMENTED; NOT YET VERIFIED |
| Evidence ledger / passport | PR #148 is an open draft; in-memory design only, no durable storage or trusted signing/timestamping | PROPOSED / DRAFT; not operational evidence service |
| Automatic labeling / LoRA protocol | Protocol documentation merged in PR #145; no generated portfolio labels, trained adapters or LoRA runs established | DOCUMENTED |
| LoRaWAN | Communication-layer documentation merged in PR #146; no hardware/network installation or field test established | DOCUMENTED |
| Dataset discovery | Candidate registers and source reviews exist | DISCOVERY ONLY; candidates are not approved assets |
| Dataset rights approval / acquisition | No asset-level approval and actual downloaded training corpus established in the reviewed baseline | HOLD / NOT YET VERIFIED |
| Portfolio model training and checkpoints | No verified end-to-end training run and approved checkpoint evidence | NOT YET VERIFIED |
| Independent topic benchmarks | No complete, independently reviewed 12-topic benchmark evidence | NOT YET VERIFIED |
| Physical prototypes and field validation | No verified physical prototype or product-level field-validation evidence | NOT YET VERIFIED |
| Customer and commercial validation | No verified customer acceptance, sales, manufacturing readiness or unit economics | NOT YET VERIFIED |

Relevant records: [PR #134](https://github.com/Pui89/PUI89-Research/pull/134), [PR #142](https://github.com/Pui89/PUI89-Research/pull/142), [PR #145](https://github.com/Pui89/PUI89-Research/pull/145), [PR #146](https://github.com/Pui89/PUI89-Research/pull/146), [PR #147](https://github.com/Pui89/PUI89-Research/pull/147), [PR #148](https://github.com/Pui89/PUI89-Research/pull/148).

## 3. Master execution backlog

Initial status is set from available repository evidence, not from assumptions about work outside the repository. “Owner” means the accountable role, not an assigned person.

| ID | Priority | Work package / next action | Required exit evidence | Initial status | Owner |
|---|---:|---|---|---|---|
| GOV-01 | P0 | Maintain canonical six-product and twelve-topic identity; reconcile title register, including unrecovered NOMAD Paper 2 | Reviewed canonical links; no duplicate product/topic; missing title remains explicit | DOCUMENTED | Founder |
| GOV-02 | P0 | Establish one evidence index linking requirements, PRs, datasets, model versions, tests and decisions | Traceable index with immutable references and status history | PARTIAL — PR #148 is draft and in-memory only | Founder / Research |
| GOV-03 | P0 | Apply one status vocabulary across all repositories | Status and evidence links agree; no unsupported “complete” labels | DOCUMENTED; adoption audit pending | Repository maintainers |
| DATA-01 | P0 | Continue global source discovery for the 12 topics without assuming catalogue access grants rights | Candidate register with source URL, exact asset, topic fit and discovery date | DISCOVERY ONLY | Research |
| DATA-02 | P0 | Screen every exact asset for commercial AI-training/adaptation rights, privacy, provenance, origin/control and redistribution limits | Per-asset decision, licence/version, provenance, privacy review, SHA-256 and reviewer approval | HOLD until asset-level evidence passes | Data governance |
| DATA-03 | P0 | Acquire only approved assets using authorized free routes; quarantine and hash files | Download manifest, exact file hashes, archive scan, quarantine record and approval linkage | NOT YET VERIFIED | Data operations |
| GT-01 | P0 | Preserve automatic-ground-truth rules: no human annotation, no pseudo-labels, AI predictions are not GT, unsupported state = UNKNOWN | Versioned policy and per-topic source-of-truth declaration | DOCUMENTED | Research |
| GT-02 | P1 | Verify deterministic label generators and independent reference exporters topic by topic | Generator/exporter code, deterministic fixtures, disagreement checks and executed tests | PARTIAL / NOT YET VERIFIED portfolio-wide | Research engineering |
| MOD-01 | P1 | Build an approved model registry with version, licence, origin/control, hardware profile and intended task | Asset-level model approval records and reproducible model manifest | Candidate mapping documented; approval NOT YET VERIFIED | Model governance |
| MOD-02 | P1 | Verify local inference adapters on zero-cost permitted hardware | Reproducible inference logs, inputs/outputs, latency, RAM/CPU/GPU and failure records | NOT YET VERIFIED portfolio-wide | Core engineering |
| TRN-01 | P1 | Run training only after data/model rights and compute gates pass | Dataset hashes, code/config, seed, environment, resource log, checkpoint hash and training report | HOLD pending prerequisites | ML engineering |
| EVAL-01 | P1 | Complete C01 synthetic baseline and counterfactual evaluation | Executed test report, baselines, metrics, ablations, robustness results and limitations | LIMITED fixture evidence; full evaluation NOT YET VERIFIED | C01 research |
| EVAL-02 | P1 | Define and execute reproducible benchmark protocols for all 12 topics | Locked splits, task-specific GT, baselines, metrics, calibration, abstention, failure taxonomy and raw results | DOCUMENTED / execution NOT YET VERIFIED | Research |
| CORE-01 | P1 | Verify Observation, WorldState, ActionProposal and FailureReport contracts and adapters | Schema versions, compatibility tests, adapter conformance and failure cases | Architecture documented; end-to-end verification pending | Core engineering |
| CORE-02 | P1 | Measure model orchestration and resource efficiency | Per-task tokens, latency, memory, compute, storage, retries and success rate | NOT YET VERIFIED | Core engineering |
| SEC-01 | P1 | Execute defensive runtime tests and review the authorization boundaries | Actual test logs, negative tests, secret-redaction checks and independent review | Code merged; tests NOT YET VERIFIED | Security |
| SEC-02 | P1 | Complete product-specific threat models and privacy reviews | Threat model, attack surface, mitigations, data minimization and reviewed residual risks | Partial documentation; product review pending | Security / product |
| SYS-01 | P1 | Complete requirements and operating design domain for each product | Measurable requirements, exclusions, interfaces and requirement-to-test traceability | Mixed / verify each product record | Product engineering |
| SIM-01 | P2 | Define simulation and digital-twin use cases before building detailed twins | Calibrated parameters, simulator validation plan and clear simulation-to-reality limits | PROPOSED / NOT YET VERIFIED | Simulation engineering |
| SAFE-01 | P1 | Perform hazard analysis for each physical product and keep AI advisory boundaries | Hazard log, safety requirements, independent interlocks, safe-state and test protocol | NOT YET VERIFIED product-wide | Safety engineering |
| HW-01 | P2 | Establish sensor, compute, power, thermal, mechanical and BOM feasibility | Versioned hardware architecture, origin/control checks, free/available feasibility and measured budgets | NOT YET VERIFIED | Hardware engineering |
| PHYS-01 | P2 | Define staged bench and controlled field tests; do not imply a prototype exists | Approved test setup, risk review, calibrated instruments, logs, incident and acceptance reports | NOT YET VERIFIED | Product engineering |
| MFG-01 | P3 | Assess design for manufacture/assembly, repairability and supply chain | BOM, supplier due diligence, tolerances, service plan and cost assumptions | NOT YET VERIFIED | Manufacturing |
| REG-01 | P3 | Map applicable standards, regulations and certification routes per product and market | Product/market compliance matrix with authoritative sources and required evidence | NOT YET VERIFIED | Compliance |
| BIZ-01 | P3 | Validate user problems and intended use without claiming customers exist | Interview/research protocol, consent, anonymized findings and problem-evidence summary | NOT YET VERIFIED | Founder / product |
| BIZ-02 | P3 | Build preliminary unit economics and product cost model | BOM-based assumptions, operating costs, maintenance, price scenarios and sensitivity analysis | NOT YET VERIFIED | Founder / business |
| PUB-01 | P1 | Take C01 through a complete reproducible paper workflow before expanding parallel manuscripts | Literature gap, hypotheses, methods, executed results, statistics, limitations, reproducibility package and independent review | IN PROGRESS; submission readiness NOT YET VERIFIED | C01 research |

## 4. Product-level engineering gates

These gates apply to each of the six products. The detailed product-specific gaps remain in the [v1.0 gap register](PUI89_SIX_PRODUCT_GAP_AND_UPGRADE_REGISTER_V1.0.md).

| Product | Minimum engineering evidence before claiming product readiness |
|---|---|
| Coconut Harvest AI | Reach/workspace and stability analysis; fruit/bunch perception and localization benchmark; guarded cutting/handling design; human authorization; controlled orchard test |
| PUI89 Sentinel | Terrain/foothold and disturbance GT; locomotion/stability and recovery tests; actuator-health monitoring; emergency stop and supervised mission safety |
| AI HOME | Privacy threat model; identity-free presence/event protocol; local/offline behavior; false alarm/missed event tests; safe indoor navigation and user override |
| AI NOMAD | Wheel/terrain and traction tests; ramp/threshold and payload stability envelope; safe stop/follow behavior; battery and serviceability evidence |
| PUI89 AI Global SUV | Vehicle/system requirements; road/flood scenario benchmarks; warning calibration; automotive safety/cybersecurity analysis; no AI steering/throttle/brake authority |
| AI Step-Through Scooter | Wet-road/flood measurement protocol; warning lead-time and false-warning tests; powertrain/electrical/water-ingress safety; no AI steering/throttle/brake authority |

Do not set a product gate to TESTED or VALIDATED until the test has actually been executed and the evidence is linked.

## 5. Dependency order and stop rules

1. **Rights before acquisition/training:** unresolved commercial-use, AI-training/adaptation, privacy, provenance or origin/control means HOLD.
2. **Ground truth before model scoring:** define independent GT and UNKNOWN handling before evaluating predictions.
3. **Baseline before complexity:** run a simple reproducible baseline before ensembles, large models, LoRA or multi-sensor fusion.
4. **Simulation before hazardous physical trials:** simulation is a preparation tool, not proof of physical safety.
5. **Independent safety before actuation:** AI proposals never bypass product-specific engineered safety interlocks and human supervision.
6. **Evidence before publication claims:** no novelty, performance, Q1 suitability or field-readiness claim without results and review.
7. **Free-first execution:** no paid API, subscription, cloud GPU, purchase, Kaggle, unapproved Actions, merge or deployment.
8. **Technology origin/control:** exclude China-origin or China-controlled hardware, sensors, robots, compute, models/weights, software/platform dependencies and infrastructure under the PUI89 policy. Lawful media from any country, including China, may be considered only after exact-asset rights, privacy and provenance screening.

## 6. Immediate execution sequence

| Sequence | Action | Why first | Completion evidence |
|---|---|---|---|
| 1 | Reconcile open PRs and canonical documents; link every active proposal to a backlog ID | Prevent duplicate work and conflicting status | PR-to-ID map |
| 2 | Verify the existing offline synthetic and security test commands locally, without Actions | Obtain real execution evidence at zero cost | Captured command, environment, exit code and test report |
| 3 | Finish C01 deterministic synthetic benchmark and report | One complete research vertical slice is more valuable than 12 unexecuted plans | Reproducible benchmark package |
| 4 | Verify the per-topic data rights and ground-truth gates | Prevent unusable data or invalid evaluation | Asset-level PASS/HOLD register and GT matrix |
| 5 | Run one approved local inference/training experiment only when prerequisites pass | Establish actual compute feasibility | Resource and model evidence |
| 6 | Add product requirements and safety traceability | Connect research to real engineering | Six product requirement-to-test matrices |

## 7. Change-control template

For every new work item, record:

- **ID / product / topic:**
- **Problem and intended outcome:**
- **Priority and dependency:**
- **Owner role:**
- **Current status:**
- **Implementation location / PR / commit:**
- **Test command and actual result:**
- **Evidence artifact / hash:**
- **Rights, privacy, origin/control and cost checks:**
- **Known failures and limitations:**
- **Next action and exit condition:**
- **Reviewer and review date:**

## 8. Governance

- Keep exactly six products and twelve research-topic slots. Shared AI Core remains infrastructure, not product #7.
- Keep the no-human-annotation/no-pseudo-label ground-truth policy.
- Preserve UNKNOWN/ABSTAIN where independent ground truth is unavailable.
- Keep synthetic and physical ground truth separate.
- No default-branch changes, merges, deployments, purchases, paid services or unnecessary GitHub Actions without explicit approval.
- Use feature branches and reviewable PRs. This tracker itself is documentation only.
- A PR opened or file committed means DOCUMENTED/IMPLEMENTED only as appropriate; it does not prove tests, training, validation or certification.

**Current decision:** execute the zero-cost verification and C01 vertical slice first. Keep downstream real-data training and physical validation on HOLD until their evidence gates pass.
