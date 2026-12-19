# H02 Deep Novelty Screening — Evidence Assessment and G1 HOLD

**Topic ID:** H02  
**Product:** AI HOME  
**Canonical title:** Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment  
**Screen date:** 19 December 2026  
**Status:** DOCUMENTED / PRELIMINARY DEEP SCREEN — G1 HOLD  
**Decision:** Do not begin a Q1 manuscript. No novelty claim is authorized.

## 1. Executive decision

The current broad H02 framing has substantial prior-art overlap across (i) smart-home sensor malfunction detection, (ii) multimodal home monitoring, (iii) sensor reliability/fault diagnosis, (iv) evidence fusion under uncertainty, and (v) alarm confirmation/suppression.

**G1 decision: HOLD — HIGH COLLISION RISK.** This is a screening decision, not a legal opinion, patentability determination, freedom-to-operate opinion, or proof that every H02 claim is anticipated. The reviewed sources establish close conceptual and functional overlap; complete claim charts, family/status checks, full-text review, and systematic literature coverage remain outstanding.

**Q1 gate:** ON HOLD / NOT STARTED. Do not draft a submission manuscript unless a later evidence-backed G1 decision records a defensible distinction.

## 2. H02 scope under review

H02 aims to distinguish three evidence outcomes for a home hazard event:
1. supported hazard;
2. supported no-hazard; and
3. insufficient evidence / UNKNOWN,

while handling failed, delayed, drifting, stuck, missing, and contradictory sensor streams.

This scope is not a certified fire, gas, electrical, water-leak, medical, or emergency-response system. It must not imply safety certification or replace dedicated certified detectors.

## 3. Closest prior-art groups

### 3.1 Smart-home sensor malfunction detection

**US11682244B1 — Smart home sensor malfunction detection**  
Source: https://patents.google.com/patent/US11682244B1/en

The previously reviewed patent record describes monitoring smart-home sensor data against expected/learned behavior, detecting malfunction, and responding to the reliability implications of the affected sensor. This is close to H02's sensor-health and fault-aware decision layer.

**Collision:** sensor malfunction detection and downstream smart-home response.  
**Unresolved:** a complete claim-by-claim comparison against the exact H02 system claims has not been completed.

### 3.2 Multimodal home monitoring and maintenance

**WO2023147124A2 — Apparatus and method for multi-sensor home monitoring and maintenance**  
Source: https://patents.google.com/patent/WO2023147124A2/en

**US20250110022A1 — related US publication**  
Source: https://patents.google.com/patent/US20250110022A1/en

The reviewed record describes combining audio with other home sensor streams, device-state inference, sensor fusion, and evidence combination. The prior screening identified claims and embodiments involving corroboration rules and alternative evidence paths.

**Collision:** home-specific multimodal monitoring, evidence fusion, and event confirmation.  
**Unresolved:** patent-family relationships, prosecution history, claim status by jurisdiction, and a complete element-by-element claim chart require verification.

### 3.3 Multimodal home safety monitoring and alarm suppression

**CN122569024A — Home safety monitoring method/system based on multimodal sensor fusion**  
Source: https://patents.google.com/patent/CN122569024A/en

The previously reviewed record describes multimodal anomaly checking and alarm handling where a single abnormal modality may be insufficient to trigger an alarm, with evidence-fusion approaches also discussed.

**Collision:** corroboration of hazard evidence, conflicting modalities, and false-alarm control.  
**Unresolved:** verify the publication's complete claims, legal status, family members, and exact overlap with H02's three-outcome decision protocol.

### 3.4 Sensor fault diagnosis in ambient assisted living

**2020 sensor-fault diagnosis using association-rule mining**  
Source: https://www.mdpi.com/1424-8220/20/23/6760

The work is relevant to detecting sensor faults in ambient assisted living without requiring pre-labelled fault examples.

**Collision:** sensor fault detection in a home-like monitored environment.  
**Unresolved:** exact fault types, assumptions, baselines, and scope require full-text extraction and comparison.

### 3.5 Evidence theory and uncertain smart-home sensing

**Dempster–Shafer evidence reasoning for smart-home activity inference (2009)**  
Search record: https://scholar.google.com/scholar?q=Dempster+Shafer+evidence+theory+smart+home+sensor+2009

**Collision:** combining uncertain or conflicting sensor evidence for home-state inference.  
**Unresolved:** retrieve and verify the exact bibliographic record and full text before relying on it as a formal citation.

## 4. Collision matrix

| H02 element | Closest prior-art group | Preliminary collision |
|---|---|---|
| Home sensor malfunction detection | US11682244B1; AAL fault-diagnosis work | HIGH |
| Multimodal home sensing | WO2023147124A2 / US20250110022A1 | HIGH |
| Evidence corroboration | WO2023147124A2; CN122569024A | HIGH |
| Sensor reliability / fault-aware fusion | AAL fault-diagnosis literature | HIGH |
| Hazard confirmation and alarm suppression | CN122569024A | HIGH |
| Uncertainty-aware evidence aggregation | Smart-home evidence-theory literature | HIGH |
| Three-way hazard / no-hazard / UNKNOWN decision | Not yet conclusively mapped claim-by-claim | UNRESOLVED — NOT A NOVELTY PASS |
| Multiple simultaneous sensor faults with deterministic GT | Not yet conclusively mapped | UNRESOLVED — NOT A NOVELTY PASS |

“High” indicates close conceptual or functional overlap in the preliminary evidence set. “Unresolved” means the search has not established either absence or novelty.

## 5. Candidate differentiation questions — research leads only

The following are not approved novelty claims. They are questions for targeted prior-art searches and falsification:

1. **Evidence dependence:** Can the system identify correlated evidence sources and avoid treating dependent sensors as independent corroboration?
2. **Fault propagation:** Can it quantify how a fault in one sensing channel changes the reliability of downstream hazard conclusions?
3. **Evidence sufficiency:** Can it distinguish supported absence of a hazard from absence of adequate observations, using explicit UNKNOWN output?
4. **Risk-calibrated abstention:** Can abstention thresholds be calibrated against defined error costs and tested under simultaneous faults and contradictory modalities?
5. **Deterministic benchmark:** Can a simulator generate event-state ground truth and controlled sensor fault injection without human annotation or pseudo-labels?

Each question is already adjacent to established uncertainty, fault diagnosis, sensor fusion, and alarm-management research. It must not be described as novel until closest-work searches and claim mapping support that conclusion.

## 6. Required work before any G1 reconsideration

- Retrieve full text and complete claims for every closest patent publication.
- Identify patent families, priority dates, jurisdictions, current legal status, prosecution history, and relevant continuations/divisionals.
- Build an element-by-element claim chart against the exact H02 system and method features; do not rely on titles or abstracts.
- Search academic databases using documented search strings for fire, smoke, gas, electrical, water-leak, appliance, and ambient-assisted-living monitoring separately.
- Follow backward and forward citations; deduplicate records; record inclusion/exclusion reasons.
- Compare fault types (missing, stuck, drift, bias, delay, dropout, calibration shift, common-cause failure), evidence-dependence models, abstention logic, and evaluation protocols.
- Define a falsifiable contribution before running experiments. If no defensible distinction remains, REJECT or retire the topic rather than rename it.
- Keep Q1 manuscript work stopped until G1 is explicitly changed to PASS with supporting evidence.

## 7. PUI89 evidence and execution controls

- Human annotation: NOT ALLOWED.
- Pseudo-labels: NOT ALLOWED.
- Permitted GT: simulator event state, physical-source parameters, sensor response models, injected faults, and deterministic rules.
- Unsupported state: UNKNOWN.
- Implementation: NOT STARTED.
- Training: NOT STARTED.
- Testing: NOT STARTED.
- Independent validation: NOT STARTED.
- Physical validation: NOT STARTED.
- Novelty: NOT CLEARED.
- Q1 manuscript: NOT STARTED.

No data acquisition, model training, physical prototype work, or publication claim is authorized by this screening document.

## 8. Final gate record

| Gate | Status |
|---|---|
| Initial literature screen | COMPLETED — PRELIMINARY |
| Deep closest-work triage | DOCUMENTED |
| Full systematic/scoping review | NOT COMPLETED |
| Patent family and legal-status verification | NOT COMPLETED |
| Claim-level chart | NOT COMPLETED |
| Defensible novelty | NOT ESTABLISHED |
| G1 | **HOLD — HIGH COLLISION RISK** |
| Q1 Paper | **ON HOLD — NOT STARTED** |

**Decision rule:** no Q1 paper if novelty is not established. Do not change the canonical H02 title or scope to evade prior art. Any proposed scope change requires explicit change control and a fresh G1 review.
