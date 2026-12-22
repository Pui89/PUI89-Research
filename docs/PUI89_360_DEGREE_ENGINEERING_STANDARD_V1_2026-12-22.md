# PUI89 360° Engineering
## Build Smart. Build Safe. Build Efficient. Build to Last.

**Version:** 1.0  
**Date:** 2026-12-22  
**Applies to:** All six PUI89 product programmes and all twelve canonical research topics  
**Lifecycle:** Research → Design → Simulation → Prototype → Testing → Manufacturing → Maintenance → End of Life  
**Status:** PROPOSED / DOCUMENTED. This is an engineering governance specification. It does not certify a product, establish code adoption, prove a prototype exists, or claim any engineering test has passed.

## 1. Purpose and governing rule

PUI89 360° Engineering is the common product-lifecycle engineering framework for the six existing PUI89 products. It supplements the canonical product and research registries; it does not add a product, create a thirteenth research topic, change topic ownership, or replace product-specific hazard analysis.

**Quality and performance shall not be traded away for speed, low cost, lower energy, smaller hardware or easier manufacturing.** Optimization is accepted only when the required product capability is preserved or improved and all safety, security, privacy, reliability and durability constraints remain satisfied.

### 1.1 Non-regression contract

For every proposed optimization, compare the candidate against a named, versioned reference design or strongest fair baseline under matched operating conditions.

- Preserve every mandatory functional requirement and safety constraint.
- **Primary task-quality endpoints have a ZERO-REGRESSION acceptance rule.** Orient each metric so higher is better; the candidate must meet or exceed the reference. Use a prespecified one-sided confidence interval to rule out degradation. If available evidence cannot demonstrate non-regression, the change is HOLD—not accepted. No positive regression margin is allowed for primary task quality.
- For secondary engineering metrics, define practical thresholds before testing; never choose them after seeing results. A statistically non-significant difference is not proof of equivalence.
- For safety-critical, cybersecurity, privacy and reliability controls, no compensating trade is allowed. A gain in speed, accuracy, cost or energy cannot offset a failed hard gate.
- Where a metric is stochastic, require confidence intervals and worst-case/critical-stratum analysis; a non-significant difference is not proof of equivalence.
- Optimization claims require matched workload, environmental conditions, hardware, software, calibration, data and test protocol. Report both absolute values and normalized values.
- If a candidate cannot demonstrate non-regression, retain the safer/better-performing reference design or HOLD the change.
- A deliberate change to an approved requirement requires documented rationale, hazard/security/privacy impact analysis and explicit Founder approval. It is not a silent relaxation.

**Performance envelope:** accuracy/quality, latency, throughput, memory, energy, thermal headroom, fault recovery, uptime, environmental tolerance and service life are measured together. There is no single scalar score that can hide a safety or quality failure.

## 2. Eight lifecycle stages and mandatory outputs

| Stage | Required engineering work | Minimum controlled outputs / exit evidence |
|---|---|---|
| **1. Research** | User need, use context, operating envelope, state of the art, legal/regulatory scan, hazard and threat discovery, maintainability and lifecycle constraints. | Requirements baseline; assumptions/unknowns; research evidence; initial hazard log, threat model, privacy assessment, lifecycle/resource hypotheses. |
| **2. Design** | System architecture, mechanical/electrical/software/AI boundaries, interfaces, safety architecture, security/privacy architecture, failure containment, service access and material choices. | Versioned requirements-to-design traceability; interface contracts; FMEA/FMECA or equivalent; threat model; privacy data-flow map; preliminary BOM and service strategy. |
| **3. Simulation** | Physics/geometry/thermal/electrical/controls simulation, synthetic scenarios, fault injection, adversarial and OOD testing, energy and lifecycle sensitivity. | Versioned model and parameter provenance; deterministic GT; verification report; uncertainty and validity envelope; known model limitations. Simulation is not physical validation. |
| **4. Prototype** | Safe, bounded, instrumented prototype architecture; modular interfaces; protected power/actuation; secure boot/update path where applicable; observability and logging. | Prototype configuration and BOM; interface and wiring records; risk controls; build record; safe operating procedure; prototype inspection. A concept drawing is not a prototype. |
| **5. Testing** | Verification, validation, stress, endurance, environmental, fault-injection, abuse/misuse, cybersecurity, privacy, repair and regression tests. | Test plan; calibrated instrumentation; raw data; revision/hash; pass/fail criteria; deviations; failure reports; independent review where risk warrants. |
| **6. Manufacturing** | Design for manufacture/assembly/test/service; supplier and component qualification; process capability; incoming inspection; configuration and change control. | Controlled drawings/BOM; approved supplier/material list; critical-to-quality characteristics; process controls; acceptance test; traceability and nonconformance handling. No manufacturing readiness claim before evidence. |
| **7. Maintenance** | Diagnostics, condition monitoring, safe updates, spare parts, repair instructions, calibration, battery/service safety and field failure feedback. | Maintenance intervals justified by evidence; service manuals; repair/replacement procedures; update rollback; spare-part policy; field incident and reliability records. |
| **8. End of Life** | Safe decommissioning, data wipe, battery/material handling, disassembly, reuse/remanufacture/recycling and disposal. | Data sanitization evidence; disassembly and material map; battery/e-waste handling route; recovery/recycling record; end-of-life user instructions. |

Stage progression is evidence-based. A later stage does not retroactively prove an earlier stage passed.

## 3. Ten engineering assurance pillars

The Founder priority order is preserved.

### P0 — Safety-by-Design (critical)
- Eliminate hazards by inherently safer design before relying on warnings or user behaviour.
- Define intended use, foreseeable misuse, operating limits, safe states, emergency stop/disable, interlocks, energy isolation and recovery.
- Maintain hazard log with severity, exposure, controllability, risk controls, residual risk, owner and verification evidence.
- Separate AI perception/planning from independent deterministic safety limits and final protective action where risk analysis requires it.
- Define safe response to UNKNOWN, stale data, conflicting sensors, actuator faults, communication loss, brownout, thermal limit and watchdog timeout.
- Verify the complete safety chain sensor → logic → communication → actuator, including common-cause and dependent failures.
- Do not claim safety certification or a Performance Level/SIL without application-specific assessment and qualified validation.

### P0 — Cybersecurity-by-Design (critical)
- Threat-model device, firmware, boot chain, update path, app, cloud/edge interfaces, wireless links, diagnostics, manufacturing and service access.
- Secure boot and signed updates where supported; unique device credentials; least privilege; authenticated interfaces; encryption in transit/at rest where applicable; key rotation and revocation.
- Maintain SBOM, dependency/version inventory, vulnerability response, patch support window, secure defaults and rollback/recovery.
- Test spoofing, replay, tampering, privilege escalation, insecure debug ports, supply-chain compromise, denial of service and malicious update paths.
- Never let a cybersecurity failure silently disable a safety function; define safe degraded operation.

### P1 — Resource & Energy Efficiency
- Measure energy per completed task, average/peak power, idle power, inference joules, compute utilization, memory, thermal dissipation and battery/runtime under representative workloads.
- Optimize algorithm, sensor duty cycle, compute placement, communication, power states and mechanical losses only after baseline and non-regression checks.
- Include energy and thermal limits in planning; do not disable safety monitoring or required sensing to save energy.
- Report efficiency with task quality and operating conditions, not as an isolated percentage.

### P1 — Fault Tolerance
- Enumerate sensor, actuator, compute, power, storage, network, clock, calibration and software faults.
- Use diagnostics, plausibility checks, redundancy/diversity where justified, graceful degradation, bounded fallback and recovery.
- Define single-fault and relevant multiple-fault scenarios, detection coverage, latency, false alarms, missed faults and recovery time.
- Fail safe or fail operational only as justified by hazard analysis; never assume redundancy is independent without common-cause analysis.

### P1 — Reliability & Durability
- Define mission profile, duty cycle, load spectrum, environmental envelope and target service life before testing.
- Test thermal cycling, vibration, shock, ingress, corrosion, dust, moisture, fatigue, wear, connectors, seals, battery aging and software endurance as applicable.
- Track failure rate, MTBF/MTTR where meaningful, availability, drift, calibration retention and degradation trends.
- Do not infer service life from short demonstrations or simulated cycles alone.

### P1 — Privacy
- Minimize collection; prefer local processing and transient features; avoid identity/biometric data unless essential, lawful and explicitly approved.
- Specify purpose, legal basis, data categories, retention, access, deletion, encryption, export and incident response.
- Test re-identification, linkability, inference leakage, unauthorized observation and privacy-preserving fallback.
- Privacy controls must be tested as product behaviour, not just described in a policy.

### P2 — Modular Repairability
- Replace high-wear/high-failure modules without destroying the product; standardize fasteners/connectors/interfaces where practical.
- Provide diagnostic isolation, replaceable batteries/sensors/wheels/handles/seals/actuators and accessible service points as applicable.
- Measure repair time, tools, skill level, part availability, repair success, module cost and post-repair verification.
- Preserve calibration, safety configuration, data security and warranty traceability after replacement.

### P2 — Sustainable Engineering
- Apply life-cycle thinking to material extraction, manufacturing, transport, use energy, consumables, repair, reuse and end-of-life.
- Prefer durable, repairable, separable and recyclable materials where safety, performance and supply evidence permit.
- Measure mass/material intensity, energy and consumables per task, expected service life, repair rate, recovery/reuse and disposal route.
- Avoid unsupported “green”, “carbon-neutral” or “sustainable” claims without a declared boundary and evidence.

### P2 — Interoperability
- Define versioned APIs, data schemas, units, coordinate frames, timestamps, calibration, error semantics and capability negotiation.
- Use documented, replaceable interfaces; avoid single-vendor lock-in and undocumented protocol dependencies.
- Test backward/forward compatibility, malformed messages, time synchronization, offline operation and safe failure on incompatible versions.
- Interoperability never authorizes unsafe command acceptance or trust of unauthenticated data.

### P2 — Affordability & Manufacturability
- Track target cost by subsystem, BOM, assembly labour, test equipment, yield, service, warranty, logistics and end-of-life costs.
- Use design-for-manufacture/assembly/test and supplier qualification without relaxing critical tolerances or safety factors.
- Identify single-source, counterfeit, export-control, origin/control, lifecycle and obsolescence risks.
- Optimize total cost of ownership, not purchase price alone. Low cost is not permission to use unqualified parts or unsafe shortcuts.

## 4. Cross-cutting quantitative scorecard

Every product defines task-specific thresholds from requirements, hazard analysis, use conditions and validated baselines. The framework deliberately does not invent universal numeric targets.

| Dimension | Minimum measurable indicators |
|---|---|
| Functional performance | Task success, precision/recall or geometry error, false-safe/false-negative rate, coverage, worst-condition performance |
| Real-time behaviour | p50/p95/p99 latency, deadline misses, throughput, startup/recovery time |
| Compute/resource | CPU/GPU/NPU utilization, RAM/VRAM peak, storage, network bytes, energy per task/inference |
| Thermal | Peak and steady-state temperature, thermal margin, throttling frequency/duration, thermal recovery |
| Safety | Hazardous failure rate, protective-function response time, unsafe-action rate, residual risk, UNKNOWN handling |
| Cybersecurity | Threat coverage, vulnerability severity/age, secure-update/rollback tests, authentication/authorization failures |
| Privacy | Data minimization, retention, local-processing ratio, access audit, leakage/linkability test results |
| Reliability | Failure rate, availability, fault-detection coverage, MTTR, drift and calibration retention |
| Durability | Environmental test cycles, wear/fatigue, ingress/corrosion, battery capacity retention |
| Repairability | Replaceable-module count, repair time, tool count, repair success, post-repair verification |
| Sustainability | Material mass, use-phase energy, service life, repair/reuse/recovery and end-of-life route |
| Affordability | BOM, manufacturing yield, assembly/test time, warranty/service and total cost of ownership |

For AI models, report both predictive quality and resource use on the same hardware/runtime, with identical inputs and workload. For physical systems, report instrument calibration and measurement uncertainty.

## 5. Six-product application matrix

| Existing product | Primary 360° Engineering emphasis | Product-specific verification examples |
|---|---|---|
| **Coconut Harvest AI** | Machinery safety, structural stability, reach/load envelope, outdoor durability, serviceable modules and energy use. | Boom/arm structural and fatigue analysis; stability under worst reach/load/wind assumptions; dropped-object, pinch/crush and collision hazards; guarded motion and emergency stop; sensor occlusion/calibration; corrosion, dust/water ingress, cleaning and field repair. Appearance classification must never be treated as proof of biological maturity, harvest readiness or safe cutting. |
| **PUI89 Sentinel** | Legged-robot stability, terrain false-safe prevention, actuator/power fault tolerance and field repair. | Robot/gait-specific traversability; fall/rollover and foot-slip tests; actuator/joint overheating and vibration; safe stop/recovery on sensor or communication loss; ingress, impact and temperature endurance; replaceable legs/feet/sensors/battery; energy per route/task. |
| **AI HOME** | Privacy, cybersecurity, hazard detection reliability and offline/degraded operation. | Identity-free occupancy and data minimization; retention/deletion and local processing; sensor stuck/drift/dropout/correlated-fault tests; missed-hazard and false-alarm performance; secure pairing/update; power/network outage behaviour; replaceable sensors and tamper evidence. |
| **AI NOMAD** | Impact/drop durability, thermal and battery safety, privacy/security, modular wheels/handle/shell repair. | Handling-event robustness across orientation/payload/surface; impact and drop tests; battery thermal/fault protection; secure privacy controls and anti-tracking threat assessment; location data minimization; replaceable wheel/handle/lock/shell modules; repair time and mass/capacity trade study. |
| **PUI89 AI Global SUV** | Vehicle functional safety, cybersecurity, sensor-fusion integrity, environmental durability and serviceability. | Hazard analysis for driver-assistance and vehicle interfaces; no AI-only control of safety-critical functions without applicable safety case; sensor/time-sync fault and spoofing tests; safe fallback; water-ingress/wading claims separately validated; thermal/vibration/EMC/environmental tests; secure software update and vehicle service lifecycle. |
| **AI Step-Through Scooter** | Two-wheel stability, rider protection, braking/controls, water ingress and maintainability. | Roll/lean estimation under sensor faults; braking/traction/stability tests; rider-visible warning and safe degraded modes; electrical ingress/corrosion and battery thermal tests; flood-depth uncertainty must not become an unsupported safe-crossing instruction; replaceable battery/sensors/tyres/brakes and post-repair checks. |

## 6. Twelve-topic research integration — no new topics

The following are experiment overlays within the existing topics, not new research questions or topic IDs. They extend the evaluation to product-engineering claims without allowing synthetic evidence to stand in for hardware certification.

| Topic | 360° Engineering experiment overlay |
|---|---|
| **C01** | Appearance robustness under lighting/colour shift, contamination, blur, occlusion, sensor aging and camera drift; calibration/UNKNOWN; inference latency, memory and energy per classification. Verify no class output is misused as biological maturity or harvest authorization. |
| **C02** | 3D localization uncertainty under calibration drift, vibration, occlusion, range and sensor dropout; collision-clearance margin sensitivity; compute/latency/energy and calibration recovery. Localization alone is not proof of manipulation safety. |
| **S01** | Robot/gait/payload-conditioned false-safe risk; terrain slip, support margin, actuator/IMU faults, sensor dropout, energy per route and recovery behaviour. Unsafe or out-of-envelope states must abstain or invoke the independently defined safe response. |
| **S02** | Terrain-vs-component fault attribution under compound faults, sensor bias/drift/dropout, mounting changes and clock faults; detection delay, false alarms, fault isolation, safe degraded response and compute/energy overhead. |
| **H01** | Privacy leakage/linkability and retention tests alongside occupancy accuracy; stationary occupancy, pets/thermal disturbance, sensor faults, network outage and local-only operation; energy and storage per monitored hour. |
| **H02** | Hazard detection under single/correlated sensor faults, power/network outage, latency and adversarial interference; missed-hazard rate, false alarms, time-to-detect, fail-safe response, backup-power budget and privacy of event logs. |
| **N01** | Handling-event recognition under drops/impacts, orientation, payload, wheel/handle wear and IMU faults; event latency, false alarms, battery/compute energy, privacy of motion traces and repairability of sensor module. |
| **N02** | Thermal-model robustness to ambient/workload changes, fan/airflow degradation, sensor lag and component aging; safe thermal margins, throttling, energy per workload, detection delay and fail-safe shutdown/derating. No optimization may exceed component limits. |
| **V01** | Road/water perception under rain, reflection, night, spray, camera misalignment, vibration and sensor failure; false-safe crossing decisions, UNKNOWN, warning latency, energy/thermal load and cybersecurity spoofing. No safe-wading claim from synthetic results. |
| **V02** | Asynchronous fusion under clock drift, stale/replayed/spoofed messages, packet loss, common-cause faults and overload; p99 latency, risk calibration, safe fallback, recovery, compute/energy and secure interface tests. |
| **M01** | Rider-view flood-depth error under lean, camber, suspension, splash, reflections, night and sensor dropout; wheel-track risk, false-safe decisions, UNKNOWN, warning latency and power/thermal limits. |
| **M02** | Roll/stability estimation under IMU bias, misalignment, delay, vibration, road bank, braking/steering disturbance and actuator faults; hazardous false-negative rate, detection latency, degraded-mode stability and energy overhead. |

Every overlay must use the topic's existing deterministic GT and independent experimental unit. Add product-engineering endpoints to the existing topic config/dossier; do not create new canonical IDs or merge product research scopes.

## 7. Engineering verification design rules

1. **Requirements traceability:** Every requirement has a unique ID, source, rationale, verification method, acceptance criterion, owner and evidence link.
2. **Hazard analysis:** Maintain hazard log and safety requirements; use FMEA/FMECA, fault trees, STPA or other suitable methods based on system complexity and risk. These are methods, not automatic proof of safety.
3. **Cybersecurity:** Maintain asset inventory, data-flow/attack-surface map, threat scenarios, security requirements, SBOM, vulnerability triage, update and recovery tests.
4. **Privacy:** Maintain data inventory, purpose/retention/access map, minimization decision, privacy threat assessment and deletion verification.
5. **Fault injection:** Inject sensor stuck-at, bias, drift, dropout, saturation, timestamp error, packet loss/replay, compute overload, brownout, actuator degradation and thermal excursions as relevant.
6. **Environmental qualification:** Derive temperature, humidity, dust/water, vibration, shock, corrosion, UV, EMC and ingress tests from actual use profile and applicable standards. Do not copy arbitrary test severities.
7. **Reliability/durability:** Use mission-profile-based cycles and accelerated tests only when acceleration assumptions are validated; separate simulated endurance from physical endurance.
8. **Repairability:** Demonstrate module removal/replacement, diagnostic isolation, calibration restoration, safety/security revalidation and waste handling.
9. **Lifecycle cost:** Include BOM, energy, maintenance, spare parts, repair labour, warranty, logistics and end-of-life costs. Mark estimates as estimates.
10. **Independent review:** High-risk safety/security decisions and final validation require competent independent review; AI-generated analysis is not independent approval.

## 8. Release gates and decision logic

| Gate | Required evidence | Failure disposition |
|---|---|---|
| G0 Requirements | Approved use case, operating envelope, requirements, assumptions and constraints | HOLD |
| G1 Safety & security concept | Hazard log, threat model, privacy data flow, preliminary architecture and residual-risk owners | HOLD |
| G2 Design baseline | Traceability, architecture, interfaces, FMEA/FMECA, service and lifecycle plans | HOLD |
| G3 Simulation | Model verification, parameter provenance, deterministic GT, fault/OOD coverage and limits | HOLD |
| G4 Prototype readiness | Build record, protected power/actuation, emergency/safe state, instrumentation and safe procedure | HOLD |
| G5 Verification & validation | Reproducible test results, non-regression, fault/environmental/endurance tests and independent review | HOLD |
| G6 Manufacturing readiness | Controlled BOM/drawings, supplier qualification, process/test capability, traceability and service plan | HOLD |
| G7 Release/maintenance | Approved configuration, manuals, update/rollback, monitoring, spares and incident process | HOLD |
| G8 End of life | Data wipe, safe decommission, disassembly and recovery/disposal evidence | HOLD |

A failed critical gate cannot be averaged away by a weighted score. No release based on a checklist alone.

## 9. Standards and regulatory reference map (applicability review required)

These are candidate reference families, not a blanket declaration of applicability, compliance or certification. Confirm the current edition, jurisdiction, product classification, harmonized status, amendments and contractual/regulatory obligations before design freeze.

- **Machinery risk assessment:** ISO 12100. ISO's catalogue currently lists ISO 12100:2010 as published and under revision; verify the applicable edition at project start.
- **Machinery safety-related controls:** ISO 13849-1:2023 and applicable validation parts; select required performance level from risk assessment, not assumption.
- **Generic functional safety:** IEC 61508 where E/E/PE safety-related systems are in scope.
- **Road-vehicle functional safety:** ISO 26262 for applicable series-production road-vehicle E/E systems; determine applicability and exclusions for each vehicle class.
- **Road-vehicle cybersecurity:** ISO/SAE 21434; review UNECE WP.29 R155/R156 and jurisdictional implementation for applicable vehicle programmes.
- **Industrial/connected system cybersecurity:** IEC 62443 family where system role and deployment make it relevant.
- **Information security:** ISO/IEC 27001:2022 as a management-system reference.
- **Privacy information management:** ISO/IEC 27701:2025 where PII processing and organizational scope make it relevant.
- **Life-cycle assessment:** ISO 14040 and ISO 14044; define functional unit, system boundary, allocation and data quality.
- **Energy management:** ISO 50001:2018 and ISO 50006:2023 as energy baseline/performance indicator references.

Standards may be copyrighted and paid. The zero-cost policy does not permit copying restricted standards text or claiming conformity from summaries. Use official catalogues and lawful access.

## 10. Required engineering evidence pack

Each product release candidate must have:
- Requirements and verification traceability matrix.
- Hazard log and safety case proportionate to risk.
- Threat model, SBOM, vulnerability and secure-update record.
- Privacy data inventory, retention/deletion and leakage test record.
- Architecture, interface schemas, coordinate/time conventions and configuration baseline.
- Mechanical/electrical/thermal analyses and material/BOM records.
- Simulation verification and fault-injection report.
- Prototype build and calibrated instrumentation records.
- Verification, validation, regression, environmental and endurance test logs.
- Resource/energy scorecard with quality non-regression.
- Repairability/service manual and post-repair test.
- Lifecycle/sustainability/end-of-life plan.
- Independent review and explicit release authorization.

## 11. Current PUI89 adoption status

| Area | Status as of 2026-12-22 |
|---|---|
| Framework specification | DOCUMENTED / PROPOSED |
| Six-product mapping | DOCUMENTED / PROPOSED |
| Twelve-topic experiment overlays | DOCUMENTED / PROPOSED |
| Existing code/config adoption | NOT YET VERIFIED |
| Hazard/security/privacy analyses per product | NOT YET VERIFIED |
| Simulation runs under this framework | NOT RUN / NOT YET VERIFIED |
| Prototype and physical tests | NOT YET VERIFIED |
| Manufacturing qualification | NOT YET VERIFIED |
| Maintenance and end-of-life evidence | NOT YET VERIFIED |
| Certification or regulatory conformity | NOT CLAIMED |

## 12. References

- ISO 12100:2010 — https://www.iso.org/standard/12100
- ISO 13849-1:2023 — https://www.iso.org/standard/73481.html
- IEC 61508 functional safety FAQ — https://www.iec.ch/functional-safety/faq
- ISO 26262-1:2018 — https://www.iso.org/standard/68383.html
- ISO/SAE 21434:2021 — https://www.iso.org/standard/70918.html
- ISO/IEC 27001:2022 — https://www.iso.org/standard/27001
- ISO/IEC 27701:2025 — https://www.iso.org/standard/27701
- ISO 14040:2006 — https://www.iso.org/standard/14040
- ISO 14044:2006 — https://www.iso.org/standard/38498.html
- ISO 50001:2018 — https://www.iso.org/standard/69426.html
- ISO 50006:2023 — https://www.iso.org/standard/79367.html
- ISO 14072:2024 — https://www.iso.org/standard/86265.html

---
**Policy:** Build Smart. Build Safe. Build Efficient. Build to Last.  
**Non-regression is mandatory. Safety, security, privacy and reliability are hard constraints—not optimization variables.**
