# AI NOMAD N01 Deep Novelty Screening — HIGH COLLISION / G1 HOLD

**Topic ID:** N01  
**Product:** AI NOMAD  
**Canonical title:** Luggage Handling-Event Reconstruction from Multimodal Sensor Data  
**Screen date:** 19 December 2026  
**Status:** DOCUMENTED / PRELIMINARY DEEP SCREEN  
**Decision:** HIGH COLLISION RISK — G1 HOLD. No novelty claim is authorized. Q1 manuscript work remains stopped.

## 1. Executive decision

The current N01 scope is to reconstruct luggage handling events from time-aligned inertial and handling telemetry, quantify impact exposure, and evaluate performance across orientation, payload, sensor placement, vibration, sampling rate, and sensor faults.

The search identified unusually close prior work, including:
- a 2026 parcel-logistics paper using multimodal acceleration, angular velocity and pressure with a lightweight temporal model to recognize rough handling behaviours;
- a second 2026 paper using smartphone inertial sensing and unsupervised models to detect rough parcel-handling events across manual, motorcycle and vehicle transport;
- earlier package IMU classification of correct handling, vertical fall, thrown and rotating-fall events;
- smart impact/shock detection systems and patents directed to luggage/parcel inertial sensing and shock logging.

These findings substantially overlap N01's core task, input signals, temporal event recognition, and transport-handling context. N01's narrower luggage-specific framing, deterministic simulator ground truth, explicit event boundaries, and exposure quantification may provide research distinctions, but no evidence currently establishes that these differences are both scientifically meaningful and absent from prior work.

**G1: HIGH COLLISION / HOLD.** This is a preliminary evidence-based screen, not a completed systematic review, legal opinion, patentability determination, or freedom-to-operate opinion.

**Q1: ON HOLD / NOT STARTED.** Do not prepare a submission manuscript unless a later evidence-backed G1 review establishes a defensible contribution.

## 2. Canonical research scope and boundary

**Research question:** Can time-aligned inertial and handling telemetry reconstruct luggage handling events and quantify impact exposure across orientation, payload and transport conditions without treating impact as proof of physical damage?

**Hypothesis in the registry:** Temporal features plus payload/configuration-aware physics indicators will improve event reconstruction over peak-acceleration thresholds under sensor noise, missing samples and held-out handling sequences.

**Automatic ground truth:** Rigid-body simulator state, contact events/impulses, acceleration/angular velocity, sensor transforms, payload and deterministic event rules.

**Primary outcomes:** Event macro-F1; event boundary/onset/duration error; impact exposure/impulse MAE; calibration; UNKNOWN coverage; robustness to held-out handling sequences.

**Boundary:** Impact exposure is not confirmed damage. Damage diagnosis requires independent physical damage ground truth and a separate approved protocol.

## 3. Closest academic prior work

### 3.1 Direct 2026 multimodal parcel rough-handling recognition

**Yuan Zhang, Wan Yang, Hao Huang, Chenhao Duan and Lei Zhu (2026), “A Lightweight Framework for Recognizing Rough Handling Behaviours in Parcel Logistics,” Measurement 259, 119693.**  
DOI: https://doi.org/10.1016/j.measurement.2025.119693  
Publisher record: https://www.sciencedirect.com/science/article/abs/pii/S0263224125030520

The publisher abstract reports a lightweight end-to-end temporal model for real-time rough parcel-handling recognition using multimodal acceleration, angular velocity and pressure. The framework combines TCN and LSTM with attention and reports 97.11% classification accuracy from multimodal sensor fusion.

**Collision:** multimodal inertial/handling sensing, temporal behaviour recognition, rough-handling classification, transport logistics, and efficient inference. This is a very close neighbour to N01's event reconstruction from inertial and handling telemetry.

**Potential distinction still requiring proof:** N01 focuses on luggage rather than generic parcels, explicit event boundary/onset/duration reconstruction, physical exposure/impulse quantification, payload/orientation-conditioned simulator GT, and calibrated UNKNOWN under sensor degradation. The abstract alone cannot establish whether the full paper already covers any of these.

### 3.2 Direct 2026 unsupervised rough-handling event detection

**Abeykoon and Suliman (2026), “Detecting Rough Handling Events in Parcel Transportation using Unsupervised Learning,” Journal of Engineering Technology and Applied Physics 8(2), 134–141.**  
DOI: https://doi.org/10.33093/jetap.2026.8.2.18  
Full article: https://journals.mmupress.com/index.php/jetap/article/view/4588

The article uses low-cost smartphone inertial data embedded in parcels and compares Isolation Forest with an LSTM autoencoder. Data includes manual handling, motorcycle transport and vehicle transport under normal and rough conditions.

**Collision:** rough-handling event/anomaly detection from inertial time series in transport, across multiple handling and transport modes.

**Potential distinction still requiring proof:** supervised event reconstruction with deterministic rigid-body/contact GT, boundary timing and exposure/impulse estimates. The paper's full methods and datasets must be compared, not inferred from the abstract.

### 3.3 Logistic package state recognition using an IMU

**Auzan et al. (2023), “Classification Methods Performance On Logistic Package State Recognition,” Indonesian Journal of Computing and Cybernetics Systems 17(4).**  
DOI: https://doi.org/10.22146/ijccs.82697  
Article: https://journal.ugm.ac.id/ijccs/article/view/82697

The study uses an IMU inside a package to capture three-axis acceleration and rotation, with classes including correct handling, vertical fall, thrown and rotating fall. It compares ten classifiers.

**Collision:** package handling-state classification from inertial signals and event classes directly adjacent to N01.

**Potential distinction still requiring proof:** luggage-specific reconstruction, time-aligned sensor transforms, physics-derived impact exposure and explicit event segmentation under payload/orientation shifts.

### 3.4 Smart impact detection for shipment transport

**Kavaliauskas et al. (2024), “Development and Investigation of a Smart Impact Detector for Monitoring the Shipment Transport Process,” Applied Sciences 14(16), 7102.**  
DOI: https://doi.org/10.3390/app14167102  
Full article: https://www.mdpi.com/2076-3417/14/16/7102

The study implements a shipment impact recorder with accelerometers, local storage and wireless monitoring.

**Collision:** impact detection, shock recording and shipment-status monitoring. It reinforces that a generic impact logger or threshold detector is not novel.

### 3.5 Smart Sticker ultra-low-power shock detection

**Matić et al. (2022), “Smart Sticker Ultra-Low-Power Shock Detection in the Supply Chain,” Sensors 22(11), 4003.**  
DOI: https://doi.org/10.3390/s22114003  
Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC9183136/

The work describes continuous package vibration/shock monitoring, threshold-triggered recording, low-power operation and NFC data retrieval.

**Collision:** shock/vibration sensing and recording during transport. Generic shock exposure logging is already established.

### 3.6 Physical impact detection for shipping-container handling

**Jakovlev et al. (2022), “Detection of Physical Impacts of Shipping Containers during Handling Operations Using the Impact Detection Methodology,” Journal of Marine Science and Engineering 10(9), 1250.**  
DOI: https://doi.org/10.3390/jmse10091250  
Full article: https://www.mdpi.com/2077-1312/10/9/1250

The method filters acceleration, detects peaks, adjusts thresholds and groups impacts into events during container handling.

**Collision:** acceleration-based impact event detection, signal filtering, threshold selection and grouping of successive impacts.

**Potential distinction still requiring proof:** multi-axis luggage event reconstruction with orientation/payload-aware rigid-body GT, sensor-fault interventions and quantified event boundaries.

## 4. Patent prior-art groups

### 4.1 Travel Facilitation System — US10365150B2

Patent: https://patents.google.com/patent/US10365150B2/en

The patent describes a luggage-related travel system including accelerometer-based movement/shock monitoring and logging of excessive shocks for subsequent review of potential luggage mishandling. The record lists the US patent as active; this database status is not a legal conclusion.

**Collision:** luggage-specific accelerometer shock monitoring and event logging. Generic luggage impact logging is not a safe novelty claim.

### 4.2 Electronic Tags for Weighing Objects — WO2026006501A1

Patent: https://patents.google.com/patent/WO2026006501A1/en

The published independent claim 1 describes a luggage tag coupled to luggage, a processor and memory storing inertial data, and at least one sensor capturing luggage motion in response to external stimuli, with mass determined from the captured inertial data. Dependent claims include IMU, accelerometer/force sensor/gyroscope and multiple impact/movement readings at different luggage weights.

**Collision:** luggage-mounted inertial telemetry, impact/movement data and payload/mass-related interpretation. This is especially relevant to N01's payload-aware scope. The published claim does not by itself establish coverage of N01 event reconstruction.

### 4.3 Systems and methods of tracking smart luggage — EP3181460A1

Patent: https://patents.google.com/patent/EP3181460A1/en

The claims include accelerometer-based luggage movement/trajectory detection, including movement along a baggage conveyor.

**Collision:** luggage motion sensing and transport-state recognition. This is adjacent prior art rather than a direct event-reconstruction match.

### 4.4 Luggage tracking system — US10969499B2

Patent record: https://patents.google.com/patent/US10969499B2/en

The disclosed system uses accelerometer and magnetometer signals to distinguish conveyor-like motion from transport-vehicle movement and higher-frequency bumps.

**Collision:** luggage transport motion signatures and vibration/handling context. Full claims and family review remain necessary.

## 5. Collision matrix

| N01 component | Closest evidence | Preliminary collision |
|---|---|---|
| Rough handling recognition from temporal inertial signals | Zhang et al. 2026 | VERY HIGH |
| Rough handling event/anomaly detection during parcel transport | Abeykoon & Suliman 2026 | VERY HIGH |
| Package handling-state classification using IMU | Auzan et al. 2023 | HIGH |
| Multimodal acceleration/angular velocity/pressure | Zhang et al. 2026 | VERY HIGH |
| Impact/shock detection and recording | Kavaliauskas et al. 2024; Matić et al. 2022 | HIGH |
| Acceleration-based event grouping | Jakovlev et al. 2022 | HIGH |
| Luggage-specific shock logging | US10365150B2 | HIGH |
| Luggage inertial data and impact/movement under different payload weights | WO2026006501A1 | HIGH |
| Conveyor/transport motion-state detection | EP3181460A1; US10969499B2 | HIGH |
| Deterministic rigid-body simulator GT and impulse exposure MAE | Not conclusively resolved in this search | UNRESOLVED — NOT A NOVELTY PASS |
| Event boundary/onset/duration reconstruction under payload and orientation shifts | Not conclusively resolved in this search | UNRESOLVED — NOT A NOVELTY PASS |

“Very high/high” means close conceptual or functional overlap. It is not a legal finding that any specific claim anticipates or infringes N01. “Unresolved” is not evidence of novelty.

## 6. Candidate differentiation questions — not approved novelty claims

The following may be investigated only as targeted review questions:

1. **Event reconstruction versus anomaly classification:** Does N01 reconstruct event type, boundaries, duration, orientation and contact sequence rather than simply classify rough/normal handling?
2. **Rigid-body/contact-grounded exposure:** Does deterministic contact impulse and pose GT enable a measurable physical quantity unavailable in the closest work?
3. **Payload/orientation generalization:** Does a physics-conditioned model generalize to unseen payload distributions and orientations better than temporal models alone?
4. **Sensor transform and placement uncertainty:** Can the method quantify reconstruction error under mounting rotation, placement shift and axis misalignment?
5. **Fault-aware abstention:** Can N01 identify insufficient telemetry and return UNKNOWN without masking real impact events?
6. **Damage boundary:** Does the study strictly avoid claiming damage diagnosis without independent physical damage ground truth?

These are review hypotheses only. Temporal modelling, multimodal fusion, payload-aware sensing, impact quantification, and uncertainty handling are individually established areas and cannot be claimed as novel without a precise closest-work comparison.

## 7. Required work before G1 reconsideration

- Obtain and review the full text, supplementary material and experimental protocols of the 2026 Measurement paper and the 2026 JETAP paper.
- Compare exact sensor modalities, sample rates, event taxonomies, windowing/segmentation, labels, temporal architectures, payload conditions, orientation, train/test splits and baselines.
- Inspect references and forward citations for both 2026 papers; search parcel, baggage, package, freight, cargo, container, shock logger, transport monitoring and handling-event reconstruction variants.
- Retrieve complete claims, patent families, priority dates, prosecution histories, and jurisdiction-specific legal status for the closest patents.
- Create element-by-element claim charts for US10365150B2, WO2026006501A1, EP3181460A1 and US10969499B2.
- Search additional patent classes and synonyms for baggage mishandling, impact history, shock logging, inertial event classification and package condition monitoring.
- Define the exact contribution and falsification test before implementation. Compare against peak thresholds, rule-based segmentation, Isolation Forest, LSTM autoencoder and the closest multimodal temporal baseline.
- If no defensible scientific distinction remains, REJECT/retire the research framing rather than renaming it.

## 8. PUI89 evidence controls

- Human annotation: NOT ALLOWED.
- Pseudo-labels: NOT ALLOWED.
- Permitted GT: rigid-body simulator state, contact events/impulses, acceleration/angular velocity, sensor transforms, payload and deterministic event rules.
- Unsupported state: UNKNOWN.
- Implementation: NOT STARTED.
- Training: NOT STARTED.
- Testing: NOT STARTED.
- Independent validation: NOT STARTED.
- Physical validation: NOT STARTED.
- Novelty: NOT CLEARED.
- Q1 manuscript: NOT STARTED.

No training, dataset acquisition, physical prototype, damage diagnosis or publication claim is authorized by this screening document.

## 9. Final gate record

| Gate | Status |
|---|---|
| Preliminary targeted search | COMPLETED |
| Deep closest-work triage | DOCUMENTED |
| Full systematic/scoping review | NOT COMPLETED |
| Full-text review of closest 2026 studies | NOT COMPLETED |
| Patent family/legal-status verification | NOT COMPLETED |
| Claim-level patent chart | NOT COMPLETED |
| Defensible novelty | NOT ESTABLISHED |
| G1 | **HIGH COLLISION / HOLD** |
| Q1 Paper | **ON HOLD — NOT STARTED** |

**Decision rule:** no Q1 paper if novelty is not established. Preserve N01's canonical ID and title; do not silently rename or expand its scope. Any scope change requires explicit change control and a fresh G1 review.
