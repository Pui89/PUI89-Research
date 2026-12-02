# Product Requirements Specification (PRS) — PUI89 AI Global SUV

**Document ID:** PUI89-P05-PRS-001  
**Version:** 0.1  
**Date:** 3 December 2026  
**Status:** Proposed — owner and engineering review required  
**Product portfolio:** One of exactly six active PUI89 products  
**Authority:** Requirements baseline only. This document does not approve procurement, construction, physical operation, deployment, certification or release.

> **Evidence and truth rule:** All numeric AI thresholds below are provisional research acceptance targets, not measured results or safety guarantees. Physical performance limits marked TBD must be derived from the selected configuration, hazard analysis and approved test protocol. No prototype or validation is claimed.

## 1. Purpose and product intent

**Mission:** Provide driver-facing, advisory-only road and environmental intelligence in a five-door, five-seat global SUV concept. The driver retains steering, throttle and braking authority.

**Intended users:** Drivers, vehicle occupants, fleet/service operators and automotive engineering teams.

**Operating domain:** Road environments defined by vehicle programme, market and sensor fitment. Public-road deployment and vehicle-control integration are out of scope for this PRS.

**In scope:** Road-user/obstacle detection; road/lane/free-space context; temporal hazard prediction; flood/water-on-road awareness where measurable; driver alerts and diagnostics. No autonomous steering, throttle or braking.

**Out of scope:** Any capability not explicitly listed above; unsupported autonomous operation; safety-critical control by an AI model; unapproved data acquisition, purchases, deployment or external transfer.

## 2. Product outputs and system boundary

**Expected outputs:** Timestamped advisory warnings with hazard type, location/context, confidence/uncertainty, sensor health and clear driver responsibility.

The product is a bounded AI-enabled system. Perception and reasoning modules may estimate, classify or propose. Independent deterministic safety mechanisms and the human operator/rider/driver retain the relevant authority. Shared AI Core contracts may be reused, but product-specific requirements, hazard controls and acceptance tests remain separate.

## 3. Functional requirements

Each requirement is individually traceable. “Provisional target” values require owner approval before being frozen as a test gate.

| Requirement ID | Requirement | Verification and proposed acceptance |
|---|---|---|
| **SUV-REQ-001** — Road-user and obstacle perception | Detect agreed classes: vehicles, pedestrians, cyclists, motorcycles, animals, roadworks and obstacles. | Report per-class AP/precision/recall and range/lighting/weather strata. Provisional recall ≥0.90 on defined offline test set; not a safety claim. |
| **SUV-REQ-002** — Road/lane context | Estimate lane/road-edge/free-space only within validated sensor and road-marking conditions. | Report lane/road-edge metrics and condition-specific failures; metric thresholds TBD after sensor and dataset selection. |
| **SUV-REQ-003** — Temporal hazard prediction | Track road users and estimate short-horizon hazard state with uncertainty. | Report tracking metrics, event precision/recall, lead time and false alerts per distance/time; numeric targets TBD after baseline. |
| **SUV-REQ-004** — Flood/water evidence | Estimate water depth only when sensor configuration and measured ground truth support metric estimation. | Report MAE/RMSE, bias and uncertainty by water/road conditions; no numeric target until a validated reference protocol exists. |
| **SUV-REQ-005** — Advisory-only authority | AI must not command steering, throttle or braking; warnings must not imply guaranteed safety. | Architecture/interface audit and negative integration tests verify absence of vehicle-control command path. |
| **SUV-REQ-006** — Driver HMI | Present prioritised, comprehensible alerts without unacceptable distraction. | Human-factors study measures comprehension, reaction and distraction using approved protocol; acceptance thresholds TBD. |
| **SUV-REQ-007** — Sensor health and degradation | Detect occlusion, calibration drift, sensor dropout, timestamp faults and disagreement. | Fault-injection tests verify warning/degraded status and no unsupported confidence output. |

## 4. Non-functional requirements

Vehicle architecture, RWD/AWD, Full HEV and 700 mm wading depth are research preferences only, not validated specifications. Automotive latency, environmental, EMC, cybersecurity and functional-safety targets require qualified vehicle engineering.

All runtime budgets (latency, throughput, RAM/VRAM, power, thermal, battery life, noise, dimensions and ingress protection) must be measured on an identified configuration. Until then they remain TBD, not assumed capabilities.

## 5. Hardware, materials and interfaces

Camera/radar/LiDAR/ultrasonic/IMU/GNSS candidates; automotive compute, power conditioning, thermal protection, secure vehicle-network gateway and driver HMI. No part or vehicle platform selected; high-voltage and crashworthiness work require qualified specialists.

For each proposed component record manufacturer, exact part number/revision, country of manufacture with documentary evidence, datasheet, electrical/mechanical interfaces, mass, power, thermal/environmental limits, supplier, dated price/lead time if known, licence/security dependencies and alternatives. Unknowns remain TBD. No purchase or supplier commitment is authorised.

## 6. Safety, privacy and security requirements

**Initial hazard themes:** Driver over-reliance/distraction; incorrect road/flood warnings; sensor degradation; cyber compromise; high-voltage/thermal hazards; unintended vehicle control. AI is advisory-only and isolated from actuation.

Mandatory controls:
- AI output cannot bypass independent safety interlocks, protective stop, emergency stop or manual override.
- Define safe/degraded state for stale data, sensor failure, compute overload, power loss and communication loss.
- Analyse foreseeable misuse, human interaction, environmental exposure, battery/electrical hazards and recovery.
- Minimise collected data; define retention, access, local processing and deletion rules before field data collection.
- Use least privilege, dependency review, signed/reproducible artefacts where feasible, vulnerability tracking and secure update planning.
- Product-specific risk analysis and qualified review are required before physical operation.

## 7. Verification and validation plan

**Required test programme:** Rights-cleared offline replay; per-class detection/tracking; hazard lead time and false-alert rate; flood depth only against measured references; night/glare/rain/domain-shift and sensor-fault tests; HMI human-factors evaluation. No public-road testing without separate approval and qualified review.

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
