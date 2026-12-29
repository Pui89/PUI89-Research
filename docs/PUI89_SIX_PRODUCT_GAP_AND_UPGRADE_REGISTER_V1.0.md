# PUI89 Six-Product Gap & Upgrade Register v1.0

**Programme:** Six products × twelve research-topic slots × one Shared AI Core  
**Status:** Proposed / specified planning register. It is not evidence of implementation, validation, funding, manufacturing or customer acceptance.  
**Governance:** Founder-led review; feature branches and Draft PRs; no default-branch edits, merge, deployment, paid services, purchases or unnecessary Actions without explicit approval.

## 1. Executive decision

Preserve the six-product portfolio and twelve research-topic allocation. Do not create a seventh product or additional research slots to accommodate platform capabilities. Build reusable foundations once, then specialize by product. The principal bottlenecks are evidence quality, rights-cleared data, research reproducibility, product acceptance criteria, physical test readiness and traceability between research outputs and product requirements.

## 2. Existing work inventory — avoid duplication

The following work already exists as open Draft PR proposals in PUI89-Shared-AI-Core or PUI89-Research at the time this register was prepared:
- [Six-product full AI capability map — PR #225](https://github.com/Pui89/PUI89-Shared-AI-Core/pull/225): proposed product capability envelope.
- [Unified 12-system architecture — PR #233](https://github.com/Pui89/PUI89-Shared-AI-Core/pull/233): shared system layers and contracts.
- [Six-product / twelve-topic annotation framework — PR #261](https://github.com/Pui89/PUI89-Shared-AI-Core/pull/261): task ontology, annotation QA and leakage-aware splits.
- [Multi-embodiment architecture — PR #266](https://github.com/Pui89/PUI89-Shared-AI-Core/pull/266): common architecture across Sentinel, AI HOME and NOMAD.
- [Six-product × twelve-topic master plan — PR #25](https://github.com/Pui89/PUI89-Research/pull/25): portfolio and research mapping.

These are proposals under review, not proof that the capabilities are implemented. This register integrates gaps and execution priorities; it does not recreate those systems or silently merge their PRs.

## 3. Six-product gap matrix

| Product | Core outcome to prove | Highest-priority missing evidence / specification | Product-specific boundary |
|---|---|---|---|
| Coconut Harvest AI | Reliable fruit/bunch assessment and human-reviewed harvest planning | Expert maturity guide; rights-cleared orchard dataset; fruit-to-bunch labels; calibrated 3D ground truth; counting/occlusion benchmark; crane workspace and guarded test protocol | Ground-based crane-like arm; no climbing; no colour-only decisions; human harvest authorization |
| Sentinel | Stable, supervised all-terrain inspection | Terrain/foothold taxonomy; disturbance and slip ground truth; repeatable gait/stability metrics; fall/recovery test protocol; actuator health evidence | Four-legged inspection robot; human-supervised; no narcotics/X-ray/enforcement scope |
| AI HOME | Privacy-preserving indoor awareness and assistance | Indoor environment test matrix; anonymous human-presence protocol; privacy threat model; hazard-event definitions; safe navigation acceptance tests | Condo common areas initially; no face ID, resident scoring, enforcement or remote camera activation |
| AI NOMAD | Dependable compact four-wheel mobility and assistance | Wheel/terrain taxonomy; slip/traction measurement; ramp/threshold test fixtures; payload/stability envelope; follow-distance and safe-stop acceptance tests | Upright vertical form, four small integrated wheels; not a quadruped or bulky luggage |
| AI Global SUV | Evidence-grounded predictive road-risk advisory | Road/flood scenario taxonomy; calibrated sensor/vehicle-state data; warning lead-time and false-warning metrics; climate/water-ingress validation plan; service diagnostics requirements | Five-seat luxury SUV concept; Full HEV; AI advisory only, no steering/throttle/brake command |
| AI Step-Through Scooter | Useful rider warnings for wet-road/flood conditions | Rider-view dataset; water-depth calibration protocol; wet-surface risk ground truth; false-warning and warning lead-time metrics; water-ingress/corrosion test plan | Petrol-primary Mild Hybrid; AI advisory only; 20 cm water target is not a crossing recommendation or verified capability |

All entries describe gaps to close, not confirmed absence of every artifact in every product repository. Verify repository evidence before changing a maturity status.

## 4. Twelve research-topic quality contracts

Keep the two-topic allocation per product. Preserve official/recovered title wording in the canonical title register; do not invent or replace titles to make this table look complete. In particular, AI NOMAD Paper 2 remains **NOT RECOVERED** until its original source is found.

| Topic ID | Product | Research-quality contract |
|---|---|---|
| C01 | Coconut Harvest AI | Four-stage maturity labels require expert adjudication, multi-cue evidence and unseen-orchard evaluation |
| C02 | Coconut Harvest AI | Fruit/bunch detection, counting, composition and 3D localisation require visibility-aware labels and calibrated ground truth |
| S01 | Sentinel | Open-set anomaly/inspection claims require defined anomaly taxonomy, open-set protocol and field-relevant false-alarm analysis |
| S02 | Sentinel | Outdoor multimodal perception requires cross-site/weather generalization, sensor-health and uncertainty evaluation |
| H01 | AI HOME | Privacy-aware indoor perception requires identity-free labels, privacy threat analysis and bystander protection |
| H02 | AI HOME | Edge intelligence requires measured latency, memory, power and graceful degradation on approved local hardware |
| N01 | AI NOMAD | Human-aware navigation requires safe-distance, obstacle, ramp and threshold scenarios with repeatable mobility metrics |
| N02 | AI NOMAD | Topic direction only until title recovery: wheel–terrain interaction and predictive mobility under payload/terrain uncertainty; no official title invented |
| V01 | Global SUV | Temporal road-hazard modelling requires sequence-level leakage control, calibrated risk and warning lead-time evaluation |
| V02 | Global SUV | ECHO-Safe requires a formal definition of self-challenge, evidence contradiction tests, ablations and bounded advisory outputs |
| M01 | Scooter | Flood/water-depth perception requires calibrated depth ground truth, uncertainty bounds and wet-road/flood scenario coverage |
| M02 | Scooter | Action-conditioned world models require validated vehicle dynamics, prediction horizons and offline replay before any physical integration |

Every paper must independently establish a literature gap, a falsifiable research question, a method contribution, rights-cleared data, strong baselines, ablations, statistical analysis, limitations and a reproducibility package. Q1 publication is an ambition, never a guarantee.

## 5. Five platform-wide engineering advantages

1. **Perception intelligence:** sensor integrity, detection, segmentation, classification and spatial understanding.
2. **World modelling:** evidence-grounded, time-stamped state with provenance and unknown-state handling.
3. **Predictive intelligence:** future-state and hazard prediction with calibrated uncertainty.
4. **Physical intelligence:** product-specific planning interfaces and machine integration behind independent safety systems.
5. **Verification intelligence:** rights, evaluation, fault reporting, traceability and staged evidence maturity.

These are strategic capability groups, not five new products or a replacement for the twelve shared engineering systems.

## 6. Cross-product foundations still to standardize

| Foundation | Minimum deliverable | Acceptance evidence |
|---|---|---|
| Dataset & rights registry | Asset-level source, exact licence/version, commercial-use decision, origin/control, privacy, consent, SHA-256 and HOLD/PASS reason | Auditable records; no unresolved asset enters training |
| Annotation governance | Versioned ontology, annotator guide, dual review/adjudication, QA sampling and disagreement log | Inter-annotator agreement and adjudication report |
| Evaluation benchmark | Locked group splits, baselines, metrics, uncertainty, failure taxonomy and reproducible commands | Repeated run with environment/configuration and raw results |
| Shared AI contracts | Versioned Observation, WorldState, ActionProposal and FailureReport schemas; compatibility tests | Schema and contract tests; adapter conformance evidence |
| Safety and cybersecurity | Hazard analysis, threat model, permissions, safe-hold, privacy and update controls | Independent review and recorded test evidence |
| Edge/hardware profile | Per-product sensor map, CPU/GPU/NPU/MCU allocation, latency/memory/power/thermal budgets | Measurements on approved target hardware |
| Product acceptance | User tasks, operating design domain, measurable requirements, serviceability and maintenance tests | Requirement-to-test traceability matrix |
| Physical validation | Bench, simulation, controlled field trial and incident protocol | Separate, signed evidence for each test level |

## 7. Add / improve / delete / reduce decisions

### ADD
- Requirement-to-evidence traceability for every product capability.
- A single dataset and model/resource rights registry.
- Common benchmark report format and failure taxonomy.
- Hardware/compute budgets and serviceability acceptance criteria per product.
- Research-to-product transfer gate: a paper result is not a product feature until separately integrated and verified.

### IMPROVE
- Make all metrics task-specific and define ground truth before training.
- Add cross-site, cross-session and environmental generalization tests.
- Report calibration, coverage, abstention and failure severity—not accuracy alone.
- Separate simulation, bench testing, controlled field testing and product validation.
- Add reproducibility records: source revision, dataset version/hash, code/configuration, hardware, environment and run artifacts.

### DELETE from active scope
- Unsupported claims of autonomy, safety, reliability, accuracy, certification or customer validation.
- Colour-only maturity decisions and exact-count claims when fruits are occluded.
- Direct AI-to-actuator authority for advisory products.
- Duplicate model candidates, dashboards or agents with no measurable acceptance value.
- Any resource with unclear, non-commercial, research-only or personal-use rights; any resource failing origin/control policy.

### REDUCE / DEFER
- Defer multi-camera fusion until single-camera baseline and a measurable need are established.
- Defer full orchard/vehicle digital twins until calibrated data and a defined verification use case exist.
- Defer online learning and self-modifying models; use controlled offline updates with regression gates.
- Defer large model ensembles until simpler baselines are benchmarked.
- Keep one central evidence dashboard and one canonical registry rather than parallel trackers.
- Do not expand the six products or twelve research slots to accommodate platform ideas.

## 8. Long-term opportunities — conditional, not current product claims

- **PUI89 PPU (Proprietary Processing Unit):** retain as a long-term architecture ambition covering processing architecture, AI compute scheduling, software/algorithms and hardware integration. Start with a software-defined reference architecture and measurable workload profiles. No custom silicon, chip design, fabrication or ownership claim is implied.
- **Evidence-driven digital twins:** consider only after sensor calibration, asset identity and physical ground truth exist.
- **Multi-sensor physical intelligence:** add sensors only when ablation shows measurable value over simpler sensing.
- **Verification intelligence:** develop reusable offline tools for schema checks, dataset provenance, benchmark reports and regression evidence.
- **Lifetime serviceability:** define modular diagnostics, parts traceability, repair procedures and maintenance intervals as product requirements.

These opportunities are not new products and must pass cost, origin, licensing, safety and value reviews before implementation.

## 9. Prioritized execution roadmap

| Priority | Work package | Exit condition |
|---|---|---|
| P0 | Reconcile canonical six-product registry, twelve-topic title register and open PR inventory | One reviewed source of truth; title gaps explicitly retained |
| P1 | Product requirements and operating design domains | Each product has measurable requirements, exclusions and acceptance criteria |
| P2 | Dataset rights/provenance and annotation quality | Asset-level PASS, expert labels and leakage-safe splits |
| P3 | Research baselines and benchmark protocols | Reproducible baseline and locked evaluation plan for each topic |
| P4 | Shared contracts and product adapters | Versioned schemas and contract tests; no safety bypass |
| P5 | Edge/hardware budgets and simulation plans | Feasibility measured or explicitly marked not yet measured |
| P6 | Bench and controlled physical tests | Approved test setup, risk review, recorded outcomes and failures |
| P7 | Product validation and user evidence | Product-specific evidence supports stated intended use |

Do not start a downstream package while its prerequisites are HOLD. Work can proceed in parallel only when dependencies, costs and approvals are independent.

## 10. Programme governance and status

- Keep exactly six products and twelve research-topic slots.
- Shared AI Core is infrastructure, not a seventh product.
- Preserve the missing AI NOMAD Paper 2 title as a source-retrieval task.
- Commercial-use-only, non-China-origin/control, zero-cost-first and no-Kaggle requirements remain mandatory.
- No paid APIs, subscriptions, cloud GPUs, purchases, deployment or unnecessary Actions without explicit approval.
- Feature branches and Draft PRs only; no main edits or merge without approval.
- Use Proposed / Specified / Implemented / Tested / Validated and DOCUMENTED / IMPLEMENTED / TESTED / NOT YET VERIFIED accurately.
- A document or open PR is not implementation evidence. A simulation is not physical validation.

**Next decision:** review this register and approve P0/P1 scope before implementation work expands.
