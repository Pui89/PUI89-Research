# Product Requirements Specification (PRS) — PUI89 AI NOMAD — Compact Four-Wheel Mobile Assistant

**Document ID:** PUI89-P04-PRS-001  
**Version:** 0.1  
**Date:** 3 December 2026  
**Status:** Proposed — owner and engineering review required  
**Product portfolio:** One of exactly six active PUI89 products  
**Authority:** Requirements baseline only. This document does not approve procurement, construction, physical operation, deployment, certification or release.

> **Evidence and truth rule:** All numeric AI thresholds below are provisional research acceptance targets, not measured results or safety guarantees. Physical performance limits marked TBD must be derived from the selected configuration, hazard analysis and approved test protocol. No prototype or validation is claimed.

## 1. Purpose and product intent

**Mission:** Provide discreet, user-directed outdoor/mobile assistance in a premium upright suitcase-style form with four integrated wheels and a retractable telescopic handle.

**Intended users:** Adults requiring a mobile assistant for personal items or guided movement, operators and service technicians.

**Operating domain:** User-supervised indoor/outdoor paths with defined surface, slope, curb, weather, crowd and speed limits. No autonomous following or unsupervised public operation.

**In scope:** Four-wheel mobile platform; terrain/surface and obstacle perception; wheel/motion anomaly cues; user-directed route context; local warning and safe-stop proposal. Not a quadruped, bodyguard or ordinary travel luggage.

**Out of scope:** Any capability not explicitly listed above; unsupported autonomous operation; safety-critical control by an AI model; unapproved data acquisition, purchases, deployment or external transfer.

## 2. Product outputs and system boundary

**Expected outputs:** Obstacle/terrain warnings; motion/tilt/slip status where sensors exist; user-directed route cue; battery/system status; manual stop and recovery information.

The product is a bounded AI-enabled system. Perception and reasoning modules may estimate, classify or propose. Independent deterministic safety mechanisms and the human operator/rider/driver retain the relevant authority. Shared AI Core contracts may be reused, but product-specific requirements, hazard controls and acceptance tests remain separate.

## 3. Functional requirements

Each requirement is individually traceable. “Provisional target” values require owner approval before being frozen as a test gate.

| Requirement ID | Requirement | Verification and proposed acceptance |
|---|---|---|
| **NM-REQ-001** — Form factor | Use an upright suitcase-style body, four integrated wheels and retractable telescopic handle. | Design review and dimensional CAD inspection confirm four-wheel architecture and retractable handle; final dimensions TBD. |
| **NM-REQ-002** — Terrain and surface perception | Classify agreed surfaces including smooth floor, pavement, rough ground, ramps, transitions and wet surfaces represented in test data. | Held-out surface benchmark; report per-class precision/recall/F1. Provisional macro-F1 ≥0.85. |
| **NM-REQ-003** — Obstacle awareness | Detect agreed obstacles/persons within the calibrated sensor field of view. | Report recall by object size, distance and lighting; target threshold and minimum detection range TBD from measured speed/braking. |
| **NM-REQ-004** — Motion anomaly awareness | Detect wheel jam, slip or tilt only when suitable sensors and validated signals are installed. | Fault-injection tests measure detection delay and missed events; thresholds TBD after drivetrain/sensor selection. |
| **NM-REQ-005** — Handle and payload integrity | Define payload, handle load, extension and fatigue limits before hardware release. | CAD/structural analysis and physical load/fatigue test against owner-approved values; values TBD. |
| **NM-REQ-006** — Manual authority and safe stop | User can stop/override; AI cannot autonomously initiate public-space travel or follow a person. | Interface/integration test verifies manual stop priority and no autonomous-follow feature in baseline scope. |
| **NM-REQ-007** — Mass and stability | Treat approximately 7 kg target and 10 kg maximum as proposed design constraints only. | Weigh final configured prototype and test stability across approved payload/handle positions; pass values TBD. |

## 4. Non-functional requirements

Target mass approximately 7 kg, maximum 10 kg are proposed, not measured. Dimensions, payload, runtime, speed, noise, curb/step capacity, slope and ingress rating TBD.

All runtime budgets (latency, throughput, RAM/VRAM, power, thermal, battery life, noise, dimensions and ingress protection) must be measured on an identified configuration. Until then they remain TBD, not assumed capabilities.

## 5. Hardware, materials and interfaces

Four-wheel chassis, wheels/tyres, drive motors/gearbox/controllers, brake/holding mechanism, telescopic handle/grip, RGB/depth/IMU/odometry as justified, compute, battery/BMS, guards and enclosure. Deep Navy with restrained Electric Cyan; safety indicators must remain legible.

For each proposed component record manufacturer, exact part number/revision, country of manufacture with documentary evidence, datasheet, electrical/mechanical interfaces, mass, power, thermal/environmental limits, supplier, dated price/lead time if known, licence/security dependencies and alternatives. Unknowns remain TBD. No purchase or supplier commitment is authorised.

## 6. Safety, privacy and security requirements

**Initial hazard themes:** Tip-over under changing payload; wheel slip/jam; pedestrian collision; handle failure/pinch; slope rollaway; battery/charging faults; sensor blind spots; public-space accessibility constraints.

Mandatory controls:
- AI output cannot bypass independent safety interlocks, protective stop, emergency stop or manual override.
- Define safe/degraded state for stale data, sensor failure, compute overload, power loss and communication loss.
- Analyse foreseeable misuse, human interaction, environmental exposure, battery/electrical hazards and recovery.
- Minimise collected data; define retention, access, local processing and deletion rules before field data collection.
- Use least privilege, dependency review, signed/reproducible artefacts where feasible, vulnerability tracking and secure update planning.
- Product-specific risk analysis and qualified review are required before physical operation.

## 7. Verification and validation plan

**Required test programme:** CAD/form-factor inspection; mass/dimension/payload and handle load/fatigue tests; static/dynamic stability; surface-specific traction/slip/braking/stopping; obstacle perception; fault injection; supervised operating-envelope review.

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


## Proposed requirement addition — 360° area-risk indicator and emergency SOS signaling

**Status: PROPOSED; owner approval of the concept does not mean implementation or verification.**

- **NOMAD-SAFE-360-01:** Assess the surrounding environment relative to the wearer, separately by direction, using only sensors whose health and coverage are supported by evidence. A 360° design target is not a verified 360° coverage claim.
- **NOMAD-SAFE-360-02:** Support a configurable scan radius. Numerical range and thresholds remain TBD until sensor characterization, hazard analysis and testing.
- **NOMAD-SAFE-360-03:** Display five ordered evidence-based risk levels on a backpack-mounted light bar. Preserve directional risk; do not average away a high-risk sector.
- **NOMAD-SAFE-360-04:** Display a distinct **UNKNOWN** state when evidence is insufficient, sensors are faulty/unavailable, data conflict, or a sector is not observed. Never show green merely because data are missing. Display confidence and last-update time where practical.
- **NOMAD-SAFE-360-05:** In physical camera-off mode, continue only with permitted non-camera sensors and show UNKNOWN for sectors where evidence is insufficient.
- **NOMAD-SOS-01:** Provide an owner-controlled SOS message over a legally permitted, compatible route (provisioned LoRaWAN gateway, cellular network, or supported satellite SOS service).
- **NOMAD-SOS-02:** Do not assume police, military or rescue services can receive ordinary LoRa transmissions. Any responder connection requires a compatible receiving service or formally authorized agency integration. Do not transmit on restricted agency frequencies without approval.
- **NOMAD-SOS-03:** Share location only with explicit owner consent or a separately reviewed lawful emergency policy. Minimize and authenticate transmitted data.
- **NOMAD-SOS-04:** Show distinct transmitting, sent-to-network, receiver-acknowledged and failed/no-acknowledgement states. Never imply help has been dispatched without verified confirmation.
- **NOMAD-SOS-05:** Test network/gateway outage, packet loss, stale location, low battery, interference, spoofing/replay, duplicate messages, acknowledgement timeout and recovery. No test has yet been performed.

**Evidence:** All additions are **PROPOSED / DOCUMENTED** only. Radio hardware, frequency approvals, agency integration, firmware, prototype and field verification are **NOT YET IMPLEMENTED / VERIFIED / TESTED**. No emergency response is guaranteed.
