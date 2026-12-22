# PUI89 12-Topic Literature Evidence Register

**Date:** 2026-12-22  
**Branch:** `papers/q1-canonical-alignment-parallel-20261221`  
**Status:** Preliminary source-verified seed register; not a completed systematic review or novelty clearance.

## Rules
- Sources below were located and their landing-page metadata/abstract or institutional record checked during this research pass.
- This is a discovery register, not a claim that the literature search is exhaustive.
- Cite a source in a submission only after verifying complete author list, exact title, venue, volume/pages/article number, DOI, publication version, and the claim supported.
- A source being accessible on the web does not establish dataset reuse rights.
- Do not assert novelty from an absence of search hits. Search databases, patents and closest competing methods systematically.

## C01
- **Divyanth et al. (2022).** Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting. *Foods 11(23), 3903*. https://doi.org/10.3390/foods11233903
  - **Relevance / required differentiation:** Directly establishes coconut cluster detection under occlusion; therefore generic coconut visual classification/detection is not novel. Differentiate only by the strictly bounded four-group external appearance taxonomy, deterministic synthetic GT and invariance/abstention evaluation.
- **(2021).** Detection of maturity stages of coconuts in complex background using Faster R-CNN model. *Biosystems Engineering 202, 119–132*. https://doi.org/10.1016/j.biosystemseng.2020.12.002
  - **Relevance / required differentiation:** Maturity-stage recognition is established. The present work explicitly does not claim biological maturity or harvest readiness; must demonstrate the four appearance groups are a distinct operational target.
- **Fu et al. (2026).** Multi-target recognition and picking point location for intelligent coconut picking. *Computers and Electronics in Agriculture 243, 111429*. https://doi.org/10.1016/j.compag.2026.111429
  - **Relevance / required differentiation:** Very recent direct competitor on coconut cluster/stalk/leaf segmentation and picking-point localization. C01 must not claim generic coconut perception novelty.

## C02
- **Fu et al. (2026).** Multi-target recognition and picking point location for intelligent coconut picking. *Computers and Electronics in Agriculture 243, 111429*. https://doi.org/10.1016/j.compag.2026.111429
  - **Relevance / required differentiation:** Directly overlaps canopy target recognition and picking-point location. C02 must be narrowed to metric 3D target-centre reconstruction, uncertainty and observability under calibrated multi-view/RGB-D geometry; compare against this task family.
- **Zhang et al. (2023).** Developing non-invasive 3D quantificational imaging for intelligent coconut analysis system with X-ray. *Plant Methods 19, 24*. https://doi.org/10.1186/s13007-023-01002-4
  - **Relevance / required differentiation:** Existing coconut 3D quantification uses CT for internal fruit structure; distinguish external orchard-view localization and occlusion uncertainty, not generic '3D coconut reconstruction'.
- **Divyanth et al. (2022).** Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting. *Foods 11(23), 3903*. https://doi.org/10.3390/foods11233903
  - **Relevance / required differentiation:** Occlusion-aware cluster detection is established. Novelty cannot be claimed for occlusion alone.

## S01
- **Haddeler et al. (2022).** Traversability analysis with vision and terrain probing for safe legged robot navigation. *Frontiers in Robotics and AI*. https://pmc.ncbi.nlm.nih.gov/articles/PMC9441904/
  - **Relevance / required differentiation:** Existing quadruped traversability integrates geometry, semantics and active probing/collapsibility, with simulation and physical validation. Novelty must not be generic terrain mapping; focus on robot/gait-conditioned calibrated risk and explicit false-safe/UNKNOWN evaluation.
- **(2022).** Pressing and Rubbing: Physics-Informed Features Facilitate Haptic Terrain Classification for Legged Robots. *IEEE Robotics and Automation Letters 7(3), 5990–5997*. https://doi.org/10.1109/LRA.2022.3160833
  - **Relevance / required differentiation:** Physics-informed tactile terrain features are established. Proposed contribution needs a different decision target and robust cross-robot/gait evaluation.
- **Haddeler et al. (2023).** Real-time terrain anomaly perception for safe robot locomotion using a digital double framework. *Robotics and Autonomous Systems 169, 104512*. https://doi.org/10.1016/j.robot.2023.104512
  - **Relevance / required differentiation:** Digital-double terrain anomaly perception is established; avoid broad digital-twin novelty.

## S02
- **Pookkuttath et al. (2023).** AI-Enabled Vibrotactile Feedback-Based Condition Monitoring Framework for Outdoor Mobile Robots. *Mathematics 11(18), 3804*. https://doi.org/10.3390/math11183804
  - **Relevance / required differentiation:** Direct overlap: separates terrain- and system-generated vibration classes using IMU and motor current and validates outdoor robot cases. S02 must define a sharper contribution such as causal source attribution under controlled counterfactuals and held-out gait/terrain/fault shifts.
- **Pookkuttath et al. (2023).** AI-Enabled Condition Monitoring Framework for Outdoor Mobile Robots Using 3D LiDAR Sensor. *Mathematics 11(16), 3594*. https://doi.org/10.3390/math11163594
  - **Relevance / required differentiation:** Direct prior work uses LiDAR motion/vibration cues and classifies system versus terrain abnormalities. Novelty gate must compare inputs, causal labels and evaluation design.
- **Brooks, Iagnemma & Dubowsky (2005).** Vibration-based Terrain Analysis for Mobile Robots. *IEEE International Conference on Robotics and Automation*. https://www.cds.caltech.edu/~murray/dgc05/upload/d/dd/Terrain_Classification_Vibration.pdf
  - **Relevance / required differentiation:** Foundational vibration-based terrain classification. Do not claim first use of vibration for terrain recognition.

## H01
- **Tan et al. (2022).** Multimodal sensor fusion framework for residential building occupancy detection. *Energy and Buildings 258, 111828*. https://doi.org/10.1016/j.enbuild.2021.111828
  - **Relevance / required differentiation:** Direct occupancy-fusion prior including environmental, image and acoustic modalities and cross-building evaluation. Differentiate identity-free, bounded-retention, anonymous count inference and privacy threat-model metrics.
- **Kashinath et al. (2021).** PIRMedic: A Physics-based Fault Diagnosis for Passive Infra-Red (PIR) Sensors. *ACM BuildSys 2021*. https://www.microsoft.com/en-us/research/publication/pirmedic-a-physics-based-fault-diagnosis-for-passive-infra-red-pir-sensors/
  - **Relevance / required differentiation:** PIR sensor failures and physics-based diagnosis are established. Occupancy study should account for sensor faults and avoid treating PIR as complete ground truth.

## H02
- **Kashinath et al. (2021).** PIRMedic: A Physics-based Fault Diagnosis for Passive Infra-Red (PIR) Sensors. *ACM BuildSys 2021*. https://www.microsoft.com/en-us/research/publication/pirmedic-a-physics-based-fault-diagnosis-for-passive-infra-red-pir-sensors/
  - **Relevance / required differentiation:** Strong prior on physics-based PIR sensor fault diagnosis; H02 must distinguish multi-hazard evidence-quality fusion and cross-modal correlated faults, not generic sensor fault detection.
- **Tan et al. (2022).** Multimodal sensor fusion framework for residential building occupancy detection. *Energy and Buildings 258, 111828*. https://doi.org/10.1016/j.enbuild.2021.111828
  - **Relevance / required differentiation:** Multimodal residential sensing and fusion are established; include as fusion baseline and explain hazard-specific state/validity formulation.

## N01
- **Junker et al. (2008).** Gesture spotting with body-worn inertial sensors to detect user activities. *Pattern Recognition 41(6), 2010–2024*. https://doi.org/10.1016/j.patcog.2007.11.016
  - **Relevance / required differentiation:** Inertial event spotting and temporal segmentation are established. N01 must avoid generic IMU activity-recognition novelty.
- **(2021).** Classifying diverse manual material handling tasks using a single wearable sensor. *Applied Ergonomics 93, 103386*. https://doi.org/10.1016/j.apergo.2021.103386
  - **Relevance / required differentiation:** IMU-based handling task classification is established, although it concerns human-worn sensors rather than luggage-mounted rigid-body state.
- **Bock et al. (2025).** Temporal Action Localization for Inertial-based Human Activity Recognition. *ACM presentation / paper record*. https://www.youtube.com/watch?v=ffpeRwLZFXI
  - **Relevance / required differentiation:** Temporal localization for inertial signals is an active direction; verify the peer-reviewed paper and final bibliographic record before citing in a submitted manuscript.

## N02
- **(2010).** Thermal analysis and modeling of embedded processors. *Computers & Electrical Engineering 36(1), 142–154*. https://doi.org/10.1016/j.compeleceng.2009.07.001
  - **Relevance / required differentiation:** Embedded processor thermal modelling is established. N02 novelty cannot be generic RC/grey-box thermal modelling; narrow to distinguish cooling degradation from ambient/workload changes and quantify constrained fan energy trade-offs.
- **(2018).** Modeling and monitoring of computer thermal behaviour using RC thermal networks. *Technical source; bibliographic details require verification*. https://publikacija.ru/images/PDF/2018/33/modeling-and-monitoring.pdf
  - **Relevance / required differentiation:** RC thermal-network modelling is established; use only after full metadata and peer-review status are verified.

## V01
- **Zamanizadeh et al. (2025).** Depth estimation in urban flooding using surveillance cameras and high-resolution LiDAR data. *Environmental Modelling & Software 192, 106572*. https://doi.org/10.1016/j.envsoft.2025.106572
  - **Relevance / required differentiation:** Direct prior on street-scale flood depth from camera calibration and LiDAR DEM projection, reporting validation. V01 must not claim first camera-based flood depth estimation; focus on moving vehicle/rider viewpoint, dynamic ego-pose, observability and calibrated abstention if supported.
- **US20250033658A1.** Floodwater risk assessment system for a vehicle. *US patent application*. https://patents.google.com/patent/US20250033658A1/en
  - **Relevance / required differentiation:** Patent describes vehicle cameras plus time-of-flight sensing and depth/flow-based risk notifications. A patent/claims review is essential before any vehicle flood-risk novelty or product claim.

## V02
- **(2021).** Sensor and Sensor Fusion Technology in Autonomous Vehicles: A Review. *Sensors*. https://pmc.ncbi.nlm.nih.gov/articles/PMC8003231/
  - **Relevance / required differentiation:** Review covers multimodal fusion and temporal calibration; asynchronous alignment is not itself novel. Define specific causal health-aware risk estimation and quantify degradation/abstention.
- **(2026).** From Modality Performance to Graceful Degradation: A PRISMA 2020 Systematic Review of Sensor Architectures for Autonomous Vehicles. *Sensors 26(16), 5316*. https://www.mdpi.com/1424-8220/26/16/5316
  - **Relevance / required differentiation:** Recent review emphasizes calibration, timestamps, jitter, clock drift, stale data and graceful degradation. Must compare with state-of-the-art fault-tolerant fusion.
- **(2022).** Estimating the Roll Angle for a Two-Wheeled Single-Track Vehicle Using a Kalman Filter. *Sensors 22(22), 8991*. https://doi.org/10.3390/s22228991
  - **Relevance / required differentiation:** Two-wheel roll estimation literature is relevant to M02; for V02 keep vehicle sensor timing/fault fusion distinct.

## M01
- **Zamanizadeh et al. (2025).** Depth estimation in urban flooding using surveillance cameras and high-resolution LiDAR data. *Environmental Modelling & Software 192, 106572*. https://doi.org/10.1016/j.envsoft.2025.106572
  - **Relevance / required differentiation:** Direct street-scale flood depth estimation prior. M01 must narrow to rider-mounted dynamic viewpoint and two-wheel-specific road geometry only if it demonstrates a measurable, non-obvious difference.
- **US20250033658A1.** Floodwater risk assessment system for a vehicle. *US patent application*. https://patents.google.com/patent/US20250033658A1/en
  - **Relevance / required differentiation:** Potential patent overlap in vehicle floodwater risk assessment; conduct claim-level FTO/novelty review before claiming novelty.

## M02
- **Chuang et al. (2022).** Estimating the Roll Angle for a Two-Wheeled Single-Track Vehicle Using a Kalman Filter. *Sensors 22(22), 8991*. https://doi.org/10.3390/s22228991
  - **Relevance / required differentiation:** Existing IMU/velocity Kalman roll-angle estimation. M02 must not claim roll estimation novelty; focus on physics-residual separation of road disturbance, instability and sensor faults.
- **Lisanti et al. (2012).** Fault detection in roll angle estimation for two-wheeled vehicles. *Conference paper record*. https://www.mobility-compass.eu/?detail-publ=https%3A%2F%2Fwww.mobility-compass.eu%2Fwork%2Fftunivbergamo_oai_aisberg.unibg.it_1044628620&person=https%3A%2F%2Fwww.mobility-compass.eu%2Fperson%2F0000-0001-6889-6219&view=detail
  - **Relevance / required differentiation:** Prior work explicitly studies reliability and fault detection for two-wheel roll estimates. The novelty gap is narrow and must be proven against this work.

## Topic-specific review gaps

- **C01/C02:** Complete search for coconut external appearance taxonomies, multi-view orchard geometry, fruit instance reconstruction, uncertainty under occlusion, and synthetic-to-real evaluation. Recent 2026 coconut picking work is a close competitor.
- **S01/S02:** Complete search across legged locomotion, contact-aware traversability, terrain probing, vibration source separation, system identification, fault diagnosis and digital twins. Existing physical robot studies raise the bar beyond synthetic-only claims.
- **H01/H02:** Complete search across privacy threat models, anonymous occupancy counting, non-camera sensing, sensor-health diagnosis, multimodal hazard detection and false-alarm calibration.
- **N01:** Complete search across object-mounted IMU, luggage/baggage state recognition, temporal action localization, wheel/handle/contact sensing, and patent claims. Existing generic inertial activity segmentation is substantial prior art.
- **N02:** Complete search across compact thermal RC networks, fan/heat-sink degradation diagnosis, workload/ambient disentanglement, embedded AI thermal control, and patents. Existing processor thermal modelling is substantial prior art.
- **V01/M01:** Complete search across vehicle-mounted water-depth estimation, camera/LiDAR/DEM fusion, dynamic camera pose, moving platform geometry, flood-risk patents and two-wheel-specific limitations.
- **V02/M02:** Complete search across asynchronous multimodal fusion, sensor health, timing uncertainty, graceful degradation, motorcycle dynamics, roll-angle estimation and fault diagnosis.

## Review decision

**No topic is novelty-cleared by this register.** C01, C02, S01, S02, H01, H02, V01, V02, M01 and M02 require narrower claim-level differentiation against identified prior work. N01 and N02 remain HOLD. All 12 require further systematic searches and a documented closest-work table before journal submission.


## Cross-topic evaluation and synthetic-data benchmark sources (added 2026-12-22)

- **Dong et al. (2024).** *MultiOOD: Scaling Out-of-Distribution Detection for Multiple Modalities.* NeurIPS 2024. https://papers.nips.cc/paper_files/paper/2024/file/e969483cbae5a24df038fb5847f5b8b0-Paper-Conference.pdf
  - **Relevance:** Multimodal OOD benchmark and modality discrepancy/outlier synthesis. Supports explicit modality-shift and OOD testing; also means generic multimodal OOD detection is not a novel contribution by itself.
- **Liao et al. (2025).** *Benchmarking Multi-modal Semantic Segmentation under Sensor Failures: Missing and Noisy Modality Robustness.* CVPR Workshops 2025. https://www.openaccess.thecvf.com/content/CVPR2025W/TMM-OpenWorld/papers/Liao_Benchmarking_Multi-modal_Semantic_Segmentation_under_Sensor_Failures_Missing_and_Noisy_CVPRW_2025_paper.pdf
  - **Relevance:** Explicit entire/random missing-modality and noisy-modality tests. Apply the same distinction to H02/V02 and relevant multimodal topics; do not claim novelty for simple sensor-dropout evaluation.
- **Ge et al. (2024).** *BEHAVIOR Vision Suite: Customizable Dataset Generation via Simulation.* CVPR 2024. https://openaccess.thecvf.com/content/CVPR2024/papers/Ge_BEHAVIOR_Vision_Suite_Customizable_Dataset_Generation_via_Simulation_CVPR_2024_paper.pdf
  - **Relevance:** Configurable simulation across scene/object/camera parameters and controlled domain shift. Supports documenting controllable factors and simulation realism limits; simulation itself is not novel.
- **Singh et al. (2024).** *Is Synthetic Data all We Need? Benchmarking the Robustness of Models Trained with Synthetic Images.* CVPR Workshop 2024. https://openaccess.thecvf.com/content/CVPR2024W/SyntaGen/papers/Singh_Is_Synthetic_Data_all_We_Need_Benchmarking_the_Robustness_of_CVPRW_2024_paper.pdf
  - **Relevance:** Reports synthetic-trained models' robustness trade-offs and sensitivity to real-world noise. Supports explicit synthetic-only claim boundaries and a separate physical transfer evaluation.
- **Kahl et al. (2024).** *ValUES: A Framework for Systematic Validation of Uncertainty Estimation in Semantic Segmentation.* arXiv:2401.08501. https://arxiv.org/abs/2401.08501
  - **Relevance:** Controlled ambiguity and shift, ablations, calibration, failure detection, OOD and risk-oriented uncertainty evaluation. Supports treating calibration/abstention as measured endpoints, not merely adding an uncertainty head.

These sources inform evaluation design across the portfolio; they do not establish topic-specific novelty. Full author/venue/page/DOI metadata and the exact claim supported must be checked before submission.
