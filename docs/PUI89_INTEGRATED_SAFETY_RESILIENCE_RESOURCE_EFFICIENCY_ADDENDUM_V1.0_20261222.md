# PUI89 Integrated Safety, Resilience & Resource-Efficiency Engineering Addendum

**Version:** 1.0  
**Date:** 2026-12-22  
**Status:** DOCUMENTED / PROPOSED — founder review and product-specific engineering approval required  
**Scope:** Six active products, twelve canonical research topics and Shared AI Core interfaces  
**Authority:** This addendum integrates existing governance, cybersecurity and PIRB documents. It does not replace product risk assessments, regulatory analysis, safety engineering, or independent verification.

> **Evidence rule:** This document specifies requirements. It does not establish that any control is implemented, tested, safe, certified, energy-efficient or product-ready. Missing evidence is NOT YET VERIFIED.

## 1. Objective

Design every PUI89 system to be safe, secure, reliable, resource-efficient, repairable and understandable—not merely capable. Reduce unnecessary software, compute, hardware, energy, mass, heat, data collection and maintenance burden while preserving required safety margins and user control.

Apply the principle:

**Prevent hazards → detect abnormal conditions → contain impact → enter a defined safe/degraded state → recover only after checks.**

A lower-cost, lighter or lower-power design is unacceptable if it weakens safety, reliability, accessibility, privacy or required performance.

## 2. Twelve engineering quality dimensions

| Dimension | Mandatory design question | Minimum evidence expected |
|---|---|---|
| 1. Safety | What can injure people, damage property or create an unsafe state? | Hazard analysis, independent protection, safe-state definition, fault tests |
| 2. Cybersecurity | Can an attacker or faulty component alter data, models, commands or updates? | Threat model, trust boundaries, identity/access controls, integrity and recovery tests |
| 3. Reliability | How does the system behave under faults, drift, missing data and long operation? | Fault injection, repeatability, availability/MTBF assumptions, failure logs |
| 4. Efficiency | What resources are consumed per useful task? | Measured latency, memory, compute, Wh/task, idle power and thermal output |
| 5. Durability | What degrades under vibration, impact, dust, water, heat, corrosion and cycles? | Materials rationale and product-specific environmental/cycle tests |
| 6. Maintainability | Can faults be diagnosed, repaired and safely returned to service? | Modular design, diagnostics, service procedure, spare/replaceable-part plan |
| 7. Privacy | What personal or location data is truly necessary? | Data-flow map, minimisation, local-processing rationale, retention/deletion controls |
| 8. Resilience | What remains functional after sensor, power, network or compute loss? | Degraded-mode matrix, fallback and recovery tests |
| 9. Sustainability | Can mass, material, energy, waste and end-of-life impact be reduced? | Material/BOM accounting, repairability, battery and end-of-life plan |
| 10. Interoperability | Are interfaces documented and safely bounded? | Versioned interface contracts, units/frames/time semantics, compatibility tests |
| 11. Usability | Can people understand status, uncertainty, alerts and manual override? | Human-factors review, alert comprehension, accessibility and misuse tests |
| 12. Affordability | Is the lifecycle cost transparent without hiding safety costs? | Dated BOM evidence, operating/maintenance assumptions, cost uncertainty |

No single weighted score may conceal a critical safety, security or privacy failure. Report dimensions separately; mark NOT TESTED where evidence is absent.

## 3. Safety architecture — mandatory boundary

1. AI perception, VLM/LLM reasoning and predictive models are advisory or bounded estimation components unless a separate safety case establishes otherwise.
2. Safety limits, emergency stops, interlocks, battery protection and critical shutdown paths must not depend solely on a learned model, cloud service, phone, internet connection or remote operator.
3. Define safe state per hazard. Immediate power removal is not universally safe; a controlled stop, hold, brake, isolation or evacuation may be required.
4. Detect stale, missing, conflicting, implausible, out-of-range and uncalibrated inputs. Propagate uncertainty and use UNKNOWN/ABSTAIN when evidence is insufficient.
5. Define explicit operating design domain (ODD), excluded conditions, human authority, manual override and restart preconditions.
6. Test single faults, common-cause faults, power loss, communication loss, clock drift, sensor dropout, stuck outputs, corrupted configuration and interrupted updates.
7. Never let a research model directly actuate safety-critical motion. Any future actuation requires a separate product-level architecture, hazard analysis, independent safeguards and approval.

### Required operating states

| State | Meaning | Required behaviour |
|---|---|---|
| NORMAL | All required checks pass within the declared ODD | Operate only within approved bounds |
| DEGRADED | A non-critical component is unavailable or uncertain | Reduce capability; clearly disclose lost functions |
| SAFE | A hazard threshold, critical fault or safety uncertainty is reached | Execute the product-specific safe response; inhibit unsafe actions |
| RECOVERY | Fault has been addressed but restart checks remain | Verify integrity, sensors, interlocks and operator authorisation before NORMAL |

State transitions must be deterministic where they protect safety, logged without exposing secrets, and tested under fault injection.

## 4. Resource-efficiency engineering

Optimise the complete system, not model size alone.

### 4.1 Software and AI
- Prefer one reusable, versioned implementation over duplicated product-specific dependencies when interfaces and safety boundaries genuinely match.
- Remove unused packages, services, background processes, telemetry and data fields.
- Benchmark classical, rule-based and small-model baselines before adopting a larger model.
- Evaluate quantisation, distillation, pruning, sparse execution, early exit, adaptive frame rate and event-triggered inference.
- Use CPU-first and local/offline execution where adequate; accelerator use requires measured benefit and approved hardware.
- Separate safety-critical deterministic functions from best-effort AI workloads and resource scheduling.
- Pin versions, generate an SBOM, scan dependencies and retain reproducible build instructions.

### 4.2 Compute, energy and thermal
Measure, on the exact target hardware:
- cold-start and steady-state latency (median and tail percentiles);
- peak and steady RAM/VRAM/storage;
- CPU/NPU/GPU utilisation and duty cycle;
- idle, standby, peak and per-task energy (Wh/task);
- battery runtime under a declared workload;
- component and enclosure temperatures, throttling and thermal recovery.

Use workload scheduling, sleep states, adaptive sensor sampling and compute scaling only where response-time and safety requirements remain satisfied. Energy harvesting is supplemental until measured energy proves otherwise; never assume it can power propulsion or compute.

### 4.3 Mechanical and electrical
- Reduce unnecessary mass, moving inertia, cable length, part count and structural complexity.
- Consolidate sensors only after demonstrating that shared sensing preserves coverage, fault independence and privacy.
- Prefer modular replaceable assemblies, standard fasteners and accessible service points.
- Check strength, fatigue, vibration, impact, ingress, thermal dissipation, braking/holding and stability before reducing material or actuator margins.
- Do not select materials, batteries, motors, sensors or suppliers without exact part identity and origin/control evidence under PUI89 policy.

## 5. Six-product application requirements

| Product | Safety and resilience priorities | Resource-efficiency priorities |
|---|---|---|
| Coconut Harvest AI | Exclusion zones; falling-object and pinch/cut hazards; base stability; independent stop/hold; sensor uncertainty must not authorise cutting or arm motion | Lightweight structure only after load/fatigue analysis; reduce arm inertia; task-based perception; minimise idle actuation and compute |
| PUI89 Sentinel | Fall/rollover, foot/joint pinch, edge/step, traction, heat/water/dust and communication-loss response; independent locomotion limits and stop | Gait/trajectory energy per distance; payload and mass budget; event-driven sensing; duty-cycle unused sensors and compute |
| AI HOME | Collision/entrapment, stairs/edges, child/pet interaction, electrical/fire hazards; privacy-first operation; no cloud-only critical alert path | Local low-power inference; event-triggered sensing; sensor consolidation only after coverage/fault analysis; low standby draw |
| AI NOMAD | Tip-over, wheel jam/slip, slope movement, pedestrian contact, handle pinch/strength, battery/thermal protection and manual recovery | Lightweight durable shell; wheel/drive efficiency; low-power event sensing; modular wheel, battery and controller service |
| AI Global SUV | Driver remains in control; advisory-only AI; no unvalidated actuator path; sensor faults, driver distraction, thermal/electrical and cybersecurity hazards | Measure Wh/km and auxiliary power; reduce compute/ECU duplication; schedule inference; evaluate thermal and mass trade-offs |
| AI Step-Through Scooter | Rider control retained; braking/traction/stability, water ingress, battery/thermal faults and distraction; AI warning cannot command unsafe actuation | Measure Wh/km and assist energy; reduce mass/rolling resistance; low-power warning pipeline; evaluate regenerative recovery only if net benefit is measured |

All values and thresholds must be product- and configuration-specific. Do not copy targets between products without engineering justification.

## 6. Twelve-topic research integration

Apply these requirements to each of the twelve canonical topics without changing topic IDs, titles, ownership or scope:

- Add resource metrics appropriate to the method: model/storage size, peak memory, CPU time, inference latency, energy/task and thermal behaviour.
- Add at least one relevant fault or uncertainty scenario: sensor dropout, noise, drift, delay, calibration error, out-of-distribution input, conflicting modalities or resource exhaustion.
- Include a deterministic safe abstention/UNKNOWN outcome where target evidence is insufficient.
- Compare a resource-light baseline against the proposed method at equivalent evaluation conditions.
- Record whether each result is synthetic, simulated or physically measured. Synthetic fault tolerance is not field reliability.
- Do not claim safety performance from perception accuracy, model confidence or a synthetic benchmark alone.

Use the canonical topic registry and existing PIRB 12-topic mapping as the source of topic identity. This addendum does not introduce a thirteenth topic or duplicate the existing cybersecurity matrix.

## 7. Minimum verification matrix

| Test family | Minimum test design | Required record |
|---|---|---|
| Safety-state transition | Inject defined faults and verify NORMAL → DEGRADED/SAFE behaviour | Fault, trigger, transition time, output, recovery preconditions |
| Sensor integrity | Missing, stale, replayed, noisy, biased and conflicting measurements | Detection/abstention rate, false alarms, failure cases |
| Compute exhaustion | CPU/memory/storage pressure and process restart | Resource ceiling, latency, graceful degradation, recovery |
| Power/thermal | Low battery, power interruption, thermal load and restart | Wh/task, temperature, shutdown/derating, restart checks |
| Cyber integrity | Tampered model/configuration, unsigned update, revoked identity | Detection, isolation, audit evidence, known-good restoration |
| Privacy | Unnecessary collection, retention expiry, unauthorised access | Data inventory, minimisation and deletion evidence |
| Durability | Product-specific vibration, impact, ingress and cycle exposure | Exact specimen/configuration, method, measurements, failures |
| Maintainability | Replace a module and restore a known-good configuration | Repair time, tools, calibration and post-service checks |
| Efficiency | Compare baseline and optimised version on identical workload | Exact hardware, workload, repetitions, distributions and trade-offs |
| Reproducibility | Re-run with pinned versions, seeds and manifests | Hashes, environment, command, logs and result comparison |

Thresholds, sample sizes and statistical methods must be pre-registered per topic/product before locked evaluation. Do not invent universal pass thresholds.

## 8. Required evidence record

Every claim must link to:
- requirement ID and revision;
- product/topic and exact hardware/software/model/configuration;
- ODD, scenario, assumptions and excluded cases;
- dataset/source rights, provenance and SHA-256 where applicable;
- test protocol, seeds, instruments and environment;
- raw outputs, logs, failures, uncertainty and statistical summary;
- resource measurements and safety-state behaviour;
- reviewer, decision, residual risk and retest linkage.

Use the existing maturity vocabulary: PROPOSED → DISCOVERED → SCREENED → APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. Documentation alone is DOCUMENTED, not IMPLEMENTED. No execution record means NOT TESTED.

## 9. Zero-cost implementation sequence

1. **DOCUMENT:** link this addendum to the existing PIRB, cybersecurity, engineering-governance and product PRS documents.
2. **AUDIT:** inspect current code/configuration and map existing controls; do not assume a control exists because a document describes it.
3. **SPECIFY:** define ODD, hazards, safe/degraded states, measurable resource budgets and acceptance thresholds for each selected work package.
4. **IMPLEMENT:** prioritise dependency-free checks, deterministic state handling, structured logs, input validation and local CPU benchmarks.
5. **TEST:** run local unit/fault/resource tests only on available approved infrastructure; preserve exact outputs.
6. **REVIEW:** assess residual risks and evidence independently before any physical test or product integration.

No paid API, cloud/GPU, subscription, purchase, external deployment, GitHub Actions run or physical operation is authorised by this document.

## 10. Release gate

A topic or product work package remains **CONDITIONAL / HOLD** if any applicable critical hazard lacks an independent safeguard, privacy or data rights are unresolved, dependencies/origin are unclear, resource limits are unmeasured, fault recovery is untested, or evidence is not reproducible.

Passing this document's research/software checks does not establish product safety, regulatory compliance, certification, manufacturing readiness or Q1 publication readiness.

## 11. Related PUI89 authorities

- [Six-Product Engineering Governance](../PUI89_SIX_PRODUCT_ENGINEERING_GOVERNANCE_V1.0.md)
- [Master Engineering Baseline](../PUI89_MASTER_ENGINEERING_BASELINE_V1.0.md)
- [Cybersecurity Coverage Matrix — 6 × 12](./PUI89_CYBERSECURITY_COVERAGE_MATRIX_6X12_20261220.md)
- [Physical Intelligence Reliability Benchmark (PIRB)](../q1-publication/PIRB_MASTER_SPECIFICATION.md)
- [PIRB Failure, Recovery and Abstention](../q1-publication/PIRB_FAILURE_AND_ABSTENTION.md)
- [Canonical 12-Topic Registry](../q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)
- [Six-Product Environmental, Material & Safety Qualification Framework](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/standards/PUI89_SIX_PRODUCT_ENVIRONMENTAL_MATERIAL_SAFETY_QUALIFICATION_V1.0.md)
