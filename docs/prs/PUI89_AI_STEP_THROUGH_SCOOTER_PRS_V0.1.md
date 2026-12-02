# Product Requirements Specification (PRS) — PUI89 AI Step-Through Scooter

**Document ID:** PUI89-P06-PRS-001  
**Version:** 0.1  
**Date:** 3 December 2026  
**Status:** Proposed — owner and engineering review required  
**Product portfolio:** One of exactly six active PUI89 products  
**Authority:** Requirements baseline only. This document does not approve procurement, construction, physical operation, deployment, certification or release.

> **Evidence and truth rule:** All numeric AI thresholds below are provisional research acceptance targets, not measured results or safety guarantees. Physical performance limits marked TBD must be derived from the selected configuration, hazard analysis and approved test protocol. No prototype or validation is claimed.

## 1. Purpose and product intent

**Mission:** Provide rider-first, advisory-only road and environmental hazard awareness for a step-through scooter concept. Powertrain direction is mild hybrid: petrol primary propulsion with electric assist, subject to feasibility and regulation; not electric-only.

**Intended users:** Scooter riders, service technicians, vehicle engineering and fleet operators where applicable.

**Operating domain:** Road conditions and operating envelope defined by vehicle programme and market. No autonomous vehicle control or public-road deployment is implied.

**In scope:** Road-user/obstacle perception; road-surface and hazard detection; flood/water-on-road awareness where measurable; rider-facing alerts; vehicle-condition information only from defined validated signals. No autonomous steering, throttle or braking.

**Out of scope:** Any capability not explicitly listed above; unsupported autonomous operation; safety-critical control by an AI model; unapproved data acquisition, purchases, deployment or external transfer.

## 2. Product outputs and system boundary

**Expected outputs:** Rider-facing warnings with hazard type, direction/context, confidence, sensor status and concise action guidance; never a guarantee of safe passage.

The product is a bounded AI-enabled system. Perception and reasoning modules may estimate, classify or propose. Independent deterministic safety mechanisms and the human operator/rider/driver retain the relevant authority. Shared AI Core contracts may be reused, but product-specific requirements, hazard controls and acceptance tests remain separate.

## 3. Functional requirements

Each requirement is individually traceable. “Provisional target” values require owner approval before being frozen as a test gate.

| Requirement ID | Requirement | Verification and proposed acceptance |
|---|---|---|
| **SC-REQ-001** — Road-user and obstacle perception | Detect agreed road users and obstacles within actual sensor coverage. | Report per-class precision/recall/F1 by range, lighting and weather. Provisional recall ≥0.90 on defined offline test set; not a safety claim. |
| **SC-REQ-002** — Road-surface hazard perception | Classify potholes, debris, gravel, standing water and work-zone hazards where represented. | Held-out route benchmark; report per-class precision/recall, confusion matrix and false alerts per distance. Numeric false-alert threshold TBD. |
| **SC-REQ-003** — Flood/water estimation | Estimate water depth only with calibrated sensing and measured ground truth. | Report MAE/RMSE and uncertainty by water/road condition; no safe-wading recommendation and no metric claim without ground truth. |
| **SC-REQ-004** — Rider alert usability | Deliver alerts with timing and modality that do not create unacceptable distraction. | Rider human-factors study measures comprehension, glance time and missed alerts under approved protocol; thresholds TBD. |
| **SC-REQ-005** — Advisory-only authority | AI must not command steering, throttle or braking. | Architecture audit and negative integration tests verify no actuator command interface from AI. |
| **SC-REQ-006** — Mild-hybrid boundary | Powertrain concept remains petrol primary with electric assist; electrical architecture and regulatory class require engineering review. | Requirements/design review confirms the concept is not electric-only; all voltage, energy and performance values TBD. |
| **SC-REQ-007** — Sensor/vehicle diagnostics | Report only vehicle-condition values from defined, validated signals and detect sensor faults. | Signal dictionary, calibration and fault-injection records required before diagnostic claims. |

## 4. Non-functional requirements

Vehicle class, engine, motor, battery, voltage, mass, range, fuel economy, braking and homologation requirements are TBD. Step-through ergonomics and skirt-compatible ingress/egress are design requirements to validate with users.

All runtime budgets (latency, throughput, RAM/VRAM, power, thermal, battery life, noise, dimensions and ingress protection) must be measured on an identified configuration. Until then they remain TBD, not assumed capabilities.

## 5. Hardware, materials and interfaces

Step-through frame/ergonomics; petrol powertrain with electric-assist candidate architecture; battery/BMS, motor/inverter and thermal/fire protection; brakes, tyres, suspension, lighting; sensors/compute/HMI subject to packaging and distraction review. Exact components/origin TBD.

For each proposed component record manufacturer, exact part number/revision, country of manufacture with documentary evidence, datasheet, electrical/mechanical interfaces, mass, power, thermal/environmental limits, supplier, dated price/lead time if known, licence/security dependencies and alternatives. Unknowns remain TBD. No purchase or supplier commitment is authorised.

## 6. Safety, privacy and security requirements

**Initial hazard themes:** Loss of balance; braking/traction failure; rider distraction; warning delay; battery/thermal faults; vibration/water ingress; unintended vehicle control. Independent vehicle braking and safety systems remain authoritative.

Mandatory controls:
- AI output cannot bypass independent safety interlocks, protective stop, emergency stop or manual override.
- Define safe/degraded state for stale data, sensor failure, compute overload, power loss and communication loss.
- Analyse foreseeable misuse, human interaction, environmental exposure, battery/electrical hazards and recovery.
- Minimise collected data; define retention, access, local processing and deletion rules before field data collection.
- Use least privilege, dependency review, signed/reproducible artefacts where feasible, vulnerability tracking and secure update planning.
- Product-specific risk analysis and qualified review are required before physical operation.

## 7. Verification and validation plan

**Required test programme:** Offline hazard dataset and held-out routes; per-class perception and false-alert metrics; water-depth error only against measured reference; rider distraction/comprehension; vibration/rain/water ingress; braking/stability/powertrain safety reviewed by qualified specialists. No public-road testing without approval.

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
