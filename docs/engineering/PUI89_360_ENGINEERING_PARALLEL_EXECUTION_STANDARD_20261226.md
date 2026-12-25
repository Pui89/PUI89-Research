# PUI89 360° Engineering — Parallel Execution Standard

**Version:** 1.0  
**Date:** 26 December 2026  
**Scope:** All six active PUI89 products and their existing canonical research topics  
**Status:** DOCUMENTED / IMPLEMENTATION CONTROL BASELINE  
**Execution rule:** Product engineering workstreams may proceed in parallel. Safety, provenance, rights and evidence gates may not be bypassed.

## 1. Portfolio scope lock

This standard covers exactly these six products:

1. Coconut Harvest AI
2. PUI89 Sentinel — All-Terrain Inspection Robot Dog
3. PUI89 AI HOME
4. PUI89 AI NOMAD — existing four-wheel smart-suitcase assistant
5. PUI89 AI Global SUV — advisory intelligence only
6. PUI89 AI Step-Through Scooter — petrol-primary mild-hybrid with electric assist

Shared AI Core is infrastructure, not a seventh product. Do not create AI NOMAD 2027, revive the inactive flood-rescue concept, or add research topics. Preserve the canonical 12 research-topic registry and product ownership exactly.

## 2. Parallel execution model

Run seven engineering gates across six product workstreams concurrently wherever inputs are independent. Use a shared evidence register and product-specific controlled records. Parallelism increases throughput; it does not authorize skipping prerequisites or claiming unverified outcomes.

| Workstream | Product | Product-specific implementation record |
|---|---|---|
| P01 | Coconut Harvest AI | [Engineering record](https://github.com/Pui89/Coconut-Harvest-AI/blob/feat/360-engineering-seven-gates-20261226/docs/engineering/PUI89_COCONUT_HARVEST_AI_360_ENGINEERING_IMPLEMENTATION_20261226.md) |
| P02 | PUI89 Sentinel | [Engineering record](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/blob/feat/360-engineering-seven-gates-20261226/docs/engineering/PUI89_SENTINEL_360_ENGINEERING_IMPLEMENTATION_20261226.md) |
| P03 | PUI89 AI HOME | [Engineering record](https://github.com/Pui89/AI-Home-Safety-Robot/blob/main/docs/engineering/PUI89_AI_HOME_360_ENGINEERING_IMPLEMENTATION_20261226.md) |
| P04 | PUI89 AI NOMAD | [Engineering record](https://github.com/Pui89/AI-Mobile-Assistant-Robot/blob/main/docs/engineering/PUI89_AI_NOMAD_360_ENGINEERING_IMPLEMENTATION_20261226.md) |
| P05 | PUI89 AI Global SUV | [Engineering record](https://github.com/Pui89/PUI89-AI-Global-SUV/blob/feat/360-engineering-seven-gates-20261226/docs/engineering/PUI89_AI_GLOBAL_SUV_360_ENGINEERING_IMPLEMENTATION_20261226.md) |
| P06 | PUI89 AI Step-Through Scooter | [Engineering record](https://github.com/Pui89/AI-Step-Through-Scooter/blob/main/docs/engineering/PUI89_STEP_THROUGH_SCOOTER_360_ENGINEERING_IMPLEMENTATION_20261226.md) |

Repository-relative links above are portfolio navigation references; each product record is maintained in its own repository.

## 3. Seven mandatory engineering gates

### G1 — Component and datasheet verification
For every proposed component record manufacturer, exact part number, datasheet URL/revision/date, electrical limits, interfaces and pinout, dimensions, operating/environmental limits, accuracy/range/resolution, power, lifecycle, safety approvals where applicable, and known limitations. Compare at least one feasible alternative where practical. No generic family name is sufficient for approval.

**Deliverables:** component register, source datasheets, interface/power budget, verification checklist.  
**Exit:** exact part and all critical parameters checked against primary manufacturer documentation.

### G2 — Country of origin, supply-chain and usage-rights verification
Apply PUI89's sourcing restrictions to hardware, sensors, robotics, compute/components, AI models/weights, cloud/infrastructure, dependencies and platforms. These restricted categories must pass the PUI89 non-China sourcing policy. Verify actual manufacturer, manufacturing location, country of origin, supplier/distributor, subcomponents where traceable, ownership/control information where verifiable, and supporting declarations. Unknown origin is HOLD, not assumed compliant.

For software, firmware, CAD assets, datasets, models and documentation, record source, exact version, licence, commercial-use permission, modification/redistribution rights, attribution, privacy/consent conditions and intended use. Real-world raw images/videos/datasets from any country, including China, may be considered only when lawful and each file's rights, privacy, provenance and intended-use checks pass. Do not infer rights from availability or an open download link.

**Deliverables:** origin and supplier register, licence/rights ledger, provenance record, SHA-256 manifest, unresolved-risk list.  
**Exit:** every selected item has evidence-backed status RIGHTS_APPROVED; otherwise HOLD/REJECT.

### G3 — Circuit and PCB design
Create system block diagram, power tree and worst-case power budget, interface map, schematics, protection strategy, grounding, decoupling, EMC/EMI considerations, thermal analysis, connector/pinout specification, PCB stack-up/layout, design-rule checks and manufacturing outputs. Apply electrical isolation and automotive/industrial safety requirements where relevant. No PCB is production-ready based on a schematic alone.

**Deliverables:** versioned schematic, PCB source/layout, BOM, DRC/ERC reports, fabrication/assembly outputs and review record.  
**Exit:** design review passed and manufacturing files independently checked.

### G4 — CAD and mechanical integration
Integrate verified component envelopes and connector keep-outs into the product CAD. Check mounting, fasteners, tolerances, cable routing/bend radius, service access, sealing, ingress exposure, thermal clearance, vibration/shock, centre of gravity, mass budget, collision envelopes and sensor field-of-view/occlusion. Preserve each product's approved form factor and architecture.

**Deliverables:** versioned CAD assembly, component placement drawing, mass/clearance/FOV report, cable-routing plan and mechanical risk register.  
**Exit:** assembly checks pass for the declared design envelope; unresolved critical interferences block progression.

### G5 — Firmware and embedded integration
Define hardware abstraction, drivers, interface contracts, sampling rates, timestamps, synchronization, calibration, watchdog, startup/shutdown, power-state handling, diagnostics, error codes, fault containment, safe-state behavior, logging and versioning. Validate communication timeouts, corrupted/stale data and sensor disconnects. Separate safety-related control from non-safety AI inference.

**Deliverables:** source code, build configuration, firmware version, interface tests, static-analysis/build logs where available, fault-handling tests.  
**Exit:** repeatable build and interface tests pass on declared hardware or clearly labelled emulator.

### G6 — Simulation and testing
Use requirements-derived test plans and traceability. Include electrical/power, mechanical, thermal, sensor, perception, timing, integration, SIL and HIL tests where applicable. Test nominal, boundary, OOD, environmental, fault-injection, sensor dropout, contradictory inputs, latency, energy, regression and recovery cases. Synthetic data and simulator truth must be independently defined; generated images alone are not ground truth. Record seeds, versions, configurations, logs and hashes.

**Deliverables:** test protocol, simulation models/configurations, test datasets, automated test reports, failure/defect register and reproducibility manifest.  
**Exit:** acceptance criteria defined before execution; all critical tests pass or remain explicitly open with risk disposition.

### G7 — Physical validation
Validate on the real integrated hardware under a controlled, safe test protocol. Compare physical measurements with simulation and declared requirements. Test sensor detection/range/error, environmental limits, power/thermal behavior, mechanical durability, fault response, safe stop, repeatability and user-relevant performance. Obtain independent review for safety-critical claims. No field deployment or public performance claim before evidence review.

**Deliverables:** signed test record, raw data, calibration records, setup photographs/video where permitted, deviations, corrective actions, retest evidence and validation report.  
**Exit:** requirements are physically validated within the explicitly declared operating envelope; otherwise NOT VALIDATED.

## 4. Evidence state machine

Use only: PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TESTED → VALIDATED.

- DOCUMENTED means a requirement, design or process is written down; it does not mean built.
- APPROVED applies only to the specific gate/item reviewed and must link to evidence.
- IMPLEMENTED requires a committed design/source and an implementation record.
- TESTED requires executed tests and retained results.
- VALIDATED requires physical evidence for claims that depend on real hardware or real-world operation.
- Missing, inaccessible or ambiguous evidence = NOT YET VERIFIED / HOLD.
- A failed test is retained; it is not deleted or silently reclassified.

## 5. Cross-cutting safety and security

Apply Safety-by-Design and Cybersecurity-by-Design from requirements through end of life. Maintain hazard analysis, misuse cases, safe operating envelope, emergency stop/safe stop, independent interlocks where needed, secure boot/update strategy where supported, least privilege, signed/versioned artifacts, vulnerability handling, data minimization, privacy controls and service/maintenance procedures. AI perception is advisory unless a separately verified safety architecture authorizes a bounded control function. Never rely on a single unvalidated AI sensor for a safety-critical decision.

## 6. Parallel work rules

- Execute independent research, datasheet discovery, rights screening, CAD envelope planning, circuit architecture and simulation preparation concurrently.
- Freeze interfaces before dependent PCB, CAD, firmware and integration tasks proceed.
- A change to a component, firmware interface, geometry, operating envelope or licence triggers impact analysis across affected gates.
- Product teams share templates and reusable infrastructure, not unverified product-specific assumptions.
- No paid APIs, paid cloud/GPU, debt, or unapproved procurement is required by this standard. Prefer free, local, open and reproducible tools.
- Do not rely on GitHub Actions quota; execute local/free workflows where possible.
- PUI89 MOS remains private; this standard does not change repository visibility.

## 7. Initial execution status (26 December 2026)

| Product | G1 | G2 | G3 | G4 | G5 | G6 | G7 |
|---|---|---|---|---|---|---|---|
| Coconut Harvest AI | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED |
| PUI89 Sentinel | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED |
| AI HOME | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED |
| AI NOMAD | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED |
| AI Global SUV | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED |
| AI Step-Through Scooter | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED | NOT YET VERIFIED |

**Current result:** this standard and product-specific execution records are documentation implementation. It does not claim that components have been purchased, origins cleared, PCBs fabricated, firmware built, simulations run or physical products validated.

## 8. Required next evidence artifacts

1. Per-product component register with exact part numbers and official datasheets.
2. Origin/rights register with primary evidence and SHA-256.
3. Requirements-linked schematic/PCB design package.
4. CAD assembly and interface/clearance report.
5. Firmware source/build/test report.
6. Reproducible simulation and regression package.
7. Physical validation protocol and signed results.

Maintain this document as the shared engineering governance source. Product-specific records define each product's actual sensors, interfaces, operating envelope, risks and acceptance criteria.
