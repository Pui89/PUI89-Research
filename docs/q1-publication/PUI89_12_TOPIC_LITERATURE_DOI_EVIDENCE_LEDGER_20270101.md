# PUI89 — 12-Topic Literature and DOI Evidence Ledger

**Snapshot:** 2027-01-01  
**Scope:** Canonical 12 topics in `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Status:** INITIAL DOI-VERIFIED SOURCE LEDGER — NOT A SYSTEMATIC REVIEW, NOT NOVELTY CLEARANCE, NOT Q1 JOURNAL SELECTION.

## Interpretation and evidence rules

1. A DOI and bibliographic record were checked against publisher, PubMed, institutional repository or recognized scholarly index records on the snapshot date.
2. “Open full text” means a publisher or repository full-text page/PDF is accessible; it does **not** mean the entire paper has been critically appraised.
3. “Abstract/metadata only” means only the bibliographic record and/or abstract were accessible in this pass. Do not infer methods or results beyond the abstract.
4. A paper is “adjacent prior art” unless its exact task, context, GT, method and evaluation are directly comparable. No paper below independently establishes PUI89 novelty.
5. No PRISMA search flow, exhaustive database search, citation snowballing, patent landscape, claim chart, journal quartile, APC or zero-fee status is certified by this ledger.
6. N02 remains explicit novelty HOLD. C02 localization does not imply reachability or safety. M01/V01 water-depth work does not imply safe crossing/riding.

## Topic-by-topic source register

### C01 — Automatic Coconut Appearance-Group Classification under Visual Variations

- **Kirk, R., Cielniak, G., & Mangan, M. (2020).** *L*a*b*Fruits: A Rapid and Robust Outdoor Fruit Detection System Combining Bio-Inspired Features with One-Stage Deep Learning Networks.* Sensors, 20(1), 275. DOI: [10.3390/s20010275](https://doi.org/10.3390/s20010275). **Access:** publisher full text (open access). **Relevance:** fruit appearance and outdoor illumination/occlusion variability. **Boundary:** fruit detection, not four coconut external-appearance groups.
- **Parvathi, S., & Tamil Selvi, S. T. (2021).** *Detection of maturity stages of coconuts in complex background using Faster R-CNN model.* Biosystems Engineering, 202, 119–132. DOI: [10.1016/j.biosystemseng.2020.12.002](https://doi.org/10.1016/j.biosystemseng.2020.12.002). **Metadata verified:** author names and bibliographic details cross-checked against the article record/full text in [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC9737954/). **Access:** abstract/metadata in this pass; full-text critical appraisal remains pending. **Relevance:** closest coconut vision prior art. **Critical boundary:** maturity-stage classification is explicitly outside C01's declared target; this paper is a novelty-risk comparator, not evidence that C01 is novel.
- **Chen, J., et al. (2021).** *Detecting ripe fruits under natural occlusion and illumination conditions.* Computers and Electronics in Agriculture, 190, 106450. DOI: [10.1016/j.compag.2021.106450](https://doi.org/10.1016/j.compag.2021.106450). **Access:** abstract/metadata. **Relevance:** natural occlusion and illumination changes.

**Appraisal still required:** compare operational four-group definitions, appearance-rule provenance, domain shifts, class overlap and whether the proposed labels are genuinely distinct from maturity/quality labels.

### C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction

- **Chen, J., Wu, D., Song, P., Deng, F., He, Y., & Pang, S. (2020).** *Multi-View Triangulation: Systematic Comparison and an Improved Method.* IEEE Access, 8, 21017–21027. DOI: [10.1109/ACCESS.2020.2969082](https://doi.org/10.1109/ACCESS.2020.2969082). **Access:** institutional repository record indicates open access; full methods appraisal pending. **Relevance:** triangulation under noisy multi-view projections.
- **Civetta, C. A., DeVries, L. D., Costello, D. H., et al. (2025).** *Uncertainty Informed Position Estimation Using Multi-view Cameras.* Journal of Intelligent & Robotic Systems, 111, 43. DOI: [10.1007/s10846-025-02241-4](https://doi.org/10.1007/s10846-025-02241-4). **Access:** publisher full text open access. **Relevance:** uncertainty-aware multi-view position estimation.
- **Cigarini, N., Colletti, D. P., Bruschetta, M., & Cenedese, A. (2025).** *Temporal-redundant triangulation algorithm in small scale camera network systems.* IFAC-PapersOnLine, 59(25), 101–106. DOI: [10.1016/j.ifacol.2025.11.932](https://doi.org/10.1016/j.ifacol.2025.11.932). **Access:** abstract/complimentary article record. **Relevance:** calibration-error robustness and temporal redundancy.
- **Guan, L., Franco, J.-S., & Pollefeys, M. (2010).** *Multi-view Occlusion Reasoning for Probabilistic Silhouette-Based Dynamic Scene Reconstruction.* International Journal of Computer Vision, 90, 283–303. DOI: [10.1007/s11263-010-0341-y](https://doi.org/10.1007/s11263-010-0341-y). **Access:** author/repository PDF record. **Relevance:** multi-view occlusion reasoning.

**Appraisal still required:** compare exact camera geometry, view-count assumptions, occlusion masks, object geometry, range error, calibration uncertainty, uncertainty coverage and independent scenario holdouts. The new PUI89 triangulation baseline is synthetic-only and must not be claimed as novel.

### S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation

- **Kang, P., Mu, X., Xu, W., & Xu, Y. (2023).** *State estimation and traversability map construction method of a quadruped robot on soft uneven terrain.* Journal of Field Robotics, 40(5), 1130–1150. DOI: [10.1002/rob.22175](https://doi.org/10.1002/rob.22175). **Access:** publisher record; full text access may be restricted. **Relevance:** robot-specific state and terrain mapping.
- **Haddeler, G., Chuah, M. Y. M., You, Y., Chan, J., Adiwahono, A. H., Yau, W. Y., & Chew, C.-M. (2022).** *Traversability analysis with vision and terrain probing for safe legged robot navigation.* Frontiers in Robotics and AI, 9, 887910. DOI: [10.3389/frobt.2022.887910](https://doi.org/10.3389/frobt.2022.887910). **Metadata verified:** full author list, title, journal, year and article number cross-checked against the [PubMed Central full-text record](https://pmc.ncbi.nlm.nih.gov/articles/PMC9441904/). **Access:** publisher full text open access. **Relevance:** combining vision and physical probing for legged-robot traversability; its simulation and preliminary lab work make it a strong comparator, not a validation source for PUI89.
- **Zhang, K., Yang, Y., Fu, M., & Wang, M. (2019).** *Traversability Assessment and Trajectory Planning of Unmanned Ground Vehicles with Suspension Systems on Rough Terrain.* Sensors, 19(20), 4372. DOI: [10.3390/s19204372](https://doi.org/10.3390/s19204372). **Access:** PubMed Central open access. **Relevance:** terrain geometry and vehicle/suspension-conditioned traversability.

**Appraisal still required:** distinguish quadruped geometry/gait-specific margins from universal safe-terrain labels; evaluate false-safe rate, contact support and uncertainty.

### S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies

- **Bledt, G., Wensing, P. M., Ingersoll, S., & Kim, S. (2018).** *Contact Model Fusion for Event-Based Locomotion in Unstructured Terrains.* IEEE ICRA 2018, 4399–4406. DOI: [10.1109/ICRA.2018.8460904](https://doi.org/10.1109/ICRA.2018.8460904). **Access:** publisher metadata/abstract; closed proceedings record. **Relevance:** contact-state/event fusion in unstructured terrain.
- **Huang, C., Hong, M., Wang, Y., et al. (2025).** *Technology and Method Optimization for Foot–Ground Contact Force Detection in Wheel-Legged Robots.* Sensors, 25(13), 4026. DOI: [10.3390/s25134026](https://doi.org/10.3390/s25134026). **Access:** publisher full text open access. **Relevance:** foot-ground contact-force sensing and validation.
- **Mohammadi, M., Lisini Baldi, T., Scheggi, S., & Prattichizzo, D. (2016).** *Fingertip Force Estimation via Inertial and Magnetic Sensors in Deformable Object Manipulation.* IEEE Haptics Symposium. DOI: [10.1109/HAPTICS.2016.7463191](https://doi.org/10.1109/HAPTICS.2016.7463191). **Access:** author PDF record. **Relevance:** inertial/contact force estimation; adjacent method only.

**Appraisal still required:** establish independent component ground truth, source identifiability, contact-event timing error, cross-terrain robustness and sensor-fault separation. Do not equate anomaly detection with certified fault diagnosis or recovery.

### H01 — Privacy-Preserving Identity-Free Occupancy Estimation

- **Shokrollahi, A., Persson, J. A., Malekian, R., Sarkheyli-Hägele, A., & Karlsson, F. (2024).** *Passive Infrared Sensor-Based Occupancy Monitoring in Smart Buildings: A Review of Methodologies and Machine Learning Approaches.* Sensors, 24(5), 1533. DOI: [10.3390/s24051533](https://doi.org/10.3390/s24051533). **Access:** publisher full text open access. **Relevance:** PIR occupancy sensing and ML methodology review.
- **Stamatescu, G., Chitu, C., & colleagues (2021).** *Privacy-Preserving Sensing and Two-Stage Building Occupancy Prediction Using Random Forest Learning.* Journal of Sensors, 2021, 8000595. DOI: [10.1155/2021/8000595](https://doi.org/10.1155/2021/8000595). **Access:** publisher metadata/abstract verified; full-text appraisal pending. **Relevance:** privacy-preserving occupancy estimation.

**Appraisal still required:** compare identity-free sensor channels, privacy threat model, false occupancy under pets/curtains/thermal reflections, abstention and whether any persistent or sensitive inference remains possible.

### H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment

- **Elhady, N. E., Jonas, S., Provost, J., & Senner, V. (2020).** *Sensor failure detection in ambient assisted living using association rule mining.* Sensors, 20(23), 6760. DOI: [10.3390/s20236760](https://doi.org/10.3390/s20236760). **Access:** publisher full text open access. **Relevance:** non-intrusive sensor fault detection/isolation under nondeterministic human behaviour.
- **Ghosh, N., Paul, R., Maity, S., Maity, K., & Saha, S. (2020).** *Fault Matters: Sensor data fusion for detection of faults using Dempster–Shafer theory of evidence in IoT-based applications.* Expert Systems with Applications, 162, 113887. DOI: [10.1016/j.eswa.2020.113887](https://doi.org/10.1016/j.eswa.2020.113887). **Access:** abstract/metadata; full text closed in this pass. **Relevance:** evidence-theoretic fusion and fault detection.

**Appraisal still required:** distinguish hazard truth from sensor-health/evidence state; assess contradictory modalities, missing sensors, UNKNOWN/ABSTAIN, false-safe rates and the boundary against certified detectors.

### N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data

- **Matić, T., Zidar, J., Aleksi, I., & Žagar, D. (2022).** *Smart Sticker Ultra-Low-Power Shock Detection in the Supply Chain.* Sensors, 22(11), 4003. DOI: [10.3390/s22114003](https://doi.org/10.3390/s22114003). **Access:** publisher full text open access. **Relevance:** package shock-event detection during handling and transport.
- **Böröcz, P., & Németh, Z. (2023).** *Impact Shock Events in Multimodal Container Transshipment for Packaging Testing.* FME Transactions, 51(2), 161–168. DOI: [10.5937/fme2302161N](https://doi.org/10.5937/fme2302161N). **Access:** open repository record. **Relevance:** measured transport/transshipment shock events and axis-specific impact statistics.
- **Plavecz, L., Karap, A., & Berezvai, S. (2025).** *Modeling MEMS accelerometer anchor velocity during package drop with a discrete impact model and a transfer function.* European Journal of Mechanics A/Solids, 114, 105739. DOI: [10.1016/j.euromechsol.2025.105739](https://doi.org/10.1016/j.euromechsol.2025.105739). **Access:** repository PDF record. **Relevance:** package-drop impact dynamics and accelerometer response.

**Appraisal still required:** compare event taxonomy, time alignment, sensor saturation/dropout, impact exposure versus actual damage and independent contact/impulse ground truth.

### N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage

- **Dey, S., Biron, Z. A., Tatipamula, S., Das, N., Mohon, S., Ayalew, B., & Pisu, P. (2016).** *Model-based real-time thermal fault diagnosis of Lithium-ion batteries.* Control Engineering Practice, 56, 37–48. DOI: [10.1016/j.conengprac.2016.08.002](https://doi.org/10.1016/j.conengprac.2016.08.002). **Access:** publisher metadata/abstract only in this pass. **Relevance:** thermal observer residuals and adaptive thresholds.
- **Dey, S., Biron, Z. A., Tatipamula, S., Das, N., Mohon, S., Ayalew, B., & Pisu, P. (2015).** *On-board thermal fault diagnosis of lithium-ion batteries for hybrid electric vehicle application.* IFAC-PapersOnLine, 28(15), 389–394. DOI: [10.1016/j.ifacol.2015.10.056](https://doi.org/10.1016/j.ifacol.2015.10.056). **Access:** publisher metadata/abstract. **Relevance:** residual-based thermal fault detection/isolation.
- **N02 novelty status:** HOLD. These are adjacent thermal-model/fault-diagnosis precedents, not proof that the exact mobile edge-AI luggage problem has been solved or that N02 is novel.

**Appraisal still required:** claim-level comparison of thermal network, heat-source model, cooling degradation modes, fan energy/control, workload scheduling, portable thermal envelope and closest patents. N02 must not be promoted to novelty-cleared without this work.

### V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions

- **Ampofo, K., Witherow, M. A., Rahman, M. M., Temtam, A., Wang, Y., & Cetin, M. (2026).** *Vehicle Geometry-Aware Flooding Depth Estimation from Traffic Images.* IEEE Access, 14, 166709–166724. DOI: [10.1109/ACCESS.2026.3746267](https://doi.org/10.1109/ACCESS.2026.3746267). **Access:** institutional repository abstract and bibliographic metadata. **Relevance:** vehicle-geometry-aware flood-depth estimation and viewpoint generalization.
- **Edjeou, W., Riahi, E., Gennesseaux, M., Cerezo, V., & Do, M.-T. (2024).** *Estimation of Road Wetness from a Passenger Car.* Lubricants, 12(1), 2. DOI: [10.3390/lubricants12010002](https://doi.org/10.3390/lubricants12010002). **Access:** publisher full text open access. **Relevance:** vehicle-derived road wetness estimation.
- **Riahi, E., Edjeou, W., Buisson, S., Gennesseaux, M., & Do, M.-T. (2022).** *Estimation of Water Depth on Road Surfaces Using Accelerometric Signals.* Sensors, 22(22), 8940. DOI: [10.3390/s22228940](https://doi.org/10.3390/s22228940). **Access:** publisher full text open access. **Relevance:** experimental water-depth estimation from wheel-arch acceleration.

**Appraisal still required:** distinguish road/water geometry estimation from safe-crossing decisions; test vehicle-scale/viewpoint shifts, sensor uncertainty, water-depth error and false-safe risk.

### V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention

- **Bosdelekidis, V., Bryne, T. H., Sokolova, N., & Johansen, T. A. (2022).** *Navigation Algorithm-Agnostic Integrity Monitoring based on Solution Separation with Constrained Computation Time and Sensor Noise Overbounding.* Journal of Intelligent & Robotic Systems, 106(1). DOI: [10.1007/s10846-022-01692-3](https://doi.org/10.1007/s10846-022-01692-3). **Access:** publisher full abstract and data/code availability statements. **Relevance:** integrity monitoring, sensor noise overbounding and solution separation.
- **[IEEE authors to verify from publisher]. (2026).** *Distributed State Estimation and Fault-Resilient Strategy for Safe Autonomous Driving under Multisensor Faults.* IEEE Systems Journal, early access. DOI: [10.1109/JSYST.2026.3720665](https://doi.org/10.1109/JSYST.2026.3720665). **Access:** IEEE abstract/metadata. **Relevance:** distributed fusion, sensor fault isolation and resilient state reconstruction.
- **Bader, K., Lussier, B., & Schön, W. (2017).** *A fault tolerant architecture for data fusion: A real application of Kalman filters for mobile robot localization.* Robotics and Autonomous Systems, 88, 11–23. DOI: [10.1016/j.robot.2016.11.015](https://doi.org/10.1016/j.robot.2016.11.015). **Access:** abstract/metadata. **Relevance:** practical fault-tolerant multisensor fusion.

**Appraisal still required:** asynchronous timestamp handling, uncertainty propagation, modality contradiction, integrity risk, selective prediction/abstention and the boundary between risk estimation and control authority.

### M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment

- **Riahi, E., et al. (2022).** *Estimation of Water Depth on Road Surfaces Using Accelerometric Signals.* Sensors, 22(22), 8940. DOI: [10.3390/s22228940](https://doi.org/10.3390/s22228940). **Access:** publisher full text open access. **Relevance:** road-water-depth estimation from vehicle vibration.
- **Edjeou, W., et al. (2024).** *Estimation of Road Wetness from a Passenger Car.* Lubricants, 12(1), 2. DOI: [10.3390/lubricants12010002](https://doi.org/10.3390/lubricants12010002). **Access:** publisher full text open access. **Relevance:** road wetness and vehicle-derived friction/response.
- **Sazara, C., Salahshour, B., Cetin, M., & Iftekharuddin, K. (2022).** *A Deep Learning Method for Floodwater Depth Prediction on Roadways from Side-View Real and Synthetic Images of Vehicles.* Journal of Big Data Analytics in Transportation, 4, 85–101. DOI: [10.1007/s42421-022-00056-5](https://doi.org/10.1007/s42421-022-00056-5). **Access:** abstract/repository record; full text not reviewed in this pass. **Relevance:** synthetic/real floodwater-depth prediction from vehicle images.

**Appraisal still required:** rider viewpoint, two-wheel stability envelope, depth error, water current/surface effects, and explicit no-safe-riding claims.

### M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults

- **Chuang, T.-Y., Zhang, X.-D., & Chen, C.-K. (2022).** *Estimating the Roll Angle for a Two-Wheeled Single-Track Vehicle Using a Kalman Filter.* Sensors, 22(22), 8991. DOI: [10.3390/s22228991](https://doi.org/10.3390/s22228991). **Access:** publisher full text open access. **Relevance:** IMU/velocity-based roll-angle and yaw-rate estimation for two-wheel vehicles.
- **Huang, T., Pan, H., & Sun, W. (2023).** *A sensor fault detection, isolation, and estimation method for intelligent vehicles.* Control Engineering Practice, 139, 105620. DOI: [10.1016/j.conengprac.2023.105620](https://doi.org/10.1016/j.conengprac.2023.105620). **Metadata verified:** author names and bibliographic details cross-checked against the [publisher record](https://www.sciencedirect.com/science/article/abs/pii/S0967066123001892) and [Open Ukrainian Citation Index record](https://ouci.dntb.gov.ua/en/works/45vxEVDl/). **Access:** abstract/metadata. **Relevance:** observer-based sensor fault detection and estimation in vehicle systems; the reported validation is simulation-based and does not establish asynchronous multimodal risk estimation.
- **Zhang, X., et al. (2022).** *Estimating the Roll Angle for a Two-Wheeled Single-Track Vehicle Using a Kalman Filter* is adjacent roll estimation, not evidence of instability anomaly detection under sensor faults.

**Appraisal still required:** distinguish roll/yaw estimation from instability anomaly detection; define fault/noise/road-disturbance identifiability and false-safe/false-alarm costs.

## Additional publisher-verified sources added on 2027-01-02

This update records additional directly relevant 2025–2027 publications checked during the current manuscript pass. Verification levels are stated conservatively: publisher/DOI metadata and abstracts were inspected unless a full-text inspection is explicitly noted. These records strengthen prior-art coverage but **do not complete a systematic review, establish novelty, or verify journal quartiles**.

### C01 — Coconut appearance and maturity imagery

- **Rajapaksha, P., Adikaram, K. K. L. B., & Palihakkara, I. (2026).** *Coconut Bunch Intelligence System: Image-Based Maturity Classification and Nut Count Prediction.* 2026 International Conference on Image Processing and Robotics (ICIPRoB). DOI: [10.1109/ICIPRoB69625.2026.11497814](https://doi.org/10.1109/ICIPRoB69625.2026.11497814). **Verification:** IEEE publisher metadata/abstract inspected. **Relevance:** 3,000 labelled coconut images and four maturity stages, plus bunch-level nut counting. **Boundary:** maturity-stage labels are not C01's four non-maturity operational appearance groups; nevertheless, this is a direct collision with generic claims to four-class coconut image classification.

### C02 — Occlusion-aware fruit localization

- **Hu, S., Sun, M., Zhao, C., & Xiong, Y. (2026).** *Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions.* *Computers and Electronics in Agriculture*, 241, 111221. DOI: 10.1016/j.compag.2025.111221. **Verification:** ScienceDirect publisher metadata/abstract inspected. **Relevance:** dual RGB-D calibration and multi-view fusion for occluded strawberry localization; the abstract reports 6.31 mm RMSE under mild and 12.62 mm under moderate occlusion, with greenhouse platform validation. **Boundary:** strawberry crop and RGB-D pipeline differ from C02's synthetic coconut pinhole geometry, but this is a direct method comparator for occlusion-aware multi-view fruit localization.

- **Liu, Z., Abeyrathna, R. M. R. D., Sampurno, R. M., Nakaguchi, V. M., & Ahamed, T. (2025).** *A new occlusion-avoidance and dual-view fruit localization method with a 6-DoF manipulator for orchard harvesting.* *Computers and Electronics in Agriculture*, 237(Part B), 110634. DOI: [10.1016/j.compag.2025.110634](https://doi.org/10.1016/j.compag.2025.110634). **Verification:** publisher metadata and abstract inspected. **Relevance:** explicit occlusion-avoidance fruit-center estimation, dual-view matching and manipulator-kinematic transforms; reported center RMSE ranges from 3.13 mm at 30 cm to 24.72 mm at 150 cm. **Boundary:** C02's current known-correspondence synthetic triangulation is not comparable to this physical orchard/manipulator evaluation and cannot claim generic novelty in occlusion-aware dual-view fruit localization.

### H01 — Privacy-preserving occupancy

- **Mah, D., & Tzempelikos, A. (2026).** *A two-stage privacy-preserving framework for occupancy and internal heat gain estimation in buildings using deep learning.* *Energy and Buildings*, 368, 117817. DOI: [10.1016/j.enbuild.2026.117817](https://doi.org/10.1016/j.enbuild.2026.117817). **Verification:** publisher metadata and abstract inspected. **Relevance:** experimentally evaluated masked-autoencoder features and token-level local differential privacy for occupancy inference. **Boundary:** different camera/feature pipeline; it demonstrates that privacy-aware occupancy estimation and formal privacy mechanisms are already prior art.
- **Jeong, J., & Park, W.-K. (2025).** *Privacy-preserving labeling-free occupancy counting sensor based on ToF camera and clustering.* *ETRI Journal*, 47(5), 841–854. DOI: [10.4218/etrij.2025-0022](https://doi.org/10.4218/etrij.2025-0022). **Verification:** publisher metadata and accessible full text inspected. **Relevance:** ToF depth sensing and mean-shift clustering for real-time, labeling-free occupancy counting; the reported study includes 27 entry/exit events and approximately 270 depth frames, with over 90% accuracy in standard single-entry/exit cases. **Limitations:** a small, constrained doorway dataset and limited edge-case coverage; the paper's privacy characterization does not replace an independent attack/linkability evaluation for H01.

### H02 — Degradation-aware hazard fusion

- **Heng, J. B. W., Teo, T. H., & Kok, C. L. (2026).** *IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion.* *Sensors*, 26(23), 7472. DOI: [10.3390/s26237472](https://doi.org/10.3390/s26237472). **Verification:** PubMed/MDPI bibliographic records and abstract inspected. **Relevance:** 640 physically captured audio-visual trials over real noise, low-light and physical-occlusion conditions, with embedded deployment analysis. **Boundary:** audio-visual hazard-sign/alarm recognition is not home leak/heat hazard assessment, but this is a direct methods comparator for degradation-aware multimodal fusion and demonstrates why synthetic corruption alone is insufficient.

### N01 — Baggage handling and impact monitoring

- **Koenig, F., Found, P. A., & Kumar, M. (2019).** *Condition monitoring for airport baggage handling in the era of Industry 4.0.* *Journal of Quality in Maintenance Engineering*, 25(3), 435–451. DOI: [10.1108/JQME-03-2018-0014](https://doi.org/10.1108/JQME-03-2018-0014). **Verification:** publisher record/abstract inspected. **Relevance:** six-month vibration-monitoring pilot on baggage-handling equipment at Heathrow Terminal 5. **Boundary:** equipment/cart condition monitoring is not suitcase-level temporal event reconstruction, but it further establishes vibration-based monitoring in baggage infrastructure.

### N02 — Battery and cooling thermal fault diagnosis

- **Naguib, M., Chen, J., Kollmeyer, P., & Emadi, A. (2025).** *Thermal fault detection of lithium-ion battery packs through an integrated physics and deep neural network based model.* *Communications Engineering*, 4, 79. DOI: [10.1038/s44172-025-00409-2](https://doi.org/10.1038/s44172-025-00409-2). **Verification:** Nature publisher full text and PubMed metadata inspected. **Relevance:** physics-plus-neural thermal prediction and residual-based detection/isolation of sensor, fan/pump and airflow faults on a 72-cell air-cooled battery pack; eight temperature sensors were used, with reported detection times of 13–45 minutes. **Boundary:** battery-pack hardware and fixed fan conditions differ from mobile edge-AI luggage, but generic claims to thermal RC residuals, airflow blockage detection or cooling-fault isolation are not novel.

### S01 — Policy-dependent quadruped traversability

- **Yan, C., Jiang, Y., Liu, Q., & Qin, J. (2026).** *Learning Policy-Dependent Traversability for Terrain-Aware Quadruped Navigation.* *IEEE Transactions on Automation Science and Engineering*, 23, 10325–10336. DOI: [10.1109/TASE.2026.3696520](https://doi.org/10.1109/TASE.2026.3696520). **Verification:** IEEE publisher metadata/abstract inspected. **Relevance:** policy-conditioned traversability estimates, policy-feasible costmaps, and multi-policy planning across unstructured terrain. **Boundary:** direct collision with generic robot/gait-conditioned traversability novelty claims; PUI89 must demonstrate a narrower, independently calibrated false-safe or sensor-uncertainty contribution.

### M01 — Metric flood depth from vehicle imagery

- **Chen, G., Booth, B. G., Vlaminck, M., Truong, A. M., De Baets, M., Philips, W., & Luong, H. (2026).** *Flood depth estimation using images of vehicles: A new image retrieval framework with annotated datasets.* *International Journal of Disaster Risk Reduction*, 147, 106541. DOI: [10.1016/j.ijdrr.2026.106541](https://doi.org/10.1016/j.ijdrr.2026.106541). **Verification:** ScienceDirect full text inspected. **Relevance:** 13,752 rendered vehicle references across viewpoints/depths, plus separate 200-image synthetic and 200-image real-world annotated datasets; reported MAE is 9.63 cm synthetic and 10.91 cm real. **Boundary:** car imagery is not rider-view scooter geometry, but metric vehicle-image flood-depth estimation is already established.

### M02 — Motorcycle roll/lean estimation

- **Nogueira, D. W. P., Leão, L. R., & Bacurau, R. M. (2026).** *Lean angle estimation for single-track vehicles using inertial drift compensation.* *Vehicle System Dynamics*. DOI: [10.1080/00423114.2026.2682933](https://doi.org/10.1080/00423114.2026.2682933). **Verification:** publisher metadata/abstract inspected. **Relevance:** instrumented Yamaha MT-03 naturalistic validation; reported roll-angle RMSE below 2° and MAE below 1.5°. **Boundary:** lean-angle estimation is not fault-aware instability anomaly diagnosis, but generic motorcycle roll-estimation claims are not novel.
- **“High-Performance Motorbike Lean Angle Estimation.” (2025).** *IEEE Transactions on Control Systems Technology*, 33(6), 1983–1994. DOI: [10.1109/TCST.2025.3570866](https://doi.org/10.1109/TCST.2025.3570866). **Verification:** IEEE publisher metadata/abstract inspected. **Relevance:** inertial/GNSS-based lean-angle estimation with race-track testing. **Boundary:** another direct prior-art comparator for roll/lean state estimation.

### V02 — Fault-resilient and asynchronous vehicle fusion

- **Lu, Y., Li, G., Li, Z., & Wang, Z. (2026).** *Distributed State Estimation and Fault-Resilient Strategy for Safe Autonomous Driving under Multisensor Faults.* *IEEE Systems Journal*, Early Access. DOI: [10.1109/JSYST.2026.3720665](https://doi.org/10.1109/JSYST.2026.3720665). **Verification:** IEEE publisher metadata/abstract inspected. **Relevance:** distributed multisensor estimation, fault detection/isolation, reconstruction from healthy channels and constrained path tracking. **Boundary:** vehicle motion-state estimation/control is not identical to risk-evidence abstention, but generic fault-resilient multisensor fusion is established.
- **Razm, S., & Olawoyin, R. (2027).** *Bayesian Multimodal Estimation of Driver Readiness via Adaptive Sensor Fusion for Safety-Critical Driving under Uncertainty.* *Reliability Engineering & System Safety*, 277, 113375. DOI: [10.1016/j.ress.2026.113375](https://doi.org/10.1016/j.ress.2026.113375). **Verification:** publisher metadata/abstract inspected. **Relevance:** latent dynamic state with adaptive Bayesian fusion for asynchronous, noisy and incomplete modalities. **Boundary:** driver readiness differs from road/water risk, but temporal asynchronous reliability-aware fusion is not new in isolation.

## Coverage and outstanding literature work

| Topic | DOI records listed | Full-text appraisal status | Novelty status |
|---|---:|---|---|
| C01 | 3 | Partial; OA and metadata sources mixed | HOLD |
| C02 | 4 | Partial; OA and metadata sources mixed | HOLD |
| S01 | 3 | Partial; Frontiers/PMC OA, Wiley access uncertain | HOLD |
| S02 | 3 | Partial; publisher OA plus proceedings metadata | HOLD |
| H01 | 2 | Partial; Sensors OA, Journal of Sensors metadata | HOLD |
| H02 | 2 | Partial; Sensors OA, Elsevier abstract | HOLD |
| N01 | 3 | Partial; Sensors OA and repository PDFs | HOLD |
| N02 | 2 | Abstract/metadata only in this pass | HOLD — explicit |
| V01 | 3 | Partial; OA and repository metadata | HOLD |
| V02 | 3 | Abstract/metadata only in this pass | HOLD |
| M01 | 3 | Partial; Sensors/Lubricants OA | HOLD |
| M02 | 2 | Sensors OA, Elsevier abstract | HOLD |

### Next required literature gates

- Retrieve and read full text for every accessible source; record methods, datasets, sample sizes, baselines, metrics, limitations and reproducibility details.
- For closed sources, use lawful institutional/library access or author manuscripts; do not use unauthorized copies.
- Search additional databases and backward/forward citations; record exact search strings, date, inclusion/exclusion criteria and screening decisions.
- Build a topic-specific closest-prior-art claim chart and patent screen, especially for C01/C02, S02, N02 and V02.
- Verify all author names, page ranges, publication status and DOI metadata against publisher/Crossref records before manuscript insertion.
- Journal quartile, APC and zero-fee status are a separate verification gate; no journal is recommended or declared Q1 by this ledger.

**No Q1 acceptance, novelty clearance, exhaustive review, or full-text appraisal completion is claimed.**

## Targeted full-text appraisal notes added in this pass

The following notes are based on publisher full-text sections inspected on 2027-01-01. They are targeted appraisals, not a complete systematic review.

### H01 — PIR occupancy review (Shokrollahi et al., 2024)

- The review maps PIR occupancy monitoring approaches and discusses sensing modalities, feature extraction and ML approaches. It distinguishes occupancy detection, counting, identity, tracking and location as different task levels.
- It reports that non-camera sensing can reduce privacy concerns, but the literature includes systems that infer more than binary presence. PUI89 must keep its target strictly at identity-free room/floor occupancy state.
- **Design consequence:** test pets, curtains, background movement, thermal reflections, stationary occupants and room/layout shifts; report false occupancy and false absence separately. Do not inherit activity recognition or identity claims from adjacent PIR literature.

### H02 — Sensor-failure detection in ambient assisted living (Elhady et al., 2020)

- The paper uses sensor-sensor correlations and association rules, with an offline correlation extraction stage and online rule-fulfilment monitoring.
- Its stated assumption is one sensor failure at a time. It evaluates precision, recall, F1 and ROC/AUC across six temporal test segments.
- The paper discusses limitations of activity-labelled approaches, sensor-appliance assumptions and scalability of multiple classifiers.
- **Design consequence:** H02 must test simultaneous/correlated sensor faults, contradictory hazard evidence, missing modalities, UNKNOWN/ABSTAIN and false-safe behaviour. It should distinguish *sensor health* from *hazard state*; do not claim novelty for sensor-failure detection alone.

### M01 / V01 — Water-depth estimation from accelerometric signals (Riahi et al., 2022)

- The full text reports an experimental vehicle setup and a relationship between filtered accelerometer-signal amplitude and measured water depth.
- The reported test program covers three road surfaces and two vehicle speeds. The authors state that the fitted water-depth curve is speed-dependent and that further testing is needed to validate the curve and the relationship to road-surface properties.
- The paper explains that surface texture alone does not fully explain measured water depth; porosity/void structure also matters.
- **Design consequence:** this is close prior art for vehicle-derived water-depth estimation. M01/V01 novelty cannot be based on “estimating road water depth” alone. Differentiate the rider/vehicle viewpoint, sensor configuration, operating envelope, road/water geometry, uncertainty and false-safe analysis. Do not claim safe passage from a depth estimate.

### M02 — Two-wheel roll-angle estimation (Chuang et al., 2022)

- The full text describes a two-step measurement Kalman-filter estimator using IMU acceleration/angular velocity and a kinematic model. It reports real-time bicycle experiments in steady turns, double-lane changes and sine-wave turns.
- The paper's contribution is roll-angle estimation accuracy; it is not a sensor-fault-aware instability anomaly detector.
- **Design consequence:** M02 must separate roll/yaw state estimation from anomaly detection, test IMU bias, wheel-speed dropout, friction mismatch, roughness and false alarms. The simplified bicycle model is not a motorcycle safety model.

### S01 — Vision plus terrain probing (Frontiers in Robotics and AI, 2022)

- The full text describes a quadruped (AlienGo) with RGB-D point-cloud analysis and a two-degree-of-freedom probing arm. The probing stage estimates terrain collapsibility and updates a traversability map.
- The authors describe physical probing with a force reference on hard ground and a strategy that probes semantically clustered questionable areas to reduce time.
- **Design consequence:** traversability assessment using vision/probing is established prior art. PUI89 must identify its robot-specific limits, uncertainty, false-safe rate and sensor-only versus probing assumptions. A generic slope/roughness threshold is not a sufficient novelty claim.

### S02 — Foot-ground contact-force sensing (Sensors, 2025)

- The full text describes a wheel-legged robot tire/contact experiment using a PVDF sensor and a three-dimensional force sensor, with contact position and load controlled during measurements.
- This supports contact-force sensing as established prior art, but does not by itself solve separation of gait, terrain excitation and robot-originated anomaly components.
- **Design consequence:** S02 must show independent component-recovery metrics, component-wise error, contact-event ablation, sensor-fault negative controls and cross-terrain shifts. Because the current simulator uses declared synthetic signal templates, its recovery results remain synthetic-only and must not be presented as physical robot validation.

