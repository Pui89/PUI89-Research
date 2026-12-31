# PUI89 Global Real-World Data Discovery — 31 December 2026

## Scope and evidence boundary

Portfolio mapping: Coconut Harvest AI (P01-P02); AI HOME (P03-P04); Sentinel (P05-P06); AI NOMAD (P07-P08); Global SUV (P09-P10); Step-Through Scooter (P11-P12).

This is public-source discovery and metadata/licence screening only. No binaries were downloaded; no archives or dataset files were inspected; no checksums were computed; no training, model evaluation, tests or physical validation were performed. Real-world data, synthetic mappings, simulated records and generated examples remain separate. Public metadata is not evidence of file-level integrity or training approval.

## New discovery with highest immediate relevance

### 1. Automingo-VQA — real-world driving safety-event images

Source: https://huggingface.co/datasets/ibarcelo/Automingo_dataset
Associated CVPR 2026 workshop paper: https://openaccess.thecvf.com/content/CVPR2026W/AUTOPILOT/papers/Divis_Automingo_Seeing_the_Unseen_-_Vision-Language_Edge_Case_Dataset_for_Detection_and_Analysis_of_Autonomous_Driving_CVPRW_2026_paper.pdf

The dataset card states CC BY 4.0, including commercial use with attribution. It describes 6,565 real-world driving images, 1,313 events (771 safety-critical and 542 empty/negative), 5,792 question-answer pairs, and five temporally sampled front-camera frames per event. Collection is stated to be in/around Madrid, Spain. Faces and licence plates are described as anonymised. Scenarios include cut-ins, traffic-light transitions, vulnerable road users, merging, leading braking, construction zones, crossing objects, intersections, roundabouts and speed-limit adaptation.

Hugging Face metadata reports train 3,256 examples and validation 1,055 examples (4,311 total), with dataset_size 22,338,567,768 bytes and download_size 21,677,589,117 bytes. The difference between 4,311 split rows and the card's 5,792 QA pairs needs clarification; do not assume these are equivalent units. Modalities listed are image, text and time-series; Parquet is the listed format. The dataset card does not establish raw vehicle sensor telemetry, calibrated geometry, LiDAR, radar, IMU, water-depth labels or broad geographic/weather coverage. It explicitly warns against use as the sole validation source for safety-critical AV systems and notes possible residual annotation/distractor errors.

Decision: **CONDITIONAL-HOLD** for P09/P10 event-reasoning and front-camera safety-scene research. Licence statement is promising but Gate A still needs author/source provenance and confirmation that every embedded image and annotation is covered by CC BY 4.0. Gate B needs file-level manifest, split/group leakage audit, image/annotation consistency, privacy review, checksums and label-quality review. No binary files were fetched. Not sufficient for P09/P10 next-stage data gate.

## Rechecked sources and material updates

### 2. KITScenes Multimodal v2.0.0 — REJECT for commercial use

Source: https://huggingface.co/datasets/KIT-MRT/KITScenes-Multimodal

Current dataset card explicitly states CC BY-NC 4.0 plus additional dataset terms. It identifies version 2.0.0, 2,079 driving scenarios in the default geosplit, gated access and API 0.2.0 alpha. It describes privacy anonymisation of faces and licence plates. The non-commercial restriction is decisive for PUI89's commercial-use-only policy. Decision: **REJECT**. Do not request or download.

### 3. GrandTour — clearer official rights statement, remains CONDITIONAL-HOLD

Source: https://grand-tour.leggedrobotics.com/

Official page explicitly confirms CC BY-SA 4.0 for data, allowing commercial use subject to attribution and ShareAlike; software is MIT. It describes ANYmal D with Boxi payload, 49+ environments, 50,000 steps, 150k images, 40k LiDAR clouds, 3 LiDAR, 10 cameras, 1 RGB-D, 6 depth cameras, 8 IMUs, 12 proprioceptive channels and dual RTK-GPS. Calibration/ground-truth claims include Leica MS60 total station and 1 ms synchronisation. Access is by request. The page also records a historical ZED2i RGB/depth intrinsic mismatch issue and later says it was addressed; exact affected releases and residual calibration evidence need checking.

Decision: **CONDITIONAL-HOLD** for P05/P06 analogue. Licence conflict is not asserted: the official page is explicit. Remaining blockers are ShareAlike compatibility, access conditions, exact release/file inventory, sensor calibration evidence, hardware/software dependency review, privacy and task-fit. ANYmal/Boxi is a non-China candidate by the surfaced institutional provenance, but every component and SDK still requires verification.

### 4. Wheels4Wheels — rights/access boundary reconfirmed

Source: https://wheels4wheels.com/Get_Involved

Current project page says the software is MIT, while full data access is by request. It describes about 1.1 GB JSON telemetry across 175 rides / approximately 122 hours and about 13 GB of JPEG phototelemetry with 162,000+ frames, sampled around every five seconds during a May 2025 campaign using Bolt scooters. The page does not state a dataset licence. Decision remains **CONDITIONAL-HOLD** for P11/P12. Software MIT is not a dataset licence; commercial reuse, image rights, geolocation/privacy terms, raw channel inventory and any access conditions remain unresolved. No request submitted.

### 5. Oxford Indoor Human Motion — rights remain unestablished

Source: https://ori.ox.ac.uk/publications/datasets/oxford-indoor-human-motion-dataset-2024

Official page confirms approximately 60 minutes of rosbag data, static and robot-mounted RGB-D, motion-capture tracked trajectories, 100 Hz tracking, sensor/obstacle positions and 2D laser maps. No dataset-level commercial licence or participant/privacy reuse terms are stated on the page. Decision remains **CONDITIONAL-HOLD** for P03/P04.

### 6. Audi A2D2 — commercial use stated, derivatives remain constrained

Source: https://a2d2-dataset.github.io/

Official page confirms CC BY-ND 4.0 and states commercial use is permitted subject to the licence. It describes 41,277 annotated frames, 12,497 frames with 3D boxes, 392,556 sequential frames with registered LiDAR depth, six cameras, five LiDAR units, synchronised/registered sensor data and blurred faces/plates. Per-file CHECKSUMS.txt is documented by the source, but no checksums were computed in this run. NoDerivatives is a material constraint for adaptation, modified annotations and downstream derivative artifacts. Decision remains **CONDITIONAL-HOLD** for P09/P10 pending legal interpretation of the exact intended use and rights review.

### 7. Zenseact Open Dataset — retained, no material change

Source: https://zod.zenseact.com/

Official source states 100k curated camera frames, 1,473 sequences and 29 drives across 14 European countries under CC BY-SA 4.0, allowing commercial and non-commercial use. Remains **CONDITIONAL-HOLD** for P09/P10 pending ShareAlike review, exact version and file inventory, privacy, sensor provenance, SDK/dependency review and task-fit audit.

## Additional candidate screened

### Car Driving Multimodal Dataset v1.0 — not admitted as real-world evidence

Source: https://huggingface.co/datasets/deepannotate-ai/car-driving-multimodal-v1

The card states CC BY 4.0 and version 1.0 (July 2026), with video sequences, hand-pose annotations and synthetic sensory mappings. Since real and synthetic components are mixed in the description and their boundaries/provenance are not sufficiently specified, it is **CONDITIONAL-HOLD / EXCLUDED FROM THE REAL-WORLD REGISTER** until each component is explicitly separated and independently sourced. It is not used to close P09/P10 gaps.

## Topic-by-topic coverage and gap register

All twelve topics remain **NOT ENOUGH**. No topic meets the stopping rule.

| Topic | Useful real-world evidence currently identified | Status | Only material remaining gaps |
|---|---|---|---|
| P01 | RawRipe coconut images remain an unverified rights lead; other fruit maturity datasets are analogues | NOT ENOUGH | File-level commercial rights/provenance; broad coconut field maturity GT across cultivar, lighting, occlusion and capture conditions |
| P02 | Apple RGB-D sizing and lychee RGB-D are cross-crop analogues | NOT ENOUGH | Coconut-specific depth, peduncle/cut-point 3D geometry and measured cut/harvest outcomes |
| P03 | Oxford-IHM and ISR RGB-D leads | NOT ENOUGH | Commercial participant/privacy permissions; household hazard recordings and safety-event labels |
| P04 | Oxford-IHM human trajectories and RGB-D | NOT ENOUGH | Explicit participant reuse/privacy rights; diverse household layouts and synchronized robot-human interactions |
| P05 | QCAT and GrandTour | NOT ENOUGH | Exact package rights/inventory; independent calibration and task-matched terrain/contact evidence under approved platform dependencies |
| P06 | QCAT and GrandTour | NOT ENOUGH | Real slip, fall, disturbance, recovery and safety-outcome recordings; recovery-specific ground truth |
| P07 | DROID manipulation analogue only | NOT ENOUGH | Suitcase-scale four-wheel robot trajectories, load/handle events and exact subset rights |
| P08 | No suitable wheel-dynamics dataset established | NOT ENOUGH | Synchronized wheel torque/current/temperature, traction, slip and braking measurements |
| P09 | Automingo-VQA, ZOD and A2D2 | NOT ENOUGH | Rights/derivative clearance, broad geography/weather and flood/water-depth coverage, calibrated multi-sensor ground truth |
| P10 | Automingo-VQA, ZOD and A2D2 | NOT ENOUGH | Synchronized vehicle state and measured hazard outcomes, independent GT and rights-cleared derivative use |
| P11 | Wheels4Wheels | NOT ENOUGH | Scooter-specific raw road imagery, measured water depth, vehicle geometry and dataset commercial rights |
| P12 | Wheels4Wheels | NOT ENOUGH | Raw synchronized IMU, wheel speed, motor/battery energy, temperature, calibration and commercial rights |

## Decision and gate ledger

- **PASS:** No candidate is approved for PUI89 use.
- **CONDITIONAL-HOLD:** Automingo-VQA, RawRipe, BlueberryDCM, Open Access RGB-D Apple, Lychee RGB-D v2, Oxford-IHM, ISR RGB-D, QCAT, GrandTour, ZOD, A2D2, Wheels4Wheels and DROID.
- **REJECT:** KITScenes Multimodal (CC BY-NC 4.0); Waymo Open Dataset (non-commercial); NVIDIA PhysicalAI AV (restricted/platform-specific terms); RealMan commercial access requiring negotiation/purchase and China dependency concerns.
- **Gate A:** NOT PASSED for every candidate; exact embedded-asset rights, provenance and permitted commercial derivative/training use remain unresolved.
- **Gate B:** NOT PASSED; no binaries inspected, complete inventory built, checksums computed, privacy audit performed or task-fit tests run.
- **Founder approval:** NOT GRANTED.
- **Training / evaluation:** NOT PERFORMED.

Status vocabulary: public metadata and licence statements are **DOCUMENTED** only. No dataset acquisition, file inventory, checksum or validation was **IMPLEMENTED/TESTED** in this run. All file-level verification remains **NOT YET VERIFIED**.

## Operating constraints respected

No Kaggle; no binary downloads; no paid services, purchases or cloud/GPU; no GitHub Actions; no adoption of China-origin/China-controlled models, weights, hardware, sensors, SDKs, cloud/compute or platform dependencies; no main-branch edits, merge or deployment. China-origin data is not newly admitted. Synthetic/simulated/generated material is not mixed into the real-world register.

## Next meaningful search targets

1. Coconut-specific field RGB-D with measured maturity, peduncle/cut-point geometry and harvest outcomes.
2. Indoor RGB-D human motion with explicit commercial participant/privacy permissions.
3. Non-China quadruped slip/recovery raw force/IMU recordings with exact commercial rights.
4. Non-China suitcase-scale wheel telemetry with torque/current/temperature and braking labels.
5. Commercially usable road/flood recordings with measured water depth and synchronized vehicle state.
6. Scooter telemetry with raw synchronized IMU, speed, energy and thermal channels.

**No topic is declared ENOUGH — READY FOR NEXT STAGE.**
