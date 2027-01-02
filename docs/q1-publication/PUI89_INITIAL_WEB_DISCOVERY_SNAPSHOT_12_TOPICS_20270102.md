# PUI89 — Initial Web Discovery Snapshot for the 12 Canonical Topics

**Snapshot date:** 2 January 2027  
**Status:** INITIAL DISCOVERY LEADS ONLY — NOT DEDUPLICATED, NOT SCREENED, NOT A SYSTEMATIC REVIEW, NOT NOVELTY CLEARANCE.  
**Method:** Initial web discovery queries prepared from the topic-specific SLR protocols. Search engine results are leads only. No full-text eligibility review, metadata reconciliation, rights approval, extraction or independent verification has been completed in this snapshot.

## 1. Topic coverage and candidate leads

| Topic | Initial candidate lead(s) | Why it is relevant / boundary | Next verification |
|---|---|---|---|
| C01 | [A Hybrid Deep–Texture Feature Fusion Framework for Coconut Maturity Classification Using MobileNetV2 and Local Binary Patterns (2026)](https://www.agrihot.com/items/6761) | Adjacent coconut visual classification; appears to classify tender/mature/overmature, which is outside C01's operational appearance-group target. | Verify publisher metadata, DOI, full text/version, class ontology and whether it is a maturity rather than appearance-group study. |
| C02 | [Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions (2026)](https://doi.org/10.1016/j.compag.2025.111221); [Multi-stage fusion of dual attention Mask R-CNN and geometric filtering for localization of occluded apples (2026)](https://doi.org/10.1016/j.aiia.2025.10.005); [Adapting SAM3 for 3D fruit counting with cross-view contrastive learning and Hough voting (2026)](https://doi.org/10.1016/j.compag.2026.112325) | Strong adjacent multi-view, occlusion-aware fruit localization and 3D reconstruction prior art. | Retrieve lawful full texts; extract calibration, GT, occlusion protocol, 3D metrics, uncertainty and data rights. Compare claim-by-claim. |
| S01 | [State estimation and traversability map construction on soft uneven terrain (2023)](https://doi.org/10.1002/rob.22175); [Traversability analysis with vision and terrain probing for safe legged robot navigation (2022)](https://doi.org/10.3389/frobt.2022.887910); [Experience-Driven Continual Learning of Terrain Traversability for Quadruped Robots (2026 preprint)](https://arxiv.org/abs/2609.39755) | Robot/terrain-conditioned traversability, contact probing and uncertainty-aware interaction prediction are established adjacent areas. | Verify full texts, robot envelopes, GT/contact measurements, validation domain and uncertainty calibration. |
| S02 | [AI-Enabled Vibrotactile Feedback-Based Condition Monitoring Framework for Outdoor Mobile Robots (2023)](https://doi.org/10.3390/math11183804) | Direct adjacency: separates system-generated and terrain-induced vibration classes using IMU and wheel-current signals. | Verify full text, data, labels, fault definitions and exact attribution claims; do not claim source separation itself as novel. |
| H01 | [Privacy-Preserving Non-Wearable Occupancy Monitoring Using Wi-Fi Imaging (2020)](https://doi.org/10.3390/mi11040379); [Occupancy Detection and People Counting Using WiFi Passive Radar (2020)](https://doi.org/10.1109/RadarConf2043947.2020.9266493) | Privacy-aware device-free occupancy estimation already exists. Activity inference and any retained signal identifiers require threat-model scrutiny. | Verify full text and whether raw signals, embeddings, device IDs or persistent identifiers permit inference/re-identification. |
| H02 | [Forecasting backdraft with multimodal fusion of fire images and sensor data (2024)](https://doi.org/10.1016/j.engappai.2024.107939) | Multimodal visual/temperature fire forecasting is adjacent to home hazard fusion. | Verify task, sensors, event definitions, nuisance/fault tests, false alarms and limits; distinguish from sensor-fault-aware evidence sufficiency. |
| N01 | [Electronic tags for weighing objects — US patent US12748941B2](https://patents.google.com/patent/US12748941B2/en); [WO2026006501A1](https://patents.google.com/patent/WO2026006501A1/en) | Patent claims describe luggage tags using inertial data and sensors. This is adjacent to luggage sensor processing but not necessarily handling-event reconstruction. | Verify priority dates, family, legal status, independent/dependent claims and cited families; search more directly for drop/handling/contact-event patents. |
| N02 | [Degradation of Fan Performance in Cooling Electronics (2021)](https://doi.org/10.1016/j.ijheatmasstransfer.2021.121291) | Direct adjacent prior art on fan performance degradation, obstruction, airflow and thermal effects in electronics cooling. | Retrieve full text and compare thermal network/residual method, fault identifiability and portable edge-compute envelope. **Novelty HOLD remains mandatory.** |
| V01 | [Sensing urban road inundation risk via a Vehicle-as-Flood-Gauge approach (2026)](https://doi.org/10.1080/17538947.2026.2657148); [Safer this way: Identifying flooded roads for facilitating mobility during floods (2023)](https://doi.org/10.1016/j.jhydrol.2023.130100) | Vehicle imagery/wheels and road-flood geometry are adjacent to vehicle-centric water-hazard perception. | Verify full text, water-depth GT, scale calibration, camera/vehicle geometry and whether outputs are depth, risk or driver choice. No safe-wading inference. |
| V02 | [From Modality Performance to Graceful Degradation: A PRISMA 2020 Systematic Review of Sensor Architectures for Autonomous Vehicles (2026)](https://www.mdpi.com/1424-8220/26/16/5316); [A review of event-based vision sensor fusion (2026)](https://doi.org/10.1088/2634-4386/ae7f47) | Adjacent synthesis on asynchronous fusion, timestamp error, sensor health, corruption and graceful degradation. | Verify review methods and primary studies; search claim-level work on timestamp-age propagation, clock drift and calibrated abstention. |
| M01 | [Sensing urban road inundation risk via a Vehicle-as-Flood-Gauge approach (2026)](https://doi.org/10.1080/17538947.2026.2657148); [Safer this way: Identifying flooded roads for facilitating mobility during floods (2023)](https://doi.org/10.1016/j.jhydrol.2023.130100) | Adjacent flood-depth and vehicle imagery methods; not yet evidence of rider-view/two-wheel geometry. | Search motorcycle/scooter rider-view camera geometry specifically; extract waterline, road reference, camera pose and two-wheel endpoint. |
| M02 | No sufficiently specific primary study verified in this initial discovery snapshot. | Absence from this small search snapshot is not evidence of novelty or absence of prior art. | Expand searches across motorcycle dynamics, roll/yaw anomaly detection, IMU bias/dropout, road excitation and model-residual fault diagnosis. |

## 2. Search and screening status

- Initial web discovery performed for all 12 topic concepts.
- Candidate leads identified for 11 topic areas; M02 requires further targeted retrieval. This is not a complete database search.
- No record has yet been assigned a verified persistent record ID in the CSV ledger.
- No duplicate resolution, title/abstract screening decision, full-text eligibility decision, extraction, risk-of-bias assessment or citation-support verification is claimed.
- Search hit counts, full platform query histories and raw database exports have not been archived; therefore this snapshot must not be represented as a reproducible systematic search.
- Candidate sources must be reconciled against Crossref/Europe PMC/publisher records and checked for corrections/retractions and exact version.
- Full text must be acquired and processed only under applicable access and licence terms.

## 3. Immediate priority order

1. **C02, S02, N02, V01:** high overlap risk / directly adjacent work; prioritize claim-level full-text and patent comparisons.
2. **C01, H01, H02, S01, V02, M01:** clarify scope boundaries and identify closest primary studies.
3. **N01:** expand patent family/claim searches beyond luggage-tag mass estimation.
4. **M02:** broaden targeted search; no novelty inference from the current gap.

## 4. Evidence-state boundary

This file is a discovery note only. It does not change the existing G1 HOLD status for any topic. N02 remains Novelty HOLD. Do not cite this discovery note as proof that a systematic review, novelty clearance, freedom-to-operate analysis or complete literature review has been performed.
