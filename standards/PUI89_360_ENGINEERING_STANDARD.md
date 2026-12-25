# PUI89 360° Engineering
## Build Smart. Build Safe. Build Efficient. Build to Last.

**ID:** PUI89-STD-360-001 | **Status:** PROPOSED common engineering baseline; not certification or proof of conformity.  
**Scope:** all six PUI89 products and all twelve existing research topics.  
**Lifecycle:** Research → Design → Simulation → Prototype → Testing → Manufacturing → Maintenance → End of Life.

## 1. Governing principle — quality and performance must not regress
This framework is intended to improve engineering outcomes, not add paperwork. Use the smallest sufficient evidence set, automate repeatable checks, reuse verified components and run independent workstreams in parallel.

No speed, cost, compression or schedule optimisation may silently reduce an approved safety, security, privacy, reliability or performance requirement. Every trade-off requires documented impact analysis, evidence, risk-owner approval and re-verification. Critical uncontrolled hazards block release. Safety, security and privacy are constraints, not weighted score terms.

## 2. Ten engineering pillars
| Priority | Pillar | Required outcome |
|---|---|---|
| P0 | Safety-by-Design | Identify hazards across intended use, foreseeable misuse, single faults, maintenance and end-of-life; eliminate hazards by design before safeguards and warnings; define safe state and stop conditions. |
| P0 | Cybersecurity-by-Design | Asset inventory, data-flow, trust boundaries, threat model, least privilege, authenticated communication, protected secrets, SBOM, secure update/recovery, vulnerability disclosure, patching and secure decommissioning. |
| P1 | Resource & Energy Efficiency | Measure task energy, idle power, latency, memory, compute, bandwidth, thermal load, mass/material and lifecycle cost on declared hardware. |
| P1 | Fault Tolerance | Detect, isolate, degrade safely and recover from missing, stale, biased, drifting, saturated, contradictory and corrupted inputs; explicit UNKNOWN/abstention. |
| P1 | Reliability & Durability | Define operating envelope, failure modes, environmental exposure, endurance, degradation, reliability growth and independent regression. |
| P1 | Privacy | Data minimisation, purpose limitation, local processing where feasible, retention/deletion, access control, encryption and leakage tests. |
| P2 | Modular Repairability | Replaceable modules, diagnostics, service access, calibration after repair, parts strategy, repair instructions and software compatibility. |
| P2 | Sustainable Engineering | Lifecycle thinking for materials, manufacturing waste/energy, transport, operational energy, repair/reuse, batteries and end-of-life. |
| P2 | Interoperability | Versioned interfaces, units, coordinate frames, timestamps, quality/uncertainty, error codes and safe compatibility behaviour. |
| P2 | Affordability & Manufacturability | Costed BOM, assembly sequence, critical-to-quality features, supplier risks, inspection/test coverage, yield and service cost. |

P0 requirements are release-blocking when applicable. P1/P2 also become release-blocking when risk analysis or law makes them critical.

## 3. Lifecycle gates
| Gate | Required evidence | Exit rule |
|---|---|---|
| G0 Research | User needs, intended use, non-goals, prior art, data rights, initial hazards | Research question and claims bounded |
| G1 Requirements | Measurable requirements, hazard log, threat model, privacy review, performance/resource budgets | Every requirement has ID, rationale, verification method and owner |
| G2 Architecture/Design | System boundaries, interfaces, failure modes, security controls, modularity, service and lifecycle concept | High-risk design decisions reviewed; critical requirements traced |
| G3 Simulation | Scenario matrix, deterministic ground truth, domain randomisation, fault injection, model limits and reproducibility manifest | Simulator/label integrity checked; sim-to-real gap documented |
| G4 Prototype | Configuration, BOM, build record, calibration and safe test procedure | Safe to test within declared envelope |
| G5 Verification/Validation | Unit/integration/system, robustness, durability, security, privacy and usability tests | Critical requirements pass; residual risks accepted by authorised owner |
| G6 Manufacturing | DFM/DFA/DFT, suppliers, process controls, traceability and quality plan | Repeatable build/inspection process demonstrated |
| G7 Operation/Maintenance | Monitoring, diagnostics, service intervals, repair parts, secure updates and incident process | Support and patch policy operational |
| G8 End of Life | Data sanitisation, battery/material handling, disassembly, reuse/recycling and support sunset | Safe decommissioning defined |

Passing a research/simulation gate does not imply a later product gate passed.

## 4. Requirements and traceability
Use stable IDs: SYS, SAFE, CYB, PRIV, PERF, REL, EFF, REP, SUS, INT and MFG. Each requirement records rationale, measurable acceptance criterion, operating conditions, verification method, evidence URI/hash, owner, status and linked hazard/threat. Status: PROPOSED → REVIEWED → APPROVED → IMPLEMENTED → VERIFIED → VALIDATED. Never infer VERIFIED from IMPLEMENTED.

## 5. Safety and security
Perform product-appropriate hazard analysis for intended use, foreseeable misuse, single/common-cause faults, environment, maintenance and end of life. Prefer hazard elimination and inherently safer design before protective measures and warnings. Define safe states and stop conditions before tests. AI confidence alone is not a safety mechanism. Research classifiers/simulators cannot be credited as certified safety controls.

Maintain asset inventory, data-flow, trust boundaries, threat model, abuse cases, least privilege, authenticated communications, protected secrets, SBOM, secure build provenance, secure updates/recovery, vulnerability disclosure, severity-based patching and secure decommissioning. A security scan is not proof of security.

## 6. Performance and resource non-regression
Baseline before optimisation. Measure on declared hardware/configuration: task quality, calibration, selective risk and UNKNOWN coverage; median/p95/p99 latency and deadline misses; CPU/GPU, memory, storage and bandwidth; Wh/task/hour, idle power and thermal load; fault detection/recovery; endurance/degradation; BOM, assembly/test and service cost. Use repeated comparable workloads and report uncertainty. Accept a gain only if target metrics improve without exceeding pre-approved regression tolerances in critical metrics.

## 7. Fault tolerance, reliability and repairability
Specify input validity, freshness, synchronisation, calibration, sensor-health checks, missing/stale/biased/drifting/saturated/contradictory input behaviour, fault isolation, degraded mode, safe state, recovery and diagnostics. Unsupported states remain UNKNOWN. Use failure-mode analysis appropriate to product complexity. Define serviceable modules, connectors, diagnostic access, calibration after repair, parts assumptions and repair instructions. Verify repair time and post-repair function.

## 8. Privacy, sustainability, interoperability and manufacturing
Minimise data; define purpose, retention, deletion, access and encryption. Audit logs, telemetry, model outputs and backups for leakage. Dataset rights are file-level: provenance, lawful AI-training and commercial-use rights, privacy review, transformation record and SHA-256; public availability is not training permission.

Assess materials, manufacturing waste/energy, transport, operating energy, repair/reuse, batteries and end of life. Avoid unsupported environmental claims. Define interface units, frames, timestamps, quality flags, uncertainty, error codes and version compatibility. Manufacturing readiness needs BOM, cost range, process flow, CTQs, supplier risks, inspection/test coverage, traceability, service and yield evidence.

## 9. Evidence classes and change control
E0 design rationale; E1 analytical/simulation; E2 bench/prototype; E3 independent field/environmental; E4 production/lifecycle. Never promote E1 claims to E3/E4. Record configuration, source, date, conditions, tool/version, seed, calibration, raw data and hashes. Failed tests remain recorded. Changes to requirements, model, data, hardware, firmware, suppliers or conditions require impact analysis and regression testing.

## 10. Research integration
This standard is an engineering-quality layer for the existing twelve topics, not new research topics. Add only relevant experiments. Synthetic data tests controlled hypotheses and fault injection; physical claims require physical evidence. No human annotation, manual correction or AI pseudo-labels. Ground truth comes from simulator state, geometry, physics, sensor measurement, deterministic rules or metadata. Unsupported = UNKNOWN.

## 11. Reference frameworks (applicability review required)
ISO 12100 (machinery risk assessment); IEC 62443-4-1 (secure product development for industrial automation/control); NIST SP 800-218 SSDF (secure software development; monitor revision status); ISO/SAE 21434 (road-vehicle cybersecurity); ISO 26262 (road-vehicle functional safety where applicable); ISO 24089 (road-vehicle software update engineering); ISO 14040/14044 (life-cycle assessment); and applicable national/product-specific rules for electrical, EMC, radio, batteries, ingress, machinery, consumer products and vehicles.

These are references, not claims of conformity. Obtain legitimate standards texts and competent advice before formal assessment. Standards are copyrighted; this document paraphrases high-level concepts only.

## 12. Adoption
Publish this baseline; create product hazard/threat/requirements registers; add relevant tests to C01–M02; measure baselines before optimisation; perform free desk/simulation checks where valid; defer hardware-dependent claims until safe physical tests exist; maintain target-market compliance matrix; independently review high-risk decisions.

**Current status: PROPOSED.** No product is thereby certified, validated, manufactured or proven compliant.
