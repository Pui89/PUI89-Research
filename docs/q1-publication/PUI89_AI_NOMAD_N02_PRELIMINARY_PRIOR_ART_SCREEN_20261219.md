# AI NOMAD N02 — Preliminary Prior-Art Screen (Round 1)

**Date:** 19 December 2026  
**Topic:** Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage  
**Gate:** G1 NOVELTY — HOLD / NOT CLEARED  
**Screen type:** Preliminary keyword and claim-surface screen; not a legal opinion, exhaustive patent search, or novelty determination.

## 1. Screening question

Does the proposed N02 contribution remain distinct from existing work on (a) smart-luggage environmental sensing and obstacle avoidance, (b) motion-compensated / asynchronous multimodal sensor fusion, and (c) energy-aware adaptive sensing?

The candidate contribution is not any one of those ingredients in isolation. The potentially differentiating question is whether a luggage-relative environmental-evidence attribution method can jointly handle motion compensation, timestamp uncertainty, observability loss / sensor degradation, explicit UNKNOWN abstention, and a declared energy budget, with deterministic ground truth and reproducible evaluation.

That combination is a **hypothesis for further screening**, not an established research gap.

## 2. Closest prior-art groups found

| Prior work | Overlap with N02 | Preliminary implication |
|---|---|---|
| Smart luggage system with obstacle avoidance and UWB target tracking, WO2020147110A1 | Luggage-mounted camera, proximity sensing, UWB tracking and obstacle-relative position | Broad claims to luggage-mounted obstacle perception / tracking are not novel. |
| Smart self-driving systems with side-follow and obstacle avoidance, US10423159B1 / EP3824364A1 | Luggage-mounted proximity sensors and direction-aware obstacle detection | Spatial sector / direction attribution on luggage overlaps existing claims. |
| Intelligent luggage case with environment sensing, CN110367665B | Multiple environmental sensors on luggage, battery, display and threshold alerts | Generic environmental sensing and user alerting are already known. |
| Intelligent luggage obstacle avoidance using wireless sensors, CN120010496A | Time-difference, echo-time and image data; obstacle regions mapped to UWB sectors; local grid and path planning | Multimodal spatial obstacle mapping for luggage is a strong close comparator. |
| Adaptive compensation of measurement delays in multi-sensor fusion for inertial motion tracking, Girrbach et al. | Motion-state estimation with asynchronous sensors and time-varying delay compensation | Motion compensation and delay-aware sensor fusion are established techniques. |
| Timestamp Offset Calibration for an IMU-Camera System Under Interval Uncertainty, Voges & Wagner (IROS 2018) | Explicit timestamp-offset uncertainty for IMU-camera fusion | Timestamp uncertainty alone cannot be claimed as novel. |
| EcoFusion (2022) and CARMA (2023) | Energy-aware adaptive sensor fusion and sensor / compute reconfiguration | Energy-aware fusion alone is not a novelty claim. |
| Energy-Aware Sensor Fusion Architecture for Autonomous Channel Robot Navigation (2025) | Adaptive RGB/LiDAR/IMU activation and energy-aware obstacle navigation under occlusion / constrained conditions | Energy + sensor adaptation + obstacle perception already appear together in mobile robotics. |
| Inferring workplace safety hazards from spatial patterns of workers' wearable data (2019) | Spatial hazard inference from wearable inertial data | Hazard attribution from wearable spatial signals is not new in general. |

## 3. Preliminary claim boundaries

**Reject as standalone novelty claims**
- A suitcase carrying environmental sensors.
- Obstacle detection or avoidance on smart luggage.
- Luggage-relative front/rear/left/right sector labels.
- Camera + proximity / UWB / IMU fusion.
- Timestamp alignment or motion compensation by itself.
- Energy-aware sensor activation by itself.
- Displaying hazard alerts or a risk indicator.

**Potentially screenable, but unproven**
- A unified, luggage-body-relative evidence attribution formulation that propagates motion and timestamp uncertainty into per-sector evidence observability.
- A fault-aware attribution protocol that separates OBSERVED, DEGRADED and UNKNOWN, and prevents sensor dropout / occlusion from being interpreted as absence of a hazard.
- An explicit constrained optimization / policy evaluation that trades sensing and compute energy against attribution quality and calibrated abstention, with deterministic simulator ground truth.
- A reproducible benchmark that jointly varies luggage trajectories, dynamic objects, clock offset/drift, sensor dropout, occlusion, correlated faults and energy budgets.

These are candidate research claims only. They require claim-level patent mapping, full-text literature review, and experimental falsification against the closest baselines.

## 4. Required next search / comparison

1. Retrieve full claims and family / legal-status records for WO2020147110A1, US10423159B1, EP3824364A1 and CN120010496A.
2. Search additional patents for luggage-mounted hazard sensing, spatial sector mapping, camera-off / sensor-failure fallback and adaptive sensing.
3. Review full texts and cited-by chains for Girrbach et al., Voges & Wagner, EcoFusion, CARMA and the 2025 energy-aware channel-robot study.
4. Build a claim-to-reference matrix. For every proposed N02 claim, identify the closest reference, exact overlapping element, and the remaining combination not disclosed.
5. Stop or pivot if the remaining difference is only a domain transfer to luggage, a routine combination of known modules, or an unmeasured benchmark packaging exercise.

## 5. Research integrity and privacy boundary

- Do not collect or infer traveller identity, personal routines, or behavioural profiles.
- Minimize retained raw audio / video; prefer on-device transient processing and derived, non-identifying evidence where technically sufficient.
- Sensor availability, field of view, range, occlusion, calibration, timing uncertainty and common-cause failure must be explicit.
- UNKNOWN is mandatory when evidence is insufficient. UNKNOWN must never be converted to SAFE.
- Synthetic evidence must be labelled synthetic and kept separate from physical validation.
- No human annotation, manual label correction or AI pseudo-labels.

## 6. Gate decision

| Gate | Status | Reason |
|---|---|---|
| G1 novelty | **HOLD / NOT CLEARED** | Multiple close luggage patents and established methods overlap major ingredients; full claim-level and citation-chain review is incomplete. |
| G2 data rights | HOLD / NOT APPROVED | No dataset rights package approved. |
| G3 ground truth | PROPOSED | Existing six-scene 2D SVG generator is only an illustrative fixture, not a calibrated multimodal simulator. |
| G4 protocol | PROPOSED | Joint motion / timing / fault / energy protocol needs formalization. |
| G5 experiments | NOT RUN / NOT VERIFIED | No benchmark execution evidence reviewed in this screen. |
| G6 independent validation | NOT RUN | No independent reproduction. |
| G7 Q1 readiness | NOT ASSESSED | Novelty and evidence gates remain open. |

## 7. Sources reviewed in this round

1. WO2020147110A1, *Smart luggage system with ultra-wideband based target tracking system*: https://patents.google.com/patent/WO2020147110A1/en
2. US10423159B1, *Smart self-driving systems with side follow and obstacle avoidance*: https://patents.google.com/patent/US10423159B1/en
3. EP3824364A1, *Smart self-driving systems with side follow and obstacle avoidance*: https://patents.google.com/patent/EP3824364A1/en
4. CN110367665B, *Intelligent luggage case with environment sensing function*: https://patents.google.com/patent/CN110367665B/en
5. CN120010496A, *Intelligent luggage obstacle avoidance method and system based on wireless sensor*: https://eureka.patsnap.com/patent/CN120010496A
6. Girrbach et al., *Adaptive compensation of measurement delays in multi-sensor fusion for inertial motion tracking using moving horizon estimation*: https://research.tudelft.nl/en/publications/adaptive-compensation-of-measurement-delays-in-multi-sensor-fusio/
7. Voges & Wagner, *Timestamp Offset Calibration for an IMU-Camera System Under Interval Uncertainty*, IROS 2018, DOI: https://doi.org/10.1109/IROS.2018.8594237
8. Malawade et al., *EcoFusion: Energy-Aware Adaptive Sensor Fusion for Efficient Autonomous Vehicle Perception*: https://arxiv.org/abs/2202.11330
9. Zhang et al., *CARMA: Context-Aware Runtime Reconfiguration for Energy-Efficient Sensor Fusion*: https://arxiv.org/abs/2306.15748
10. Shili et al., *Energy-Aware Sensor Fusion Architecture for Autonomous Channel Robot Navigation in Constrained Environments*, Sensors (2025): https://doi.org/10.3390/s25216524
11. Yang & Ahn, *Inferring workplace safety hazards from the spatial patterns of workers' wearable data*, Advanced Engineering Informatics (2019): https://www.sciencedirect.com/science/article/pii/S1474034619300382

**Screening limitation:** Search-engine discovery is incomplete. The sources above establish meaningful overlap, but do not establish that every potentially relevant patent family, non-English publication, prosecution history, or later citation has been found. No freedom-to-operate or patentability conclusion is made.
