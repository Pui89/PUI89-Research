# PUI89 Candidate Research Audit Checkpoint — 2026-12-18

**Status:** DOCUMENTED / PRELIMINARY LITERATURE COLLISION SCREEN  
**Decision rule:** Research Quality over Topic Count  
**Evidence limitation:** This checkpoint records search-result and accessible-abstract evidence. It is NOT a completed full-text systematic review and grants NO NOVELTY PASS. Full-text review, method-by-method comparison, and reproducibility/ground-truth feasibility checks remain required.

## 1. Executive decisions

| Candidate | Current decision | Reason | Next gate |
|---|---|---|---|
| S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | HOLD / REFRAME TEST | Quadruped fault diagnosis, terrain recognition, slip detection and sensor dropout are already studied. A potentially distinct question is simultaneous causal disentanglement of terrain excitation, robot faults and sensor faults, with calibrated abstention under unidentifiable cases. This gap is not yet proven. | Compare full texts and determine whether simultaneous causes and identifiability/abstention are genuinely absent. |
| M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | REJECT CURRENT FORMULATION; replacement candidate may be screened | Motorcycle lean/roll estimation and fault detection of roll-angle estimation have prior work; sensor fusion and sensor-failure-aware two-wheeler safety are also covered. Adding physics guidance alone is insufficient novelty. | Only reopen with a substantially different, testable question beyond lean-angle estimation/fault detection. |
| N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data | REJECT CURRENT FORMULATION | 2026 work already detects rough parcel handling using smartphone inertial data and unsupervised models; another 2026 study uses multimodal sensors and temporal deep learning for rough-handling behaviour recognition. | Do not retain event detection/classification as the core claim. A replacement must go beyond handling recognition and demonstrate a distinct scientific contribution. |
| M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | HOLD / NARROW | Vehicle/wheel-based flood-depth estimation, geometry-aware vehicle flood estimation, and motorcycle VLM hazard reasoning already exist. Rider-view two-wheel-specific observability may be narrower, but the available search evidence does not establish novelty. | Full-text audit of rider-view camera geometry, waterline observability, two-wheel-specific reference geometry, uncertainty and safety decision limits. |

## 2. Evidence collision register

### S02 — Quadruped terrain/fault disentanglement

Relevant prior work:
- Elazab et al. (2026), *Physics-informed ensemble learning for hierarchical fault diagnosis in quadruped robots*. Search result describes simulated fault diagnosis including leg slip and sensor dropout. https://doi.org/ (DOI not confirmed in this checkpoint; verify from publisher record before citation in a manuscript).
- Chang et al. (2026), *Real-Time Terrain Recognition for Quadruped Robots*. Search result describes IMU and actuator/proprioceptive signals for terrain recognition and slip detection. Publisher/full-text metadata must be verified.
- Hong et al. (2026), *A Terrain Perception Method for Quadruped Robots Based on Acoustic Signal Fusion*. Search result describes acoustic, IMU and joint-encoder fusion for terrain classification. Publisher/full-text metadata must be verified.

Potential differentiator to test, not to claim: simultaneous multi-cause attribution when terrain-induced excitation and robot/sensor faults co-occur, including an explicit UNKNOWN/abstain outcome when causes are not identifiable. This is a hypothesis for literature testing, not established novelty.

### M02 — Two-wheel stability and sensor faults

Relevant prior work:
- Lisanti et al., *Fault detection in roll angle estimation for two-wheeled vehicles* (2012): fault taxonomy and fault detection for inertial-sensor-based roll-angle estimation, with real-motorcycle tests and artificially generated coherence/hardware faults. https://www.mobility-compass.eu/
- Mimmo & Zanzi (2025), *High-Performance Motorbike Lean Angle Estimation*, IEEE Transactions on Control Systems Technology. https://doi.org/10.1109/TCST.2025.3570866
- (2026), *Lean angle estimation for single-track vehicles using inertial drift compensation*, experimentally validated on a motorcycle. https://doi.org/10.1080/00423114.2026.2682933
- (2026), *A multi-layer functional safety framework integrating sensor fusion predictive collision detection and intelligent emergency response for powered two-wheelers in urban traffic*. https://doi.org/10.1007/s44465-026-00047-8

Decision: the current title overlaps with existing roll/lean estimation and fault-detection work. Do not proceed under the current formulation.

### N01 — Parcel/luggage handling events

Relevant prior work:
- Abeykoon & Suliman (2026), *Detecting Rough Handling Events in Parcel Transportation using Unsupervised Learning*, Journal of Engineering Technology and Applied Physics, 8(2), 134–141. Uses smartphone inertial data and evaluates Isolation Forest and LSTM autoencoder across handling/transport conditions. https://doi.org/10.33093/jetap.2026.8.2.18
- Zhang et al. (2026), *A lightweight framework for recognizing rough handling behaviours in parcel logistics*, Measurement 259, 119693. Search record describes multimodal sensor input and a TCN-LSTM attention architecture. https://doi.org/10.1016/j.measurement.2025.119693

Decision: rough-handling event detection/recognition is not a defensible novelty claim by itself. Any replacement must be a distinct task, not a renamed classifier.

### M01 — Rider-view floodwater depth

Relevant prior work:
- (2026), *Sensing urban road inundation risk during extreme rainfall via a Vehicle-as-Flood-Gauge approach*. Uses vehicle wheels in social-media images as flood-level references. https://doi.org/10.1080/17538947.2026.2657148
- (2026), *Mask-Guided Object Detection for Vehicle-Based Urban Floodwater-Level Recognition from Crowdsourced Street-Level Images*. Uses vehicle-centred imagery and water segmentation. https://doi.org/10.3390/w18151845
- Ampofo et al. (2026), *Vehicle Geometry-Aware Flooding Depth Estimation from Traffic Images*, IEEE Access 14, 166709–166724. https://doi.org/10.1109/ACCESS.2026.3746267
- Elnoor et al. (2026), *VLM-Based Advanced Rider Assistance System for Motorcycle Safety* (arXiv preprint). Describes motorcycle-specific semantic hazard perception and risk maps. Verify current version and full text before relying on details. https://arxiv.org/

Potential differentiator to test: whether rider-mounted viewpoint and two-wheel geometry create a distinct observability problem not addressed by vehicle-wheel or traffic-camera approaches. This remains unproven.

## 3. Portfolio action

1. Do not award NOVELTY PASS to S02, M02, N01 or M01 from this checkpoint.
2. Stop N01 in its current event-detection formulation.
3. Do not continue M02 under its current broad stability-anomaly/fault-detection formulation.
4. Keep S02 and M01 on HOLD only for tightly scoped full-text collision audits.
5. Do not force replacement topics to preserve product coverage or a total of 12.
6. Do not change the canonical registry in this checkpoint. Registry changes require a separately reviewed decision record.
7. Do not begin model training, claim experimental results, or write a novelty claim until the corresponding question passes the full-text, ground-truth, rights, and reproducibility gates.

## 4. Required next evidence

For each candidate retained after this checkpoint, record:
- closest prior papers and accessible full-text URLs;
- exact research question and contribution of each prior paper;
- method, sensors/modalities, datasets, baselines and evaluation protocol;
- limitations explicitly acknowledged by the authors;
- precise difference proposed by PUI89 and why it is scientifically material;
- lawful data/rights and automatic-ground-truth feasibility;
- reproducible, zero-cost experimental plan;
- a decision of NOVELTY PASS, REFRAME, HOLD or REJECT with reviewer rationale.

**Current result:** 0 NOVELTY PASS. This checkpoint is a preliminary screening artifact, not a completed novelty audit.
