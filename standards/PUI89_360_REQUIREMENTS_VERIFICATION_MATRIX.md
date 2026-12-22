# PUI89 360° Engineering — Requirements & Verification Matrix

**Document ID:** PUI89-360-RVM-001  
**Status:** PROPOSED — all criteria below require Founder/engineering review before approval.  
**Scope:** six products, twelve existing research topics. This document creates no new research topic and does not assert product conformity, certification, physical validation or readiness.

## 1. Rules of use

- A requirement is not approved merely because it appears here. Status starts at `PROPOSED`.
- Numerical limits are **TBD** unless explicitly supported by an approved product specification, applicable law or validated engineering analysis. Do not invent thresholds to make a row appear complete.
- Every test records configuration, conditions, method, tool/version, operator or responsible role, raw evidence location, SHA-256, result, deviations and review.
- Evidence classes: E0 rationale; E1 analytical/simulation; E2 bench/prototype; E3 independent field/environmental; E4 production/lifecycle. Evidence does not jump classes.
- Safety, cybersecurity and privacy are hard constraints. A weighted score cannot compensate for a critical failure.
- AI output, confidence or a research model is never the sole safety interlock, emergency alarm, braking/stability control or permission to enter a hazardous operating state.
- Any uncontrolled critical hazard, unsafe test condition, unknown safety-critical state, unresolved critical vulnerability, privacy breach or failed safety control = **HOLD / STOP**.
- Synthetic evidence and physical evidence are separate. No human annotation, manual label correction or AI pseudo-labels. Unsupported ground truth = UNKNOWN.

## 2. Status vocabulary

`PROPOSED → REVIEWED → APPROVED → IMPLEMENTED → VERIFIED → VALIDATED`

- **VERIFIED** means the specified requirement passed its defined verification method under recorded conditions.
- **VALIDATED** means evidence shows the system meets intended user needs in its declared operating context.
- **HOLD** means work or release cannot proceed until the stated blocker is resolved.
- **NOT TESTED** is not PASS. A code/document change is not a test result.

## 3. Common requirements

| ID | Requirement / measurable acceptance criterion | Verification method | Evidence / release rule |
|---|---|---|---|
| SYS-001 | Intended use, foreseeable misuse, users, environment, operating envelope and explicit non-goals are documented and version-controlled. | Requirements review; scenario walkthrough. | Approved use-case and boundary record; otherwise G1 HOLD. |
| SAFE-001 | All reasonably foreseeable hazards are identified, risk-estimated, and tracked; design first eliminates hazards, then uses safeguards, then warnings. | Structured hazard analysis (e.g. ISO 12100 where applicable); independent review. | Hazard log with residual-risk owner; no uncontrolled intolerable/critical hazard at release. |
| SAFE-002 | Each hazardous operating mode has a defined safe state, stop condition, restart condition and recovery procedure independent of AI confidence. | Fault-tree / failure-mode review; injected-fault test at later hardware gate. | E0/E1 design evidence first; E2+ evidence required before prototype operation/release as applicable. |
| SAFE-003 | Safety-critical sensing/control has identified independence, common-cause failure and single-fault assumptions; AI perception cannot silently bypass an interlock. | Architecture review; fault injection; independence analysis. | Trace to hazards and tests; unresolved dependency = HOLD. |
| CYB-001 | Assets, data flows, trust boundaries, interfaces, privileges, secrets and external dependencies are inventoried. | Threat-model review (STRIDE or equivalent); configuration inspection. | Versioned threat model and mitigation owners. |
| CYB-002 | Shipped software/firmware has a component inventory (SBOM), component provenance, license review and vulnerability assessment. | CycloneDX SBOM generation; OSV/other vulnerability scan; manual triage. | SBOM + scan timestamp + dispositions; unknown provenance or prohibited license = HOLD. |
| CYB-003 | Updates are authenticated, integrity-checked, recoverable and protected against downgrade/replay where relevant; failed updates enter a defined safe recovery state. | Design review; update/rollback tests on representative hardware. | E2+ test evidence before product release; no CI/Actions required for this policy. |
| CYB-004 | Secrets are not committed; credentials use least privilege and can be rotated/revoked. | Secret scan + repository/config review. | Findings triaged and remediated; exposed secret is rotated, not merely deleted from latest commit. |
| PRIV-001 | Each data item has a stated purpose, lawful basis/rights, minimisation rule, access policy, retention period and deletion method. | Data inventory and privacy review; deletion test. | Data lifecycle record; unapproved personal/sensitive data = HOLD. |
| PRIV-002 | Identity-free sensing remains identity-free in design and evaluation; unintended re-identification/leakage risks are assessed. | Threat/privacy review; leakage and access tests. | Documented leakage boundary and mitigation; no identity inference claim without explicit approval. |
| PERF-001 | Baseline workload, data split, model/configuration, target hardware, metrics and measurement procedure are fixed before optimisation. | Reproducibility review and repeated baseline run. | Baseline manifest and raw measurements; otherwise no performance-improvement claim. |
| PERF-002 | Optimisation does not exceed pre-approved regression tolerances for task quality, calibration, selective risk, UNKNOWN, latency, memory, energy or thermal limits. | Same-condition paired benchmark; repeated runs and uncertainty reporting. | Regression outside tolerance = HOLD and root-cause analysis. Tolerances are TBD until approved. |
| REL-001 | Failure modes, operating limits, degradation mechanisms, environmental exposures and maintenance assumptions are documented. | FMEA/FMECA; reliability review. | Risk-ranked failure register and verification plan. |
| REL-002 | Missing, stale, biased, drifting, saturated, contradictory or corrupted inputs are detected or conservatively handled; unsupported state is UNKNOWN. | Fault injection and boundary tests. | Fault matrix, detection/recovery evidence; unsafe false certainty = HOLD. |
| EFF-001 | Energy, compute, memory, storage, bandwidth, thermal load and material/cost metrics are measured on declared hardware when available. | Instrumented benchmark / lifecycle analysis. | Report measured values and uncertainty; do not infer physical energy from simulation. |
| REP-001 | Replaceable modules, diagnostics, service access, calibration-after-repair and repair instructions are defined. | Serviceability review; timed repair/recalibration test at E2+. | Repair record and post-repair verification. |
| SUS-001 | Materials, manufacturing, transport, operation, repair/reuse and end-of-life impacts are considered before environmental claims. | Lifecycle boundary review; LCA when justified. | No quantified green claim without a defensible method and evidence. |
| INT-001 | Interfaces declare units, coordinate frames, timestamps, validity/freshness, uncertainty, error states and version compatibility. | Interface contract review; interoperability tests. | Versioned interface specification and test vectors. |
| MFG-001 | Manufacturing release requires controlled BOM, critical-to-quality characteristics, supplier/provenance checks, inspection/test plan and traceability. | DFM/DFA/DFT review; pilot build and yield evidence. | E4 evidence required; concept CAD alone is not manufacturing readiness. |
| DATA-001 | Every dataset/file used for training has provenance, file-level commercial-use and AI-training rights, privacy review, transformation record and SHA-256. | Rights/provenance audit; hash verification. | Unclear rights or missing provenance = quarantine / no training. |
| DATA-002 | Ground truth is generated only from simulator state, geometry, physics, sensor measurements, deterministic rules or metadata. | Label-generation unit tests; invariants and leakage checks. | No human annotation, manual correction or AI pseudo-labels; unsupported = UNKNOWN. |
| EVID-001 | Every requirement links to hazard/threat, design control, experiment/test, evidence artifact and release gate. | Traceability audit. | Broken or missing critical trace = HOLD. |

## 4. Product-specific requirement links

Product-specific acceptance thresholds remain TBD until product architecture, target market, hardware and operating envelope are approved.

| ID | Product | Required verification focus | Linked research topics |
|---|---|---|---|
| CH-001 | Coconut Harvest AI | Boom/reach envelope, stability, exclusion zone, falling-object risk, independent stop/interlock, localisation-loss response, weather/ingress, tool guarding and service/calibration. AI cannot independently authorise cutting. | C01, C02 |
| SE-001 | PUI89 Sentinel | Fall/entrapment, terrain collapse, actuator force/torque/thermal envelope, battery, communication loss, emergency stop, safe recovery, water/heat/ingress and leg/joint endurance. | S01, S02 |
| HM-001 | AI HOME | False absence/presence consequences, independent certified alarms where required, sensor/network failure, local processing, privacy leakage/deletion, secure pairing, standby energy and replacement/calibration. | H01, H02 |
| NM-001 | AI NOMAD | Impact/drop/rolling durability, payload envelope, independent battery/thermal protection, fan/cooling failure, secure firmware recovery, event-data minimisation, repairability and energy per travel day. | N01, N02 |
| SUV-001 | PUI89 AI Global SUV | Driver authority, vehicle hazard analysis, functional-safety applicability, automotive cybersecurity, sensor time integrity, degraded modes, secure update/rollback, environmental durability and homologation pathway. | V01, V02 |
| SC-001 | AI Step-Through Scooter | Rider authority, braking/steering safety boundaries, closed-course test envelope, wet-road and visibility conditions, sensor faults, electrical/battery safety, secure update and post-repair calibration. AI estimate never authorises riding. | M01, M02 |

## 5. Existing 12-topic research traceability

These are research-level contributions only; they cannot establish whole-product safety or compliance.

| Topic ID | Research evidence to link | Additional safety/quality verification |
|---|---|---|
| C01 | Observable external appearance grouping; four observable bins only. | Illumination/OOD robustness, calibration, UNKNOWN; no maturity/readiness claim. |
| C02 | Multi-view geometric localization and reprojection residual. | Calibration perturbation, occlusion, timestamp skew, camera dropout and uncertainty. |
| S01 | Robot-specific terrain traversability under declared robot limits. | False-safe rate, sensor fault response, slope/step/clearance boundaries; no physical mobility claim without robot tests. |
| S02 | Vibration source attribution using gait/contact/terrain signals. | Fault injection, false alarm/miss, detection delay and UNKNOWN; not balance-loss prediction. |
| H01 | Identity-free occupancy inference. | False absence/presence, pet/visitor/occlusion, privacy leakage and sensor/network faults. |
| H02 | Multimodal home hazard evidence. | Correlated faults, freshness, sensor-health and independent alarm boundary; simulation rule is not a certified alarm. |
| N01 | Luggage handling-event reconstruction. | Clock/sensor faults, impact-event uncertainty; impact exposure is not damage proof. |
| N02 | Thermal RC residual cooling diagnosis. | Sensor fault/staleness, thermal-model sensitivity; simulation threshold is not a hardware protection limit. |
| V01 | Temporal road/water hazard state. | False-safe rate, held-out routes, sensor degradation; no autonomous-driving claim. |
| V02 | Asynchronous multimodal risk evidence. | Clock skew, spoof/duplicate/out-of-order data, modality dropout, selective risk and UNKNOWN. |
| M01 | Rider-view flood hazard assessment. | False-safe rate, visibility/edge uncertainty; no riding permission or image-depth claim from scalar features. |
| M02 | Two-wheel yaw anomaly under sensor faults. | IMU/wheel faults, friction mismatch, operating envelope; toy model is not validated vehicle dynamics. |

## 6. Verification record template

| Field | Required entry |
|---|---|
| Requirement ID / version | Stable ID and revision |
| Linked hazard / threat | Hazard or threat IDs; state if none with rationale |
| Test ID / method | Procedure, test level and pass/fail rule |
| Configuration | Hardware, firmware, model, dependencies, dataset/split, calibration |
| Conditions | Environment, workload, operating envelope, fault injection and seed |
| Measurement | Raw result, units, uncertainty, repetitions and deviations |
| Evidence | Artifact URI, SHA-256, date, tool/version |
| Outcome | PASS / FAIL / INCONCLUSIVE / NOT TESTED |
| Reviewer / owner | Responsible role and independent reviewer where required |
| Follow-up | Defect, corrective action, retest and closure evidence |

## 7. Release gates

- **G0 Research:** scope, claims, data rights and initial hazard boundary documented.
- **G1 Requirements:** every critical requirement has an owner, measurable criterion or explicit TBD blocker, verification method and trace.
- **G2 Design:** high-risk hazards/threats have reviewed controls; safe state and security/privacy architecture defined.
- **G3 Simulation:** simulator/ground-truth integrity and reproducibility checked; simulation claims bounded.
- **G4 Prototype:** safe test procedure, physical stop controls, configuration and competent supervision established before energising/moving hardware.
- **G5 Verification/Validation:** critical requirements pass at the required evidence class; residual risk formally accepted by authorised owner.
- **G6 Manufacturing:** controlled BOM, supplier, inspection, process and traceability evidence.
- **G7 Operation:** monitoring, incident, maintenance, secure patch and vulnerability response processes operational.
- **G8 End of Life:** data sanitisation, battery/material handling, disassembly and support sunset defined.

**Current state:** PROPOSED template only. No requirements have been approved or verified by this document.
