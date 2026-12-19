# PUI89 — Cross-Product 3D Research Opportunity Screen

**Date:** 19 December 2026  
**Repository:** `Pui89/PUI89-Research`  
**Branch:** `research/3d-opportunity-screen-6-products-20261219`  
**Status:** DOCUMENTED / PRELIMINARY SCREEN — NOT A SYSTEMATIC REVIEW; NO NOVELTY PASS; NO TOPIC APPROVAL.  
**Scope authority:** Canonical 12-topic registry, version 1.1 dated 19 December 2026. Topic IDs, names and boundaries are preserved. This document does not create, rename, merge or retire any topic.

## 1. Executive decision

**No product currently has enough evidence for a 3D Novelty PASS.** The targeted search found substantial prior work across all six product areas. A 3D representation, synthetic geometry, multi-view fusion or uncertainty estimate is not novel by itself.

The best *implementation-ready 3D workstream* is C02 because its canonical scope already explicitly includes 3D localization and geometric reconstruction, and its automatic ground truth can be generated from known object geometry, camera calibration and rendered depth. However, C02 is also **HIGH COLLISION / HOLD**: recent fruit-localization and orchard-reconstruction papers overlap directly with occlusion handling, multi-view fusion, calibration and geometric localization. It is therefore not automatically the best novelty candidate.

**Decision:** keep all canonical topic titles unchanged; do not claim 3D novelty across the portfolio; conduct claim-level screening only after selecting one narrow, falsifiable contribution. Q1 selection is premature until G1 evidence and experimental feasibility are established.

## 2. Screening method and limitations

This is a targeted web search of recent literature and selected established work, recorded on 19 December 2026. It is a triage screen only:
- Search-result metadata and abstracts were used to identify close work; full-text appraisal is incomplete.
- Patent family, legal status, priority date and claim-by-claim comparison have not been completed.
- Search databases, exact query logs, citation chaining and deduplication are not yet exhaustive.
- No claim that a paper is the first, novel, or unreported is made.
- A collision means the broad framing is crowded, not that a narrower contribution is necessarily unpublishable.

The pre-existing G1 registry marks all 12 topics HOLD and prohibits novelty claims until systematic/full-text closest-work review is complete. This screen does not override that status.

## 3. Six-product 3D opportunity matrix

| Product | Canonical topic(s) relevant to a 3D representation | Closest-work signal from this screen | Preliminary 3D opportunity | Decision |
|---|---|---|---|---|
| Coconut Harvest AI | C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | 2025 dual-view fruit localization directly addresses occlusion, geometric center estimation and multi-view coordinate transforms. 2026 RGB-D strawberry localization reports calibration-enhanced multi-view fusion under occlusion; 2026 orchard crop reconstruction addresses weak co-visibility and geometric priors. | A narrowly defined uncertainty/observability benchmark for coconut-shaped clustered targets under weak co-visibility, calibration perturbation and explicit UNKNOWN visibility states may be testable. Must demonstrate that this exact combination is not already covered. | HIGH COLLISION / HOLD; best 3D implementation fit, not novelty-cleared. |
| PUI89 Sentinel | S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation; S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | 2024–2026 work already covers risk-aware terrain maps, probabilistic terrain-state maps, robot/policy-conditioned traversability, quadruped 3D mapping and terrain-aware navigation. | A tightly bounded benchmark for robot/gait-specific support geometry with explicit out-of-envelope abstention, or paired causal separation of terrain excitation from robot faults, may be investigated. Generic 3D terrain mapping is not a gap. | HIGH COLLISION / HOLD. |
| AI HOME | H01 — Privacy-Preserving Identity-Free Occupancy Estimation; H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | Privacy-preserving occupancy using ToF/depth and radar-based 3D tracking are established. H02 also has prior high-collision findings in the existing G1 screen; generic 3D room mapping does not resolve that collision. | A spatially registered, sensor-fault-aware evidence map with explicit supported-hazard / supported-no-hazard / insufficient-evidence outputs is a candidate system design, but novelty needs separate comparison against occupancy, digital-twin, sensor-diagnosis and hazard-fusion literature. | H01 MEDIUM-HIGH COLLISION / HOLD; H02 HIGH COLLISION / HOLD. |
| AI NOMAD | N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data; N02 — Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage | Parcel rough-handling recognition already fuses acceleration, angular velocity and pressure. Logistics IMU trajectory reconstruction exists. A recent parcel-monitoring patent describes 3D package reconstruction combined with inertial impact sensing. | Do not claim generic 3D parcel/luggage tracking or impact-event recognition. N01 must remain event reconstruction/exposure, not damage diagnosis. Any 3D state should be a constrained intermediate representation, not a replacement topic. N02 is a separate reopened candidate and must not be conflated with N01. | N01 HIGH COLLISION / HOLD; N02 NOT SCREENED / HOLD in the canonical G1 status. |
| PUI89 AI Global SUV | V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions; V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | 2025–2026 work already estimates urban flood depth from traffic cameras, LiDAR/DEM and refraction; vehicle-as-flood-gauge research also exists. Broad 3D road/water perception is crowded. | Investigate vehicle-motion-conditioned road/water geometry, sensor observability and fault-aware abstention only if the exact vehicle-centric formulation is distinguishable from camera/LiDAR flood-depth methods. | HIGH COLLISION / HOLD. |
| AI Step-Through Scooter | M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment; M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Flood-depth estimation from cameras, reference objects and LiDAR/DEM overlaps strongly with M01/V01. Motorcycle stability and roll/sideslip estimation are established for M02. | Preserve the rider-view geometry and two-wheel-specific operating envelope; do not claim generic flood-depth or roll-angle estimation as novel. Any 3D method must prove a distinct viewpoint, physical target and outcome versus V01. | HIGH COLLISION / HOLD. |

## 4. Closest-work evidence log

### Coconut Harvest AI / C02
- Liu et al. (2025), *A new occlusion-avoidance and dual-view fruit localization method with a 6-DoF manipulator for orchard harvesting*, Computers and Electronics in Agriculture. https://doi.org/10.1016/j.compag.2025.110634
- Hu et al. (2026), *Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions*, Computers and Electronics in Agriculture. https://doi.org/10.1016/j.compag.2025.111221
- Liu et al. (2026), *Surface reconstruction of orchard crops under weak covisibility enhanced by iterative semantic cues and geometric priors*, Computers and Electronics in Agriculture. https://doi.org/10.1016/j.compag.2026.111989
- Jing et al. (2024), *End-to-end stereo matching network with two-stage partition filtering for full-resolution depth estimation and precise localization of kiwifruit for robotic harvesting*. https://doi.org/10.1016/j.compag.2024.109333

### PUI89 Sentinel / S01-S02
- Oh et al. (2024), *TRIP: Terrain Traversability Mapping With Risk-Aware Prediction for Enhanced Online Quadrupedal Robot Navigation*. https://arxiv.org/abs/2411.17134
- Kim et al. (2025), *PTS-Map: Probabilistic Terrain State Map for Uncertainty-Aware Traversability Mapping in Unstructured Environments*. https://doi.org/10.1109/LRA.2024.3519859
- Zhao et al. (2026), *Gait-Aware quadruped 3D mapping in challenging environments with complex terrain*. https://doi.org/10.1016/j.isprsjprs.2026.02.010
- (2026), *Learning Policy-Dependent Traversability for Terrain-Aware Quadruped Navigation*. https://doi.org/10.1109/TASE.2026.3696520

### AI HOME / H01-H02
- Jeong & Park (2025), *Privacy-preserving labeling-free occupancy counting sensor based on ToF camera and clustering*. https://doi.org/10.4218/etrij.2025-0022
- (2026), *Radar Tracking Transformer for Privacy-Preserving Human 3D Box and Skeleton Tracking on mmWave Point Clouds*. https://doi.org/10.1109/TCE.2026.3715821
- Lu (2024), *Enhancing real-time nonintrusive occupancy estimation in buildings via knowledge fusion network*. https://doi.org/10.1016/j.enbuild.2023.113812
- Existing PUI89 G1 screen already records H02 as HIGH_COLLISION / HOLD. This new 3D screen does not reopen or clear H02.

### AI NOMAD / N01-N02
- Zhang et al. (2026), *A lightweight framework for recognizing rough handling behaviours in parcel logistics*. https://doi.org/10.1016/j.measurement.2025.119693
- Du et al. (2025), *Channel-attention-based TCN-Transformer for recognition of rough handling in parcels*. https://doi.org/10.1088/1361-6501/ae0c29
- (2023), *IMU Networks for Trajectory Reconstruction in Logistics Applications*. https://doi.org/10.3390/s23187838
- Patent record surfaced in search: CN122089188B, express package real-time status monitoring using 3D vision and inertial sensing. https://eureka.patsnap.com/patent/CN122089188B
- Existing G1 status records N01 HIGH_COLLISION / HOLD and N02 NOT SCREENED / HOLD. Patent claim review is not complete.

### PUI89 AI Global SUV / V01-V02
- (2025), *Depth estimation in urban flooding using surveillance cameras and high-resolution LiDAR data*. https://doi.org/10.1016/j.envsoft.2025.106572
- Qin & Shen (2025), *Refraction-based waterlogging depth measurement using solely traffic cameras for transparent flood monitoring*. https://doi.org/10.1016/j.jhydrol.2025.132917
- (2026), *Sensing urban road inundation risk during extreme rainfall via a Vehicle-as-Flood-Gauge approach*. https://doi.org/10.1080/17538947.2026.2657148
- (2026), *A deep learning method for identifying waterlogging depth on urban roadways from surveillance camera images*. https://doi.org/10.1016/j.rsase.2025.101827

### AI Step-Through Scooter / M01-M02
- The M01 closest-work set includes the same 2025–2026 road-flood depth methods listed under V01; this overlap must be explicitly resolved rather than duplicated as two generic flood-depth papers.
- Sum et al. (2026), *Predicting motorcycle crash severity on Thailand's curved roadways: A deep learning approach*. https://doi.org/10.1016/j.iatssr.2026.02.009
- Existing PUI89 G1 screen records M02 HIGH_COLLISION / HOLD for broad stability-estimation claims.

## 5. Provisional priority — what to investigate next

This is a priority for *further screening and implementation feasibility*, not a novelty ranking or acceptance prediction.

1. **C02 — first 3D engineering candidate.** It already has a 3D-specific canonical scope and deterministic geometric GT. The narrow candidate to test is uncertainty-calibrated localization/observability under weak co-visibility, compounded occlusion and calibration perturbation. Closest-work collision is high; proceed only if a full-text comparison finds a defensible difference.
2. **S02 — second candidate for a physics-focused study.** Use 3D terrain/contact geometry as an explanatory input, but keep the canonical question about separating terrain-induced vibration from robot anomalies. A 3D map alone is not the contribution.
3. **N01 — do not prioritize as a generic 3D trajectory paper.** The logistics IMU and parcel rough-handling literature plus the surfaced 3D/IMU patent create direct collision.
4. **H01/H02, V01 and M01 — do not prioritize generic 3D mapping.** The closest-work signals are already dense, and V01/M01 have substantial shared flood-depth prior art.

**Current strongest defensible statement:** C02 is the most direct 3D implementation candidate, but there is not yet a strongest *novelty-cleared* candidate. Do not call C02 Novelty PASS or Q1-ready.

## 6. Required next gate before Novelty PASS

For the selected candidate only:
1. Freeze one precise claim and list its necessary elements.
2. Retrieve and read the full text of the closest papers; record exact methods, assumptions, datasets, labels, metrics and limitations.
3. Search patent families by keywords, CPC classes, inventors/assignees and citations; verify family members, priority dates, legal status and claim text.
4. Build a claim-element comparison chart against the closest papers and independent patent claims.
5. Define a falsifiable contribution that is not merely a combination of known components without a demonstrated technical effect.
6. Pre-register baselines, ablations, counterfactual interventions, OOD splits, uncertainty metrics and stop conditions.
7. Only then issue PASS / CONDITIONAL-HOLD / REJECT. Novelty clearance does not imply Q1 acceptance.

## 7. Evidence and implementation boundaries

- This document is a literature-screening artifact only: **DOCUMENTED**.
- No new 3D model, dataset, labels, training, test or physical validation was implemented by this screen.
- Existing AI HOME single-wall analytic renderer remains a limited synthetic geometry scaffold; it is not a general reconstruction system and does not prove novelty.
- Do not use human annotation, manual label correction or pseudo-labels. Automatic GT must come from known geometry, simulator state, physics, sensor measurements and deterministic rules; unsupported cases remain UNKNOWN.
- Keep synthetic and physical evidence separate.
- Zero-cost/local-first constraint remains in force. No paid APIs, cloud/GPU, datasets or services; no Kaggle.
- No GitHub Actions, merge, deployment, canonical registry edit or topic renaming is part of this work.

## 8. References to PUI89 source-of-truth artifacts

- `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`
- `docs/q1-publication/PUI89_G1_PRELIMINARY_LITERATURE_SCREEN_12_TOPICS_20261217.md`
- `docs/q1-publication/PUI89_G1_TOPIC_STATUS_20261217.csv`
- `docs/q1-publication/PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md`
- `docs/q1-publication/PUI89_RESEARCH_NOVELTY_FRAMEWORK_V4_20261217.md`
