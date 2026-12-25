# PUI89 360° Engineering — Product Hazard, Threat & Risk Register

**Document ID:** PUI89-360-RISK-001  
**Status:** PROPOSED starter register — not a completed risk assessment.  
**Scope:** six PUI89 products and their supporting software, AI, data, hardware and supply chain.

## 1. Mandatory use rules

- Entries below are hazard/threat prompts for analysis, **not confirmed product hazards, likelihood estimates or residual-risk decisions**.
- Initial severity, likelihood, exposure, detectability and risk acceptability are **NOT ASSESSED**. Do not invent numeric scores.
- Assess intended use, foreseeable misuse, operating environment, users, maintenance, foreseeable single faults and common-cause failures.
- Prefer elimination/inherently safer design, then engineered safeguards, then warnings/instructions. AI confidence is not a safety control.
- Identify a named accountable risk owner and independent reviewer before approving any safety-critical control.
- Unresolved critical hazard, unsafe test setup, missing safety-critical input, unverified stop function, unresolved critical vulnerability, unclear data rights or privacy breach = **HOLD**.
- Record rejected/failed controls and residual risks; never delete inconvenient findings.
- Re-open the assessment after changes to product architecture, model, data, firmware, hardware, supplier, use case, operating envelope or target market.

## 2. Risk record fields

| Field | Required content |
|---|---|
| Risk ID / revision | Stable identifier; preserve history |
| Product / subsystem | Product and affected function |
| Hazard or threat | Source, hazardous situation, consequence, or security abuse case |
| Trigger / conditions | Operating context and foreseeable fault conditions |
| Affected people/assets/data | User, bystander, property, system, dataset or credential |
| Existing controls | Only controls actually implemented and evidenced |
| Initial risk | Severity / likelihood / exposure / detectability — NOT ASSESSED until reviewed |
| Required treatment | Eliminate, reduce, isolate, detect, recover, or accept with authority |
| Verification | Test ID, method, conditions and acceptance criterion |
| Residual risk | NOT ASSESSED until controls are verified |
| Owner / reviewer | Named accountable roles |
| Evidence | URI, revision, timestamp, tool/version, SHA-256 |
| Status | PROPOSED / OPEN / TREATING / VERIFY / HOLD / CLOSED |

## 3. Cross-portfolio risk prompts

| ID | Area | Risk prompt to assess | Minimum treatment evidence |
|---|---|---|---|
| X-SAFE-01 | Physical safety | Unexpected motion, stored energy, sharp/hot parts, pinch/crush, falling or unstable equipment. | Hazard analysis, safe-state definition, guarding/interlock design and controlled verification. |
| X-SAFE-02 | AI-dependent decision | Incorrect, overconfident, stale or out-of-distribution output influences a safety-relevant action. | Clear authority boundary, uncertainty/UNKNOWN behaviour, independent protective control and fault tests. |
| X-REL-01 | Sensor/system faults | Missing, stale, drifting, biased, saturated, miscalibrated, contradictory or disconnected inputs. | Fault-detection matrix, conservative degraded mode, recovery and regression evidence. |
| X-CYB-01 | Unauthorised access | Compromised account, device, interface, update channel or exposed credential. | Threat model, least privilege, authenticated access, secret handling and recovery tests. |
| X-CYB-02 | Software supply chain | Vulnerable, malicious, counterfeit, abandoned or license-incompatible dependency. | Provenance, SBOM, license review, vulnerability triage and pinned dependency record. |
| X-CYB-03 | Update failure | Interrupted, unauthenticated, corrupted or incompatible update leaves unsafe/inoperable state. | Signed/authenticated update design, rollback/recovery and version-compatibility tests. |
| X-PRIV-01 | Privacy | Unnecessary collection, inference, retention, disclosure or re-identification of people. | Data minimisation, purpose/rights review, access control, retention/deletion and leakage tests. |
| X-DATA-01 | Dataset/model rights | Training or commercial use exceeds file-level rights or provenance is unclear. | Quarantine until provenance, commercial-use and AI-training rights are documented per file/model. |
| X-SUP-01 | Supply-chain origin | Hardware, compute, model, platform or component violates PUI89 origin/control restrictions. | Supplier ownership/control screening, country-of-origin and component/model/cloud provenance. |
| X-OPS-01 | Human factors | Confusing status, alarm fatigue, unclear override, inaccessible service or misleading AI wording. | Use-case review, representative usability tests and unambiguous UNKNOWN/stop messaging. |
| X-LIFE-01 | Lifecycle | Battery/material, repair, disposal, unsupported software or data remains at end of service. | Service, secure decommissioning, data sanitisation and material/battery handling plan. |

## 4. Product-specific starter hazard registers

These entries are prompts only. No severity or likelihood is assigned.

### Coconut Harvest AI

| ID | Hazard / threat prompt | Required control and verification direction |
|---|---|---|
| CH-H01 | Boom/tool movement or loss of stability could injure a person or damage property. | Define reach/load/stability envelope; assess exclusion zone, guarding, independent stop and controlled motion tests. |
| CH-H02 | Occlusion, calibration drift or localization loss could place a tool incorrectly. | AI/localisation cannot independently authorise cutting; test calibration, occlusion, dropout, stop and recovery. |
| CH-H03 | Weather, dust, water, vibration or wear degrades sensing or mechanisms. | Define environmental envelope; verify ingress, vibration, inspection and recalibration needs. |
| CH-H04 | Harvest-area data or device access is exposed or altered. | Minimise data, authenticate interfaces, protect updates and audit access. |

### PUI89 Sentinel

| ID | Hazard / threat prompt | Required control and verification direction |
|---|---|---|
| SE-H01 | Fall, entrapment, terrain collapse or unexpected locomotion affects people, robot or property. | Define operating envelope, safe stop/recovery, remote stop and supervised controlled tests. |
| SE-H02 | Actuator, joint, battery or power subsystem overheats or fails. | Define hardware protection and thermal limits; perform component-level bench/endurance tests before field use. |
| SE-H03 | Communication, localization or sensor loss creates unsafe degraded behaviour. | Define loss-of-link safe state and manual recovery; inject faults in simulation and controlled bench tests. |
| SE-H04 | Remote interface, firmware or telemetry is accessed or manipulated without authorisation. | Threat model, authenticated control, least privilege, secure updates and event logging. |

### AI HOME

| ID | Hazard / threat prompt | Required control and verification direction |
|---|---|---|
| HM-H01 | False absence/presence or hazard inference causes inappropriate reliance or missed response. | AI is advisory; retain independent certified alarms where required; test false absence/presence and correlated faults. |
| HM-H02 | Sensor/network outage, stale values or correlated failures hide a hazardous condition. | Health/freshness checks, explicit UNKNOWN and independent alarm pathways; fault-injection tests. |
| HM-H03 | Home occupancy or sensor data reveals household routines or personal information. | Identity-free design, local processing where feasible, minimised retention, deletion and privacy leakage tests. |
| HM-H04 | Pairing, account or device compromise permits unauthorised access. | Secure pairing, least privilege, protected secrets, update/recovery and access review. |

### AI NOMAD

| ID | Hazard / threat prompt | Required control and verification direction |
|---|---|---|
| NM-H01 | Drop, impact, wheel/handle failure or overload causes injury or property damage. | Declare payload/operating envelope; perform controlled structural, rolling and drop tests when hardware exists. |
| NM-H02 | Thermal/cooling fault or battery failure creates overheating risk. | Independent hardware thermal/battery protection; AI thermal residual is diagnostic only; test protection separately. |
| NM-H03 | Event inference is misrepresented as proof of damage or mishandling. | Bound claims; show uncertainty and distinguish detected event from confirmed damage. |
| NM-H04 | Firmware, travel-event or device data is exposed or altered. | Secure update/recovery, minimal event data, authenticated interfaces and deletion controls. |

### PUI89 AI Global SUV

| ID | Hazard / threat prompt | Required control and verification direction |
|---|---|---|
| SUV-H01 | Driver or operator over-relies on advisory hazard estimates. | Preserve driver authority; no autonomous-control claim; clear limitations and human-factors validation. |
| SUV-H02 | Sensor timing, calibration, dropout or spoofing corrupts hazard evidence. | Time integrity, sensor health, degraded mode, UNKNOWN and fault-injection verification. |
| SUV-H03 | Vehicle software/update compromise affects safety-related functions. | Applicability review for automotive functional safety/cybersecurity; secure update and rollback evidence. |
| SUV-H04 | Environmental, electrical or mechanical failure exceeds declared operating limits. | Vehicle-level hazard analysis, environmental and durability verification by qualified parties. |

### AI Step-Through Scooter

| ID | Hazard / threat prompt | Required control and verification direction |
|---|---|---|
| SC-H01 | Rider over-relies on flood or stability estimates. | Rider retains control; AI never authorises riding or replaces braking/stability protections. |
| SC-H02 | Sensor fault or model error produces false-safe road/stability indication. | Explicit UNKNOWN, conservative advisory boundary and controlled fault testing. |
| SC-H03 | Braking, steering, electrical or battery failure creates physical risk. | Define design limits and independent protective mechanisms; qualified closed-course and electrical safety tests. |
| SC-H04 | Firmware or connected-device compromise changes settings or exposes data. | Authenticated updates, rollback/recovery, least privilege and privacy review. |

## 5. Closure criteria

A risk may be marked CLOSED only when:
1. The scenario and affected product configuration are bounded.
2. Treatment is implemented and independently reviewed where risk warrants.
3. The verification method and acceptance criterion were defined before testing.
4. Results and raw evidence are retained with configuration and SHA-256.
5. Residual risk is reviewed and accepted by the authorised risk owner.
6. Related requirements, tests, operating instructions and release gates are updated.

**Current status:** Starter prompts only. No risk has been scored, accepted, verified or closed by this document.
