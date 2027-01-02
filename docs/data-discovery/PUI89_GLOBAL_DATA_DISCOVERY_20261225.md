# PUI89 Global Real-World Data Discovery — 2026-12-25

## Scope and evidence boundary

Discovery-only update for the existing six products and canonical topics P01–P12. Real-world data only in this register; synthetic, simulated and generated data remain separate. No binaries downloaded, no archives unpacked, no checksums computed, no training or tests run, and no data approved for training. No Kaggle, paid services, cloud GPU, purchases, GitHub Actions, main-branch edits, merge or deployment.

Decision vocabulary:
- PASS: the specific criterion described has affirmative evidence; this is not blanket Gate A/B approval.
- CONDITIONAL-HOLD: promising candidate, but one or more rights, file inventory, privacy, integrity or task-fit checks remain.
- REJECT: known licence, access or origin restriction conflicts with the stated PUI89 policy.
- Statuses describe documentation only unless execution evidence is explicitly recorded.

## New public-source findings

### QCAT legged robot terrain classification — candidate for P05/P06
- Source: CSIRO / Research Data Australia, DOI 10.25919/5F88B9C730442; record version v2.
- Provenance: DyRET quadruped, CSIRO QCAT site, Brisbane, Australia; collection period 1–29 November 2019.
- Modalities: four 3-axis foot force sensors and Xsens MTI-30 IMU (gyro, accelerometer, magnetometer).
- Labels/design: six surfaces (concrete, grass, gravel, mulch, dirt, sand); six speed configurations; ten trials per surface/speed; eight steps per trial; 2,880 steps total.
- Rights: record explicitly states CC BY 4.0 and free online access.
- Decision: CONDITIONAL-HOLD for dataset ingestion. The licence/access screen is PASS at catalogue level; actual package file inventory, exact version payload, per-file provenance, privacy review, checksum verification and topic-specific fit still require review. DyRET is a non-China-origin platform according to the cited CSIRO record. Strong terrain-contact analogue, not PUI89 Sentinel hardware ground truth.
- Source: https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263

### FieldSAFE agricultural obstacle dataset — REJECT
- Source: Aarhus University official project page.
- Provenance: tractor-mounted collection in Denmark, October 2016; approximately two hours of raw ROS bags.
- Modalities: stereo/depth, web, 360-degree and thermal cameras, LiDAR, radar, fused IMU/GNSS; obstacle classes and geographic ground truth.
- Published file inventory lists a 3.6 GB example bag and multiple full bags (73.9, 26.6, 91.3, 95.2 and 112.2 GB), plus maps.
- Rights: official page explicitly specifies CC BY-NC-SA 4.0.
- Decision: REJECT for PUI89 commercial-use data use. No download.
- Source: https://vision.eng.au.dk/fieldsafe/

### NVIDIA PhysicalAI Autonomous Vehicles — REJECT for current PUI89 use
- Source: NVIDIA dataset card and attached NVIDIA Autonomous Vehicle Dataset License Agreement.
- Listing claims 1,700 hours, 306,150 clips, 25 countries/2,500+ cities; camera coverage for all clips, LiDAR for 298,324, radar for 160,760.
- The agreement grants a revocable, non-transferable, non-sublicensable licence solely for internal development of AV/ADAS using NVIDIA technology; prohibits derivative works, sale, distribution, transfer and making the dataset available to others. Access requires acceptance.
- Decision: REJECT for the present PUI89 commercial product-data pipeline because the restrictive purpose and derivative/distribution terms do not support the intended reusable commercial training/deployment workflow. No access agreement accepted and no files downloaded.
- Source: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles

### RoboGestDB — CONDITIONAL-HOLD / not yet available
- RIT repository record describes version 1, CC BY 4.0, 54,000 RGB/depth gesture instances from 50 consenting participants, three synchronized RealSense D435 cameras, with RGB/depth images and three-second videos.
- Repository says datasets forthcoming; actual dataset files are not currently supplied in the record.
- Potential P04 relevance: human-to-mobile-robot gesture interaction and emergency override signals. Privacy/consent scope and exact files must be reviewed on release.
- Decision: CONDITIONAL-HOLD; metadata only, no data access or training.
- Source: https://repository.rit.edu/data/4/

### Vineyard RGB-D/LiDAR/GNSS-RTK pruning dataset — CONDITIONAL-HOLD
- Nature Scientific Data record describes real vineyard RGB/depth, LiDAR and GNSS/RTK recordings from handheld and mobile-robot collection; 494 handheld RGB images have YOLO segmentation masks.
- Potential P01/P02/P07/P08 analogue for plant segmentation, localization and manipulation geometry, but it is grapevine pruning, not coconut or suitcase robotics.
- Dataset-level commercial-use licence, exact downloadable version, complete inventory, size, privacy and checksum manifest were not established in the accessible record.
- Decision: CONDITIONAL-HOLD; do not use for commercial training pending exact rights and package review.
- Source: https://www.nature.com/articles/s41597-026-08347-0

### Quadruped-SLAM / Unitree Go2 — REJECT
- Public repository describes ROS bag data with IMU, LiDAR, joint/leg state and contact sensing, including disturbances, foot slip, loss of balance and recovery.
- The source explicitly identifies Unitree Go2. This is a China-origin hardware/platform dependency, excluded by PUI89 policy regardless of data usefulness.
- Dataset-level commercial licence is also not established by the repository evidence inspected.
- Decision: REJECT; do not ingest or build dependencies around it.
- Source: https://github.com/EN3D-Lab/Quadruped-SLAM-dataset

### AGHRI — remains CONDITIONAL-HOLD
- Official Agri-OpenCore dataset listing describes 65 sequences, about 27 minutes/70 GB, 10 participants, ZED RGB-D, three fisheye cameras and Livox Mid-360 LiDAR, with 154,002 2D and 27,311 3D human boxes; CC BY 4.0 is stated.
- Relevant to P04 human-aware navigation and agricultural/off-road safety.
- Catalogue licence is promising, but package-level terms, participant/privacy documentation, actual file inventory, checksum manifest and data-level rights confirmation remain outstanding. The SSRN paper's own page says all rights reserved; do not confuse paper access rights with dataset rights.
- Decision: CONDITIONAL-HOLD.
- Sources: https://agri-opencore.org/software-stacks/datasets/ and https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7360013

## Twelve-topic coverage and material gaps

| Topic | Current result | Meaningful next gap |
|---|---|---|
| P01 Coconut maturity/appearance | NOT ENOUGH | Commercial-rights-cleared coconut imagery with maturity-stage labels and capture diversity |
| P02 Coconut harvest geometry/outcomes | NOT ENOUGH | Coconut RGB-D/3D fruit, stem/cut-point geometry and measured harvest outcomes |
| P03 AI HOME indoor perception | NOT ENOUGH | Rights-cleared real indoor RGB-D/video and hazard/event labels |
| P04 AI HOME human interaction | NOT ENOUGH | Privacy-cleared real household/mobile-robot interaction data; RoboGestDB files unavailable |
| P05 Sentinel terrain/perception | NOT ENOUGH | Rights-cleared, non-China platform terrain RGB-D/LiDAR and contact-force data; QCAT is an analogue only |
| P06 Sentinel locomotion/recovery | NOT ENOUGH | Platform-compatible slip, imbalance, fall and recovery episodes with synchronized measurements |
| P07 AI NOMAD navigation/perception | NOT ENOUGH | Four-wheel suitcase-scale robot recordings in real indoor/outdoor environments |
| P08 AI NOMAD mobility/thermal-energy | NOT ENOUGH | Wheel torque/current/temperature, traction and energy measurements on suitcase-scale hardware |
| P09 SUV road/environment perception | NOT ENOUGH | Reusable commercial road imagery and measured water/road-hazard ground truth |
| P10 SUV vehicle dynamics/control | NOT ENOUGH | Synchronized non-China vehicle CAN/IMU/wheel-speed/braking and measured hazard outcomes |
| P11 Scooter environment/perception | NOT ENOUGH | Commercial-use scooter-mounted imagery with road and water-depth measurements |
| P12 Scooter dynamics/energy | NOT ENOUGH | Commercially licensed synchronized scooter IMU, speed, current, temperature, braking and road-condition data |

All 12 topics remain **NOT ENOUGH**. No topic meets the stopping rule; do not emit “ENOUGH — READY FOR NEXT STAGE”.

## Gate and execution register

- Gate A rights/provenance: NOT PASSED for every candidate in this update.
- Gate B technical/privacy/integrity/task fit: NOT PASSED.
- Founder training approval: NOT GRANTED.
- Downloads: 0.
- Archive/file inventory: NOT YET VERIFIED.
- Independent SHA-256: NOT YET VERIFIED.
- Training, testing and independent model evaluation: NOT PERFORMED.
- Documentation: DOCUMENTED.
- Repository update: feature branch and Draft PR only; no merge or deployment.

Data sufficiency is not model quality. Only independent evaluation on appropriately licensed, representative held-out data can establish model performance.
