# Product Requirements Specification (PRS) — PUI89 AI HOME — Indoor Assistance Robot

**Document ID:** PUI89-P03-PRS-001  
**Version:** 0.1  
**Date:** 3 December 2026  
**Status:** Proposed — owner and engineering review required  
**Product portfolio:** One of exactly six active PUI89 products  
**Authority:** Requirements baseline only. This document does not approve procurement, construction, physical operation, deployment, certification or release.

> **Evidence and truth rule:** All numeric AI thresholds below are provisional research acceptance targets, not measured results or safety guarantees. Physical performance limits marked TBD must be derived from the selected configuration, hazard analysis and approved test protocol. No prototype or validation is claimed.

## 1. Purpose and product intent

**Mission:** Provide privacy-preserving indoor environment awareness and bounded assistance, initially for condominium common areas such as lobbies and corridors.

**Intended users:** Building/facility operators, residents, visitors and maintenance staff.

**Operating domain:** Defined indoor corridors, lobbies and common spaces. Stairs, lifts, wet floors, crowded events and private residential rooms are excluded until separately assessed.

**In scope:** Indoor scene understanding; person/pet/door/furniture/cart/obstacle perception; free-space and doorway awareness; local alerts; privacy controls; bounded four-wheel navigation research. No face identification, enforcement, medical diagnosis or certified alarm function.

**Out of scope:** Any capability not explicitly listed above; unsupported autonomous operation; safety-critical control by an AI model; unapproved data acquisition, purchases, deployment or external transfer.

## 2. Product outputs and system boundary

**Expected outputs:** Local scene/obstacle status; blocked-route and sensor-health alerts; non-identifying event cues; operator-facing status and manual override.

The product is a bounded AI-enabled system. Perception and reasoning modules may estimate, classify or propose. Independent deterministic safety mechanisms and the human operator/rider/driver retain the relevant authority. Shared AI Core contracts may be reused, but product-specific requirements, hazard controls and acceptance tests remain separate.

## 3. Functional requirements

Each requirement is individually traceable. “Provisional target” values require owner approval before being frozen as a test gate.

| Requirement ID | Requirement | Verification and proposed acceptance |
|---|---|---|
| **HM-REQ-001** — Indoor object perception | Detect agreed indoor classes (person, pet, door, furniture, cart and obstacle) in defined camera coverage. | Report per-class precision/recall/F1 and performance by lighting/occlusion. Provisional macro-F1 ≥0.85 on held-out locations. |
| **HM-REQ-002** — Near-field obstacle awareness | Estimate obstacle/free-space status only within a calibrated sensor envelope. | Report recall by object size and distance against measured references; minimum safe detection distance TBD from speed, braking and hazard analysis. |
| **HM-REQ-003** — Doorway and corridor context | Estimate passable corridor/doorway geometry only when calibration supports metric claims. | Compare with measured widths; numeric error tolerance TBD after sensor selection and calibration study. |
| **HM-REQ-004** — Privacy by design | Do not perform face recognition, identity profiling or remote camera activation; minimise and locally process data. | Design/code/config review plus negative tests; no face-ID pipeline or remote camera activation endpoint in approved build. |
| **HM-REQ-005** — Uncertain event cues | Treat fall-like or unusual events as uncertain cues requiring human verification. | Evaluate event-level recall, false alerts/hour and delay on consented, controlled data; threshold TBD; no diagnosis or emergency-service claim. |
| **HM-REQ-006** — Safe mobility and manual override | Support manual stop/override and product-defined safe hold; navigation remains bounded and supervised. | Simulation and controlled tests verify stop/override precedence and response to sensor loss; stopping distance threshold TBD from measured dynamics. |
| **HM-REQ-007** — Local operation | Core awareness and local alerts must not require cloud connectivity. | Network-disconnected test verifies core functions remain available or enter documented degraded mode. |

## 4. Non-functional requirements

Proposed complete-system mass target 4–6 kg, maximum 10 kg (unverified design target). Latency, battery runtime, noise, speed, dimensions and obstacle detection envelope TBD.

All runtime budgets (latency, throughput, RAM/VRAM, power, thermal, battery life, noise, dimensions and ingress protection) must be measured on an identified configuration. Until then they remain TBD, not assumed capabilities.

## 5. Hardware, materials and interfaces

Compact four-wheel chassis, RGB/depth as justified, compute/MCU, battery/BMS, bump/contact sensors, local display/alerts, manual override, emergency stop, braking/holding and protective enclosure. Exact components and ingress rating TBD.

For each proposed component record manufacturer, exact part number/revision, country of manufacture with documentary evidence, datasheet, electrical/mechanical interfaces, mass, power, thermal/environmental limits, supplier, dated price/lead time if known, licence/security dependencies and alternatives. Unknowns remain TBD. No purchase or supplier commitment is authorised.

## 6. Safety, privacy and security requirements

**Initial hazard themes:** Collision/trapping/entanglement; child/pet interaction; stairs/edges; electrical/fire/battery; false reassurance from alerts; privacy breach; network/power loss. No replacement for certified alarms or protective devices.

Mandatory controls:
- AI output cannot bypass independent safety interlocks, protective stop, emergency stop or manual override.
- Define safe/degraded state for stale data, sensor failure, compute overload, power loss and communication loss.
- Analyse foreseeable misuse, human interaction, environmental exposure, battery/electrical hazards and recovery.
- Minimise collected data; define retention, access, local processing and deletion rules before field data collection.
- Use least privilege, dependency review, signed/reproducible artefacts where feasible, vulnerability tracking and secure update planning.
- Product-specific risk analysis and qualified review are required before physical operation.

## 7. Verification and validation plan

**Required test programme:** Privacy-reviewed non-identifying dataset; held-out building/lighting tests; obstacle range tests using measured targets; corridor/doorway tests; network-loss, manual override and safe-hold fault injection; supervised physical test only after safety review.

Every test record must include requirement ID, product/configuration revision, model and dataset revision, test protocol, environment, sample count, ground-truth method, instrumentation, expected and observed result, metric definition, failures, uncertainty, limitations, raw evidence location and reviewer.

### 7.1 Dataset and model integrity
- Use only sources with documented provenance and explicit commercial-use permission for the intended use.
- Reject non-commercial, research-only, personal-use or unclear licences; reject China-origin or unclear-origin models/tools/datasets/hardware/suppliers under PUI89 policy.
- Do not download, import, upload or redistribute data until rights and owner approval gates pass.
- Split by orchard/site/tree, route/session, building/site or vehicle/recording session as appropriate to prevent leakage.
- Lock the test set; report per-class precision, recall, F1, macro-F1, confusion matrix and confidence intervals where appropriate.
- Include calibration, uncertainty, abstention, robustness, domain shift, failure cases and sensor-ablation tests where relevant.
- Keep synthetic, simulated, bench and field evidence separate.

### 7.2 Acceptance decision
A requirement passes only when its stated method has been executed on the stated configuration, results meet the approved threshold, evidence is retained and a reviewer signs off. Missing tests are **Not Tested**. Thresholds marked TBD cannot be silently treated as passed.

## 8. Dependencies, assumptions and open decisions

- Exact sensors, compute, actuators, battery, materials and suppliers: **TBD**.
- Final operating envelope and physical safety limits: **TBD after hazard analysis**.
- Model selection and approval: **TBD after provenance, commercial licence, origin and benchmark review**.
- Dataset sources and rights: **TBD until asset-level evidence is accepted**.
- Regulatory/standards applicability: **TBD by destination market and qualified reviewer**.
- Provisional AI metrics: owner and domain-expert approval required before test-plan freeze.

## 9. Requirement change control

Changes to intended use, operating domain, requirements, numeric thresholds, model/data revision, sensor, compute, actuator, battery, materials, supplier or safety boundary require impact assessment. Link changes to affected requirements, hazards, tests, BOM and public claims. Maintain English and Thai revisions together.

## 10. Review and approval record

| Role | Name | Decision | Date | Notes |
|---|---|---|---|---|
| Product owner | TBD | Pending | TBD | |
| Engineering reviewer | TBD | Pending | TBD | |
| Safety/privacy reviewer | TBD | Pending | TBD | |
| Research/data reviewer | TBD | Pending | TBD | |

---

**PUI89 — Independent AI & Robotics Initiative**  
**Build the Core. Prove the Products. Scale Globally.**
