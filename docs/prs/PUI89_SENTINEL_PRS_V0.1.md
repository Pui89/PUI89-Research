# Product Requirements Specification (PRS) — PUI89 Sentinel — All-Terrain Inspection Robot Dog

**Document ID:** PUI89-P02-PRS-001  
**Version:** 0.1  
**Date:** 3 December 2026  
**Status:** Proposed — owner and engineering review required  
**Product portfolio:** One of exactly six active PUI89 products  
**Authority:** Requirements baseline only. This document does not approve procurement, construction, physical operation, deployment, certification or release.

> **Evidence and truth rule:** All numeric AI thresholds below are provisional research acceptance targets, not measured results or safety guarantees. Physical performance limits marked TBD must be derived from the selected configuration, hazard analysis and approved test protocol. No prototype or validation is claimed.

## 1. Purpose and product intent

**Mission:** Provide supervised quadruped inspection, situational awareness and traceable evidence capture in authorised industrial, infrastructure, logistics and selected outdoor environments.

**Intended users:** Industrial inspection operators, infrastructure/site managers, safety supervisors and robot maintainers.

**Operating domain:** Controlled indoor/outdoor inspection routes with explicitly bounded terrain, slope, step, weather, lighting, communications and human proximity. No hazardous-area autonomy is assumed.

**In scope:** Terrain/ground perception; obstacle/person/vehicle detection; localisation/mapping; inspection-event capture; sensor-health monitoring; operator-directed route proposals. Narcotics, X-ray and forensic screening are excluded.

**Out of scope:** Any capability not explicitly listed above; unsupported autonomous operation; safety-critical control by an AI model; unapproved data acquisition, purchases, deployment or external transfer.

## 2. Product outputs and system boundary

**Expected outputs:** Operator-visible map/pose with uncertainty; detected obstacle and terrain labels; event/evidence records; robot health and degraded-state alerts; route/task proposal requiring operator authority.

The product is a bounded AI-enabled system. Perception and reasoning modules may estimate, classify or propose. Independent deterministic safety mechanisms and the human operator/rider/driver retain the relevant authority. Shared AI Core contracts may be reused, but product-specific requirements, hazard controls and acceptance tests remain separate.

## 3. Functional requirements

Each requirement is individually traceable. “Provisional target” values require owner approval before being frozen as a test gate.

| Requirement ID | Requirement | Verification and proposed acceptance |
|---|---|---|
| **SE-REQ-001** — Terrain classification | Classify agreed ground/terrain categories and expose unknown/uncertain regions. | Held-out site/route benchmark; report per-class macro-F1 and confusion matrix. Provisional macro-F1 ≥0.85; class taxonomy and dataset size TBD. |
| **SE-REQ-002** — Obstacle perception | Detect agreed obstacle/person/vehicle classes within sensor coverage. | Report per-class AP50, recall by object size/range/lighting and missed-critical-case review. Provisional recall ≥0.90 on defined test set; not a safety guarantee. |
| **SE-REQ-003** — Localisation and mapping | Publish timestamped pose/map with coordinate frame, confidence and stale-data status. | Measure trajectory error and map consistency against surveyed reference; numeric limits TBD after sensor/compute selection. |
| **SE-REQ-004** — Inspection evidence | Attach timestamp, location/pose, sensor source and operator review to each inspection event. | 100% of exported events include mandatory provenance fields; missing fields are flagged. |
| **SE-REQ-005** — Degraded sensing | Detect sensor dropout, occlusion, stale timestamps and localisation-confidence loss. | Fault injection verifies alert and transition to product-defined safe/degraded state; exact response defined by hazard analysis. |
| **SE-REQ-006** — Human authority | Require operator authorisation for mission start and any action beyond bounded low-risk motion. | Interface and integration review confirms AI route proposal cannot bypass independent safety supervisor, emergency stop or manual control. |
| **SE-REQ-007** — Operating envelope | Prevent claims or task execution outside approved terrain/weather/slope/step limits. | Every test report states the tested envelope; all uncharacterised conditions are marked unsupported. |

## 4. Non-functional requirements

Latency, runtime, payload, slope, step height, speed, ingress rating and communication range are TBD until exact platform and sensor configuration are selected and tested.

All runtime budgets (latency, throughput, RAM/VRAM, power, thermal, battery life, noise, dimensions and ingress protection) must be measured on an identified configuration. Until then they remain TBD, not assumed capabilities.

## 5. Hardware, materials and interfaces

Quadruped frame/joints/actuators/drives; foot/contact sensing; RGB/depth/360° LiDAR/thermal/IMU/GNSS as justified; compute, battery/BMS, communications, emergency stop, watchdog and enclosure. All components require exact part and country-of-origin evidence.

For each proposed component record manufacturer, exact part number/revision, country of manufacture with documentary evidence, datasheet, electrical/mechanical interfaces, mass, power, thermal/environmental limits, supplier, dated price/lead time if known, licence/security dependencies and alternatives. Unknowns remain TBD. No purchase or supplier commitment is authorised.

## 6. Safety, privacy and security requirements

**Initial hazard themes:** Fall/rollover; pinch/crush at joints; traction loss; edges/stairs; moving vehicles; water/dust/heat; battery/thermal events; sensor occlusion; localisation/communication loss. Safety supervisor must be independent of AI.

Mandatory controls:
- AI output cannot bypass independent safety interlocks, protective stop, emergency stop or manual override.
- Define safe/degraded state for stale data, sensor failure, compute overload, power loss and communication loss.
- Analyse foreseeable misuse, human interaction, environmental exposure, battery/electrical hazards and recovery.
- Minimise collected data; define retention, access, local processing and deletion rules before field data collection.
- Use least privilege, dependency review, signed/reproducible artefacts where feasible, vulnerability tracking and secure update planning.
- Product-specific risk analysis and qualified review are required before physical operation.

## 7. Verification and validation plan

**Required test programme:** Terrain and obstacle benchmark; surveyed localisation/map tests; controlled slope/step/stability tests; stop-distance and recovery evaluation; sensor/network/battery fault injection; emergency-stop validation under an approved safety plan.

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
