# AI NOMAD N02 — G1 Closest-Document Claim Chart (Pass 1)

**Date:** 19 December 2026  
**Branch:** feat/nomad-n02-fast-track-reopen-20261219  
**Gate:** G1 — closest-document claim review, pass 1  
**Decision:** **HOLD — current broad concept is not defensible as a novelty claim**  
**Status:** DOCUMENTED (source-level review); official-register/legal verification PENDING.

## 1. Scope and interpretation

This pass moves beyond search-result titles and records specific claim or paragraph locations from accessible patent publications. It is still a limited first-pass chart, not a complete 20–30 closest-document chart, legal opinion, patentability opinion, or freedom-to-operate analysis.

The working N02 question under review is whether a luggage-mounted system can distinguish true environmental exposure from motion-induced measurement artefacts and sensor faults under asynchronous sampling, sensor response lag, payload/orientation changes and energy constraints.

A claim-chart overlap rating below is a technical screening judgement, not a legal conclusion. A shared feature does not by itself prove anticipation or infringement; claim construction, priority, jurisdiction, prosecution history and the complete prior-art record matter.

## 2. Primary documents with directly inspected claims / paragraphs

### D1 — US20260010185A1
**Title:** Device and method for sensing and processing land transport environment of vehicle  
**Publication:** 8 January 2026; priority shown as 10 November 2022; application shown as pending in Google Patents at time of review.  
**Family leads shown:** WO2024101966A1 and JP2025540620A; related Korean publications are also listed. Verify all family members and prosecution histories in official registers.

**Primary source:** https://patents.google.com/patent/US20260010185A1/en

**Exact inspected locations**
- Claim 1, lines 1035–1049: inertial sensor detects cargo impact caused by rapid vehicle acceleration/deceleration; stored pattern/flag data represent whether external environmental factors or transporter intervention are involved; sequential temperature values are matched to patterns; the system determines whether temperature change is caused by external environment or transporter intervention.
- Claims 4–6, lines 1061–1080: temperature variation cause diagnosis; cause data; a neural network can predict pattern identifiers from sequential temperature data.
- Claims 9–10, lines 1087–1103: corresponding method and computer program.
- Description lines 989–1004: simulation of alternative routes and classification of human/route/device/cargo-environment causes.
- Bibliographic/family data lines 29–38 and 1105–1137.

**N02 element comparison**
| N02 proposed element | D1 disclosure | Screening |
|---|---|---|
| Inertial/motion channel used in transport context | Claim 1 | Direct overlap |
| Environmental temperature sequence | Claim 1 | Direct overlap |
| Attribute temperature change to environment vs transporter intervention | Claim 1; claims 4–6; claim 9 | Direct overlap with central attribution objective |
| Pattern-based or learned classification | Claims 1, 6 | Direct overlap at broad method level |
| Luggage-specific portable implementation | D1 is vehicle/cargo transport, not personal suitcase | Domain distinction only; insufficient alone |
| Explicit sensor thermal transfer lag, timestamp uncertainty, counterfactual matched interventions and calibrated abstention | Not clearly required by inspected claims | Not established as absent from full disclosure; requires further review |

**Assessment:** VERY HIGH collision for the broad environmental-cause attribution claim. N02 cannot claim novelty merely by placing this function in smart luggage or adding an IMU.

### D2 — US20200025788A1 / US11156630B2 (same patent family)
**Title:** Integrated tamper detection system and methods  
**Priority shown:** 23 July 2018. Publication: 23 January 2020. Grant publication: 26 October 2021. Google Patents lists the US patent as active; official-register confirmation remains pending.

**Primary source:** https://patents.google.com/patent/US20200025788A1/en

**Exact inspected locations**
- Description lines 678–686: explains false positives when an item is transported in a moving vehicle; describes an integrated module containing a microcontroller, IMU, low-power accelerometer and environmental sensor.
- Claim 1, lines 936–946: integrated module with microcontroller, IMU, low-power accelerometer and environmental sensor.
- Claim 7, lines 956–957: environmental sensor may be temperature, pressure, humidity or combinations.
- Claims 17–18, lines 979–984: tamper-detection system with the integrated module on/in a consumer article; consumer article may be a bag, purse, briefcase, wallet or luggage.
- Family/publication records lines 989–1013.

**N02 element comparison**
| N02 proposed element | D2 disclosure | Screening |
|---|---|---|
| Luggage/bag as instrumented article | Claim 18 | Direct overlap |
| IMU + low-power accelerometer + environmental sensor | Claims 1 and 17 | Direct overlap |
| Temperature / pressure / humidity | Claim 7 | Direct overlap |
| False-positive issue under transport motion | Description lines 678–683 | Direct overlap in problem framing |
| Causal exposure attribution with sensor response dynamics and calibrated abstention | Not expressly required by inspected claims | Open; do not assume novel |

**Assessment:** VERY HIGH collision for the hardware/sensor architecture and transport-motion false-positive framing.

### D3 — WO2014/004930A1
**Title:** Tracking and control of personal effects  
**Priority shown:** 27 June 2012; international publication 3 January 2014.

**Primary source:** https://patentimages.storage.googleapis.com/8b/80/5e/b65189e8aa923d/CA2877371A1.pdf#page=53

**Exact inspected locations**
- Paragraph [00121], lines 884–891: safe handling of luggage during transport, including undue force and undesirable environments such as extreme temperatures or pressures.
- Paragraph [00122], lines 892–893: luggage may monitor temperature extremes, sudden inertial changes such as dropping/throwing, excessive pressure and humidity; lists temperature, altitude, accelerometer, humidity and pressure sensors.
- Paragraph [00123], lines 894–896: timestamped sensor readings and environmental data logging during luggage transport, including temperature, humidity, pressure, impact/crushing and physical state changes.

**N02 element comparison**
| N02 proposed element | D3 disclosure | Screening |
|---|---|---|
| Luggage-specific environmental hazard monitoring | [00121]–[00122] | Direct overlap |
| Temperature/humidity/pressure plus inertial event sensing | [00122] | Direct overlap |
| Timestamped environmental and impact records | [00123] | Direct overlap |
| Model-based separation of sensor lag, motion artefact and true exposure | Not expressly described in inspected paragraphs | Open; not evidence of novelty |

**Assessment:** HIGH collision for luggage context, sensor modalities, environmental hazard and time-stamped transport history.

### D4 — JP2024103297A
**Title:** Package and transportation method thereof  
**Application:** JP2023007562; filing date shown 20 January 2023; publication date 1 August 2024.

**Primary source:** https://eureka.patsnap.com/patent/JP2024103297A

**Exact inspected locations**
- Claim 1, page lines 271–275: container with sensor device recording environmental information associated with time and/or position.
- Claim 3, lines 277–278: environmental information includes temperature, angle, acceleration, humidity, pressure, vibration and motion.
- Claims 8–9, lines 283–285: threshold-condition warning and external transmission.
- Description [0001]–[0002], lines 160–163: luggage with sensors for temperature/humidity and orientation during transportation.

**N02 element comparison**
| N02 proposed element | D4 disclosure | Screening |
|---|---|---|
| Luggage/package sensing | Claim 1 | Direct overlap |
| Temperature, acceleration, humidity, pressure, vibration and motion | Claim 3 | Direct overlap |
| Time/position-associated environmental record | Claim 1 | Direct overlap |
| Warning when measured condition meets threshold | Claim 8 | Direct overlap |
| Counterfactual attribution / calibrated abstention | Not present in inspected claims | Open; full disclosure review required |

**Assessment:** HIGH collision for the luggage/cargo multi-sensor monitoring baseline.

### D5 — EP2737820B1
**Title:** Luggage article with display and communication system for luggage articles  
**Priority shown:** 30 November 2012; grant publication 26 April 2017. Google Patents currently labels this EP right “Not-in-force”; this is not an official-register legal-status conclusion.

**Primary source:** https://patents.google.com/patent/EP2737820B1/en

**Exact inspected material**
- Google Patents page description states that luggage may record temperature, acceleration, gyration, pressure, humidity and luminance to log unusual occurrences and later review causes of damage during an itinerary.
- Bibliographic lines 15–48 show priority/publication dates and list related US, JP and CN publications.

**N02 element comparison**
| N02 proposed element | D5 disclosure | Screening |
|---|---|---|
| Luggage-mounted environmental and motion sensors | Description | Direct overlap |
| Recording unusual conditions during itinerary | Description | Direct overlap |
| Use stored history to investigate damage causes | Description | Direct overlap |
| Causal sensor-response model and controlled counterfactual test protocol | Not established by inspected page excerpt | Open; claims/full specification still need extraction |

**Assessment:** HIGH collision for smart luggage sensor logging and post-trip event investigation. This pass has not yet extracted the complete granted claims; mark claim-level verification for D5 PENDING.

## 3. Cross-document claim-element matrix

| Candidate N02 contribution | D1 | D2 | D3 | D4 | D5 | Current result |
|---|---|---|---|---|---|---|
| Luggage/bag environmental monitoring | Cargo context | Bag/luggage expressly | Luggage expressly | Luggage/container expressly | Luggage expressly | REJECT as novelty basis |
| IMU / inertial event sensing | Claim 1 | Claims 1, 17 | [00122] | Claim 3 | Description | REJECT as novelty basis |
| Environmental temperature/humidity/pressure channels | Temperature | Claim 7 | [00122]–[00123] | Claim 3 | Description | REJECT as novelty basis |
| Motion/transport context affects event interpretation | Claim 1 | Description | [00121]–[00123] | Claim 3 | Description | CROWDED |
| Distinguish external exposure from transporter intervention | Claim 1; claims 4–6, 9 | Not explicit in inspected claims | Not explicit in inspected paragraphs | Not explicit in inspected claims | Not established | D1 already directly covers broad attribution |
| Time-stamped multimodal logging | Claims 1, 9 context | Event logging description | [00123] | Claim 1 | Description | REJECT as novelty basis |
| Sensor response lag separated from true environment and motion | Not explicit in inspected claims | Not explicit in inspected claims | Not explicit in inspected paragraphs | Not explicit in inspected claims | Not verified | OPEN / HIGH RISK |
| Counterfactual matched simulations across joint shifts | Route simulation, not the proposed matched factorial design | Not established | Not established | Experimental transport comparison, not same intervention design | Not verified | OPEN; no novelty inference |
| Calibrated selective abstention / risk–coverage under sensor faults | Not established by inspected claims | Not established by inspected claims | Not established | Not established | Not verified | OPEN; requires broader literature and patent review |
| Measured accuracy–latency–energy frontier under duty-cycle-induced distortion | Not established by inspected claims | Low-power sensor component present | Not established | Battery/recording context | Power supply context | OPEN; energy-aware sensing prior art remains crowded |

## 4. Preliminary conclusions

1. The current N02 concept — smart luggage combining motion sensing and environmental sensing to identify hazards or attribute environmental changes — is **not a defensible novelty claim** based on this pass.
2. D1 is particularly close because it expressly attributes temperature changes to external environment versus transporter intervention while using inertial cargo-impact sensing.
3. D2 independently establishes a luggage-compatible IMU + low-power accelerometer + temperature/pressure/humidity sensor module and identifies transport-motion false positives as a problem.
4. D3–D5 show that luggage environmental monitoring, inertial events, timestamped records and post-transport event investigation are longstanding disclosures.
5. A possible narrower hypothesis involving explicit sensor transfer dynamics, counterfactual matched interventions, joint distribution shifts and calibrated abstention remains **unproven**. The fact that these exact words or combinations were not found in five documents does not establish novelty.

## 5. Required next actions

- [ ] Obtain and compare official-register versions, prosecution histories and family members for D1–D5 (USPTO Patent Center, WIPO PATENTSCOPE, EPO Register/Espacenet and relevant national registers).
- [ ] Extract D5 complete claims and inspect full specifications for all five documents.
- [ ] Retrieve the full claim set and official family/status information for WO2026215760A1/A4 and CN121980360B; these were not directly verified in this pass.
- [ ] Add at least 15–25 additional *closest* documents, not merely broad discovery records, covering sensor response-time compensation, thermal inertia, asynchronous fusion, sensor fault isolation, causal attribution and selective prediction.
- [ ] Inspect full methods and supplementary material of the closest papers; record DOI, datasets, baselines, ground truth, intervention design and metrics.
- [ ] Build the final 20–30 closest-document chart and make a G1 PASS / CONDITIONAL-HOLD / REJECT decision.

## 6. Stop conditions

Do not start model training, checkpoint creation, dataset download, paid service use, hardware procurement, physical testing or deployment under N02 until G1 is resolved. A future synthetic-only prototype may be proposed after the novelty question is narrowed, but it must not be represented as proof of novelty.

## 7. Evidence and legal limits

- Inspected sources include patent-publication pages and extracted claim/description text; some records are secondary patent search interfaces.
- Google Patents legal status and bibliographic metadata are not official legal determinations.
- This document is a technical research screen, not legal advice, patentability opinion or freedom-to-operate analysis.
- No Novelty PASS, implementation, training, test, validation or product readiness is claimed.
