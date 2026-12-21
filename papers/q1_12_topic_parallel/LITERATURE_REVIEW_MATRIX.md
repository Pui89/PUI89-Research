# Preliminary Literature Review Matrix — PUI89 12 Papers

**Status:** Discovery-stage source map, not a systematic review. Read full papers and verify all metadata before submission.

| Topic | Relevant prior work (DOI) | Required differentiation / caution |
|---|---|---|
| C01 | Coconut maturity-stage Faster R-CNN, *Biosystems Engineering* (2021), 10.1016/j.biosystemseng.2020.12.002 | PUI89 is observable appearance grouping, not maturity or harvest readiness. |
| C02 | Multi-camera fruit localization (2016), 10.1016/j.ifacol.2016.10.017; multi-view triangulation (2023), 10.1016/j.compag.2023.107688; RGB-D fruit localization under occlusion (2026), 10.1016/j.compag.2025.111221; cross-calibration (2015), 10.1016/j.cviu.2014.09.001 | Current synthetic views use known calibration and view IDs; correspondence, image detection and field calibration are not solved. |
| S01 | Quadruped traversability on soft uneven terrain, *Journal of Field Robotics* (2023), 10.1002/rob.22175 | Current thresholds are not a contact/locomotion model or Sentinel safety limits. |
| S02 | Time-frequency fault diagnosis, *MSSP* (2013), 10.1016/j.ymssp.2013.01.017; vibration systematic review (2021), 10.1155/2021/9469318 | Synthetic signal decomposition needs physical quadruped recordings for external validity. |
| H01 | Privacy-preserving ToF occupancy, *Energy and Buildings* (2021), 10.1016/j.enbuild.2021.111390; PIR/thermal occupancy fusion (2024), 10.2493/jjspe.90.209; multi-occupant detection (2023), 10.1007/s00521-023-09162-z | Occupancy privacy itself is not novel; position the identity-free input/label policy carefully. |
| H02 | Degradation-aware multimodal IoT hazard detection, *Sensors* (2026), 10.3390/s26237472 | Synthetic sensor gates do not validate a real home alarm or its thresholds. |
| N01 | Variable-length inertial activity recognition, *Sensors* (2023), 10.3390/s23115057 | Adjacent method only; current generator is event-conditioned features, not a raw luggage waveform benchmark. |
| N02 | Fan-cooled heatsink RC networks, *IEEE JESTPE* (2023), 10.1109/JESTPE.2023.3237717; lumped-model residual HVAC diagnosis (2007), 10.1016/j.ijrefrig.2006.12.012; gray-box transient cooling model (2021), 10.1016/j.applthermaleng.2020.116319 | Distinguish mobile edge-luggage workload, same-control healthy reference, staleness abstention and fan energy; hardware calibration absent. |
| V01 | Street-photo flood depth, *CEUS* (2021), 10.1016/j.compenvurbsys.2021.101628; camera/LiDAR flood depth (2025), 10.1016/j.envsoft.2025.106572 | Current generator is scalar scenario-level, not image-based or continuous temporal perception. |
| V02 | Asynchronous multi-sensor fusion for mapping/localization, ICRA (2018), Geneva et al. | Current generator fuses normalized scores, not raw vehicle sensors or a factor graph. |
| M01 | Street-photo flood depth (2021), 10.1016/j.compenvurbsys.2021.101628; camera/LiDAR flood depth (2025), 10.1016/j.envsoft.2025.106572 | Scalar depth noise is not rider-view image-based depth estimation or riding authorization. |
| M02 | Two-wheel roll estimation with Kalman filter, *Sensors* (2022), 10.3390/s22228991; vehicle sensor fault detection, SAE (2017), 10.4271/2017-01-1727 | Current yaw equation is simplified, not validated two-wheel dynamics. |

## Cross-cutting simulation literature
- Hanai, Makihara & Domae (2022), Data Augmentation and Domain Randomization, DOI: 10.7210/jrsj.40.605.
- Tobin (2019), *Real-World Robotic Perception and Control Using Synthetic Data*, UC Berkeley dissertation; domain randomization and reality-gap discussion.

## Required systematic-review procedure
Search Scopus, Web of Science, IEEE Xplore, ScienceDirect, Springer, PubMed and specialist venues per topic. Record query strings, search date, inclusion/exclusion criteria, and screened papers. Compare modality, GT, dataset, splits, metrics, physical validation and limitations. Do not claim novelty until direct competitors are screened. Search-result metadata is a discovery aid, not a substitute for full-text review.
