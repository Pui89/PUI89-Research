# PUI89 Six-Product Factory Transfer Framework

**Status:** DOCUMENTED — framework only; no product is declared factory-ready.  
**Date:** 2026-12-24  
**Owner:** PUI89 Independent AI & Robotics Initiative  
**Engineering principle:** Build Smart. Build Safe. Build Efficient. Build to Last.

## 1. Purpose

Establish a repeatable, evidence-led package for transferring each PUI89 product from research and engineering into factory feasibility review, prototype quotation, design-for-manufacture review, and eventual controlled production.

This document is not a manufacturing specification, purchase order, certification, or claim that a factory has accepted any design. Product-specific dimensions, tolerances, materials, component selections, costs, suppliers, and performance limits must be established from approved engineering evidence.

## 2. Portfolio scope

Only the six existing PUI89 products are in scope:

| Product | Factory-transfer focus |
|---|---|
| Coconut Harvest AI | Agricultural operating environment, sensing, localization, harvesting interaction, operator safety, cleanability and field service |
| Sentinel All-Terrain Inspection Robot Dog | Mobility platform, terrain capability, inspection payload, power/thermal management, fail-safe behavior and maintainability |
| AI HOME | Home sensing and control, identity-free occupancy, hazard evidence, privacy, electrical safety and installation/service |
| AI NOMAD | Four-wheel luggage-assistant platform, handling events, thermal management, battery safety, stability, transportability and serviceability |
| PUI89 AI Global SUV | Advisory-only vehicle intelligence, sensor integration, driver-facing risk communication, functional safety boundaries and vehicle integration constraints |
| AI Step-Through Scooter | Mild-hybrid architecture with petrol-primary propulsion and electric assist, two-wheel stability, battery/electrical safety, serviceability and regulatory compliance |

No new product is introduced by this framework. AI NOMAD 2027 is not a product in this portfolio.

## 3. Required factory-transfer package

Each product must have its own controlled package containing the following, with revision identifiers and evidence links.

### A. Product definition
- Product purpose, intended users, operating environment and explicit out-of-scope uses.
- Product requirements specification (PRS) with measurable acceptance criteria.
- System context, operating modes, interfaces and foreseeable misuse.
- Product configuration and variant definition.

### B. Engineering definition
- System architecture and subsystem breakdown.
- 3D CAD assembly, 2D manufacturing drawings and critical dimensions.
- Bill of materials (BOM), part numbers, quantities, materials and approved alternatives.
- Electrical schematics, wiring, connectors, power budget and protection design where applicable.
- Firmware/software architecture, versioning, interface contracts and update/recovery process.
- Thermal, structural, vibration, ingress, environmental and service analyses as applicable.
- Design-for-manufacture (DFM), design-for-assembly (DFA), design-for-test (DFT) and design-for-service (DFS) review.

### C. Verification and safety
- Hazard analysis, risk controls and residual-risk record.
- Safety requirements traceability from hazard to design control and test.
- Verification plan, test procedures, calibrated equipment requirements and acceptance criteria.
- Simulation reports clearly separated from physical test reports.
- Fault injection, negative controls, edge cases and failure recovery evidence.
- Cybersecurity threat model, secure update, access control, data handling and vulnerability response.
- Applicable regulatory and standards assessment for the target market; no compliance claim without evidence.

### D. Manufacturing and quality
- Process flow, assembly sequence and work instructions.
- Critical-to-quality characteristics and inspection plan.
- Incoming, in-process and end-of-line quality checks.
- Test fixtures, calibration and traceability requirements.
- Packaging, shipping, storage and handling requirements.
- Repair, spare parts, maintenance and end-of-life plan.
- Supplier qualification and component provenance, including per-component rights and compliance checks where relevant.

### E. Commercial handoff
- Costed BOM and manufacturing cost model based on supplier quotations, not estimates presented as facts.
- Tooling, minimum order quantity, lead time and capacity assumptions.
- Factory capability questionnaire and open-issue register.
- Prototype build proposal and pilot-production acceptance criteria.
- Intellectual-property ownership, licensing and permitted use of all transferred assets.

## 4. Stage gates

| Gate | Required evidence | Exit decision |
|---|---|---|
| G0 — Product scope | Approved PRS, intended use, boundaries and configuration | Scope frozen for the review |
| G1 — Architecture | System architecture, interfaces, safety concept and preliminary trade-offs | Architecture review passed |
| G2 — Design definition | CAD, drawings, BOM, software/firmware baseline and design reviews | Design baseline approved |
| G3 — Engineering verification | Reproducible simulation and bench/physical tests against requirements | Verification evidence accepted |
| G4 — Safety and compliance | Hazard closure, cybersecurity review and target-market compliance assessment | No unresolved release-blocking risk |
| G5 — Factory feasibility | DFM/DFA/DFT/DFS review, supplier feasibility and costed quotations | Factory feasibility accepted |
| G6 — Prototype build | Controlled prototype build records, inspection and test results | Prototype acceptance criteria met |
| G7 — Pilot readiness | Process validation, quality controls, traceability and service readiness | Pilot-production approval |
| G8 — Production release | Final configuration, approvals, change control and manufacturing quality plan | Formal production release |

A gate may be marked **PASS**, **HOLD**, or **NOT VERIFIED**. Missing evidence is NOT VERIFIED, never PASS. A factory discussion or quotation does not constitute design approval or production readiness.

## 5. Product-specific evidence to resolve

The following are mandatory focus areas, not assertions that the designs or tests already exist.

- **Coconut Harvest AI:** validate crop and site variability, safe human-machine interaction, contact/harvesting forces, localization reliability, debris/water exposure, cleaning and field repair.
- **Sentinel All-Terrain Inspection Robot Dog:** validate terrain envelope, locomotion stability, obstacle recovery, payload limits, thermal and battery behavior, emergency stop, communications loss and inspection-data integrity.
- **AI HOME:** validate sensor failure behavior, false-alarm/missed-event trade-offs, local operation, privacy-preserving data flows, electrical installation safety and safe manual override. Face identification is excluded.
- **AI NOMAD:** validate luggage handling and tipping/stability, wheel and drivetrain durability, thermal degradation detection, battery transport/safety, obstacle interaction, airline/transport constraints where applicable and repairability.
- **PUI89 AI Global SUV:** keep the system advisory-only; validate sensor timing and failure behavior, uncertainty/abstention, driver notification and human override. Do not claim vehicle control or roadworthiness certification.
- **AI Step-Through Scooter:** preserve petrol-primary mild-hybrid architecture with electric assist; validate two-wheel dynamics, braking, electrical isolation, battery protection, water exposure, thermal behavior and applicable vehicle regulations.

## 6. Configuration, provenance and change control

- Assign a unique product, subsystem, document and revision identifier.
- Maintain a traceable chain from requirement → design element → risk control → verification case → result.
- Record source, license, commercial-use permission and modification rights for every external asset, dataset, model, library and design input.
- Record component manufacturer, part number, revision, country of origin and supplier evidence where applicable.
- Hash released files and test artifacts with SHA-256; preserve test environment, software versions, seeds and calibration records.
- Any change to a safety-related requirement, component, model, firmware, material or manufacturing process triggers impact analysis and required regression testing.
- Never substitute a simulation result for a physical test where physical behavior is safety- or compliance-critical.

## 7. Current status and next work

**Current status: DOCUMENTED framework only.** This document does not establish that CAD, drawings, BOMs, prototypes, physical tests, supplier quotations, factory reviews or regulatory approvals are complete.

Next execution sequence:
1. Build a product-specific PRS and system architecture for each of the six products.
2. Create traceability matrices linking requirements, hazards, design outputs and verification.
3. Inventory existing CAD, code, simulation, test and research artifacts; label each item by evidence status.
4. Identify unresolved engineering decisions and create a risk-ranked closure plan.
5. Prepare factory-facing packages only after the relevant design and verification evidence is available.
6. Conduct factory feasibility reviews and record feedback without claiming acceptance until formally documented.

## 8. Release rule

A product may be described as **factory-transfer ready** only when the applicable package is complete, controlled, independently reviewed and accepted against the relevant stage gates. Until then, use **engineering development** or **factory-feasibility preparation**.

PUI89 target: transferable engineering evidence, not presentation-only concepts.
