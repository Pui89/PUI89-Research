# PUI89 — Supplemental Prior-Art Discovery, Canonical 12 Topics

**Search date:** 2026-12-30  
**Authority:** Canonical 12-Topic Registry v1.2 (2026-12-19)  
**Purpose:** Additive search leads for the existing 2026-12-29 scientific literature screen. This document does not replace it or alter any topic scope.

## Evidence boundary

This is a targeted bibliographic and abstract/metadata discovery pass using publisher, institutional, proceedings and repository pages. It is **not** a systematic review, full-text appraisal, patent-family/prosecution review, legal opinion, novelty clearance, or experimental result. Search results are leads requiring DOI/metadata verification, lawful full-text access, source-page review and claim-level comparison. No PUI89 data were downloaded, no dataset rights were approved, and no PUI89 model or experiment was run by this search.

## Topic-by-topic supplemental leads

| ID | Additional prior-art leads discovered | Collision / research-design implication |
|---|---|---|
| C01 | Kardena et al., coconut quality classification using colour, shape and texture features with KNN (DOI: 10.15408/jti.v18i1.41225); Adikaram et al., mature-coconut image classification using colour/texture (DOI: 10.1109/ICIPRoB62548.2024.10543979); IEEE work on GLCM/SVM coconut quality classification (2024). | Colour/texture/shape-based coconut sorting and maturity classification are established. The four observable appearance groups must be operationally justified and demonstrably distinct from maturity, quality, cultivar and harvest-readiness labels. |
| C02 | Divyanth et al., attention-guided Faster R-CNN for coconut clusters under occlusion (DOI: 10.3390/foods11233903); occluded-fruit RGB-D/infrared geometric reconstruction (DOI: 10.1002/rob.22041); active-sensing localization in occluded agricultural environments (DOI: 10.1016/j.compag.2023.108141). | Occlusion-aware coconut detection and multi-source fruit reconstruction already exist. A defensible contribution needs metric 3D localization, calibrated multi-view geometry, explicit observability/UNKNOWN, uncertainty and target-level ground truth—not detection boxes alone. |
| S01 | Kang et al., quadruped state estimation and traversability mapping on soft uneven terrain (DOI: 10.1002/rob.22175); Bricarello et al., experience-driven continual learning of quadruped terrain traversability (arXiv:2609.39755). | Robot-conditioned terrain mapping, contact/terrain effects and uncertainty are active areas. Define a fixed robot/gait/load operating envelope and compare against geometry, contact and policy-conditioned baselines. |
| S02 | Vibration-based terrain classification for wheeled robots with shock absorbers (DOI: 10.3390/s19051137); legged-robot terrain classification using IMU vibration and motor-control signals (IROS 2012 proceedings). | Terrain classification from vibration is established. The candidate distinction must be counterfactual source attribution between terrain excitation and robot-originated faults, with independent latent simulator channels and fault/terrain crossed experiments. |
| H01 | WiFree device-free occupancy detection and crowd counting using Wi-Fi CSI (ScienceDirect record: PII S0378778817339336); 2026 review of multimodal smart-home security and privacy-preserving sensing (DOI: 10.1007/s44163-026-02157-4). | Identity-free occupancy sensing is not novel by itself. Evaluate occupancy utility jointly with cross-session linkability, household/member inference leakage, room/device shifts and privacy threat-model attacks. |
| H02 | Multi-sensor building fire alarm using Dempster–Shafer evidence theory (Algorithms 2014, 7(4), 523); 2026 review of multimodal hazard detection and risk assessment (DOI: 10.1007/s44443-026-01269-2). | Multisensor hazard fusion and conflicting evidence are established. Focus the research question on fault-aware evidence sufficiency, stale/drifted/missing channels, false-safe risk and calibrated abstention; do not claim certified alarm replacement. |
| N01 | Ribeiro et al., temporal recognition of luggage-related behaviours including picking up/leaving a bag (PETS 2007); Kavaliauskas et al., smart impact detector for shipment monitoring (DOI: 10.3390/app14167102). | Luggage behaviour recognition and shipment impact monitoring are adjacent prior art. Specify a suitcase-scale handling-event ontology and synchronized inertial/contact reconstruction; distinguish impact exposure from physical damage diagnosis. |
| N02 | Ranade et al., grey-box fan-coil fault diagnosis using physically meaningful residuals (DOI: 10.1016/j.jobe.2019.100955); model-based HVAC fault diagnosis using residual analysis (DOI: 10.1016/j.ijrefrig.2006.12.012). | Thermal/energy residual fault diagnosis is established. A lumped RC model plus residual threshold is not sufficient novelty. Test identifiability and separation of cooling degradation from workload, ambient, fan command and sensor faults in a mobile edge-AI thermal envelope. N02 remains PROPOSED / NOVELTY HOLD. |
| V01 | Park et al., computer-vision flood-depth estimation in flooded-vehicle images (DOI: 10.1061/(ASCE)CP.1943-5487.0000956); road wetness/water-depth estimation from a passenger car (DOI: 10.3390/lubricants12010002); 3D-LiDAR water-film/hydroplaning assessment (DOI: 10.3390/ijerph19137699). | Vehicle-view flood-depth and road water-film estimation already exist. Distinguish standing flood depth from thin water film; require road datum, vehicle/camera pose, calibration and uncertainty. No safe-crossing or wading claim follows from perception. |
| V02 | Ahmed et al., temporal multimodal probabilistic transformers for autonomous-driving safety monitoring (PMLR 266, 2025); Zhong et al., detecting multimodal sensor-fusion errors in ADAS (arXiv:2109.06404); 2026 review of sensor architectures and graceful degradation (Sensors 26(16), 5316). | Asynchronous multimodal fusion, uncertainty and sensor-failure monitoring are established. Define the exact risk endpoint and compare arrival-time/latest-value fusion, timestamp-aware fusion and fault-aware abstention under drift, stale data, partial corruption and correlated failures. |
| M01 | Park et al., flood-depth estimation from flooded-vehicle imagery (DOI: 10.1061/(ASCE)CP.1943-5487.0000956); road water-film estimation from vehicle measurements (DOI: 10.3390/lubricants12010002); LiDAR water-film estimation (DOI: 10.3390/ijerph19137699). | Flood/water depth and road-water sensing are established, but not automatically equivalent to rider-view two-wheel hazard assessment. Preserve rider camera geometry, road reference plane, waterline visibility, wheel-path geometry and two-wheel-specific mobility boundary. |
| M02 | Lisanti et al., fault detection in roll-angle estimation for two-wheeled vehicles (2012 institutional record); Capriglione et al., NARX ANN-based instrument fault detection in motorcycles (DOI: 10.1016/j.measurement.2017.12.026). | Two-wheel lean-angle reliability and motorcycle instrument-fault detection are established. A new claim must specify physics-based stability anomaly discrimination from sensor faults within a declared dynamics envelope, not generic motorcycle sensor fault detection. |

## Required next actions — all topics

1. Retrieve and appraise the lawful full text for each relevant lead; record exact version, DOI/URL, date, pages/sections and licence.
2. Search patent families and official prosecution records independently from literature. Map the closest independent and dependent claims element-by-element.
3. For every proposed contribution, state the smallest falsifiable distinction and a rejection criterion. If no defensible distinction survives, HOLD, redesign or reject the topic.
4. Update the claim-to-evidence matrix only after source verification. Do not convert an abstract-level lead into a verified full-text finding.
5. Keep synthetic evidence, real-world data, physical tests and independent validation in separate evidence classes.

## Source URLs

- C01: https://doi.org/10.15408/jti.v18i1.41225 ; https://doi.org/10.1109/ICIPRoB62548.2024.10543979 ; https://ieeexplore.ieee.org/abstract/document/10701239
- C02: https://doi.org/10.3390/foods11233903 ; https://doi.org/10.1002/rob.22041 ; https://doi.org/10.1016/j.compag.2023.108141
- S01: https://doi.org/10.1002/rob.22175 ; https://arxiv.org/abs/2609.39755
- S02: https://doi.org/10.3390/s19051137 ; https://comrob.fel.cvut.cz/papers/iros18tap.pdf
- H01: https://www.sciencedirect.com/science/article/pii/S0378778817339336 ; https://doi.org/10.1007/s44163-026-02157-4
- H02: https://www.mdpi.com/1999-4893/7/4/523 ; https://doi.org/10.1007/s44443-026-01269-2
- N01: https://vislab.isr.tecnico.ulisboa.pt/publications/07-pets.pdf ; https://doi.org/10.3390/app14167102
- N02: https://doi.org/10.1016/j.jobe.2019.100955 ; https://doi.org/10.1016/j.ijrefrig.2006.12.012
- V01 / M01: https://doi.org/10.1061/(ASCE)CP.1943-5487.0000956 ; https://doi.org/10.3390/lubricants12010002 ; https://doi.org/10.3390/ijerph19137699
- V02: https://proceedings.mlr.press/v266/ahmed25a.html ; https://arxiv.org/abs/2109.06404 ; https://www.mdpi.com/1424-8220/26/16/5316
- M02: https://www.mobility-compass.eu/?detail-publ=https%3A%2F%2Fwww.mobility-compass.eu%2Fwork%2Fftunivbergamo_oai_aisberg.unibg.it_1044628620&person=https%3A%2F%2Fwww.mobility-compass.eu%2Fperson%2F0000-0001-6889-6219&view=detail ; https://doi.org/10.1016/j.measurement.2017.12.026

**Disposition:** SUPPLEMENTAL DISCOVERY RECORDED; all 12 remain G1 HOLD / NOT CLEARED. No full-text completion, patent clearance, implementation, training, testing, validation or submission is claimed.
