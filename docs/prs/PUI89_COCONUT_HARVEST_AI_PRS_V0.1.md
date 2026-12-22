# Product Requirements Specification (PRS) — Coconut Harvest AI

**Document ID:** PUI89-P01-PRS-001  
**Version:** 0.1  
**Date:** 3 December 2026  
**Status:** Proposed — owner and engineering review required  
**Product portfolio:** One of exactly six active PUI89 products  
**Authority:** Requirements baseline only. This document does not approve procurement, construction, physical operation, deployment, certification or release.

> **Evidence and truth rule:** All numeric AI thresholds below are provisional research acceptance targets, not measured results or safety guarantees. Physical performance limits marked TBD must be derived from the selected configuration, hazard analysis and approved test protocol. No prototype or validation is claimed.

## 1. Purpose and product intent

**Mission:** Analyse real orchard imagery and video to assess coconut maturity and support human-reviewed harvesting decisions. The mechanical direction is a crane/arm-style system; tree climbing is excluded.

**Intended users:** Coconut growers, orchard operators, agricultural experts, harvesting teams and system maintainers.

**Operating domain:** Outdoor coconut orchards; variable tree height, canopy occlusion, natural grass/weeds, varied weather and illumination. Dataset coverage target: measured tree/canopy heights 0–30 m where safely obtainable; an initial measured 0–20 m subset is acceptable. Camera-to-target distance must be a separate field.

**In scope:** Four maturity classes (Young Green, Mature Green, Yellow, Brown); tree/crown/bunch/fruit detection; visible-fruit counting; bunch association; image-quality checks; uncertainty and human-reviewed harvest recommendation. No autonomous cutting, tree climbing or validated reach is implied.

**Out of scope:** Any capability not explicitly listed above; unsupported autonomous operation; safety-critical control by an AI model; unapproved data acquisition, purchases, deployment or external transfer.

## 2. Product outputs and system boundary

**Expected outputs:** Maturity class and calibrated confidence/uncertainty; detected fruit/bunch regions; visible count with occlusion caveat; image-quality flags; provenance and review status; human-readable rationale.

The product is a bounded AI-enabled system. Perception and reasoning modules may estimate, classify or propose. Independent deterministic safety mechanisms and the human operator/rider/driver retain the relevant authority. Shared AI Core contracts may be reused, but product-specific requirements, hazard controls and acceptance tests remain separate.

## 3. Functional requirements

Each requirement is individually traceable. “Provisional target” values require owner approval before being frozen as a test gate.

| Requirement ID | Requirement | Verification and proposed acceptance |
|---|---|---|
| **CH-REQ-001** — Four-class maturity classification | Return one of Young Green, Mature Green, Yellow, Brown, or abstain/needs-review for every in-scope labelled fruit. | Locked, orchard/site-separated test set; report per-class precision/recall/F1, macro-F1 and confusion matrix. Provisional target macro-F1 ≥0.85 and recall ≥0.80 for each class; owner approval required. |
| **CH-REQ-002** — Human review and abstention | Expose uncertainty and allow abstention when fruit is occluded, image quality is poor or evidence is ambiguous. | Test defined low-quality/occlusion subsets; verify abstention rate and risk-coverage curve. No forced class output for configured rejection cases. |
| **CH-REQ-003** — Tree, crown, bunch and fruit localisation | Detect and associate tree/crown/bunch/visible fruit where annotated. | Report AP50 and per-class recall on held-out orchards; provisional AP50 ≥0.80 for agreed classes. Annotation protocol and minimum object size TBD. |
| **CH-REQ-004** — Visible-fruit counting | Count only visible fruit and disclose occlusion; do not infer hidden fruit as observed. | Report MAE, count bias and exact-count rate by occlusion/distance band. Numeric threshold TBD after baseline annotation study. |
| **CH-REQ-005** — Height and distance provenance | Store measured tree/canopy height separately from camera-to-target distance, with method and uncertainty. | 100% of records used for metric-height claims include measurement method, units, reference and provenance; unmeasured values are null/TBD. |
| **CH-REQ-006** — Harvest recommendation boundary | Present a human-reviewed assessment; do not actuate a cutting tool based solely on AI output. | Interface test confirms explicit human confirmation and no direct AI-to-cutter command path. |
| **CH-REQ-007** — Dataset integrity | Preserve source, licence, consent/privacy review, orchard/tree/session IDs and annotation revisions. | 100% of candidate training/evaluation assets have a rights/provenance record before use; group-aware split and leakage audit recorded. |

## 4. Non-functional requirements

Local-first inference is preferred. Target latency, memory, power and environmental limits are TBD until the compute platform, camera and deployment envelope are specified.

All runtime budgets (latency, throughput, RAM/VRAM, power, thermal, battery life, noise, dimensions and ingress protection) must be measured on an identified configuration. Until then they remain TBD, not assumed capabilities.

## 5. Hardware, materials and interfaces

RGB camera/lens/lighting; optional calibrated depth/LiDAR only with justification; edge compute/storage; calibration and range-measurement tools; crane/arm structure, actuator, brakes/holding, end-effector, guards, emergency stop and exclusion-zone design. Exact parts, reach, payload, materials and suppliers are TBD and subject to origin/licence checks.

For each proposed component record manufacturer, exact part number/revision, country of manufacture with documentary evidence, datasheet, electrical/mechanical interfaces, mass, power, thermal/environmental limits, supplier, dated price/lead time if known, licence/security dependencies and alternatives. Unknowns remain TBD. No purchase or supplier commitment is authorised.

## 6. Safety, privacy and security requirements

**Initial hazard themes:** Falling fruit/tools; moving arm and pinch/cut zones; work at height; people/animals entering work zone; incorrect maturity advice; unstable ground; weather/electrical exposure. Independent interlocks, guarded motion, emergency stop and human-controlled operation required.

Mandatory controls:
- AI output cannot bypass independent safety interlocks, protective stop, emergency stop or manual override.
- Define safe/degraded state for stale data, sensor failure, compute overload, power loss and communication loss.
- Analyse foreseeable misuse, human interaction, environmental exposure, battery/electrical hazards and recovery.
- Minimise collected data; define retention, access, local processing and deletion rules before field data collection.
- Use least privilege, dependency review, signed/reproducible artefacts where feasible, vulnerability tracking and secure update planning.
- Product-specific risk analysis and qualified review are required before physical operation.

## 7. Verification and validation plan

**Required test programme:** Expert-adjudicated four-class benchmark; orchard/site holdout; height and distance strata; count/association evaluation; image-quality and OOD tests; crane/arm simulation; hazard review before any bench movement. Physical reach/payload criteria TBD after mechanical design and risk assessment.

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
