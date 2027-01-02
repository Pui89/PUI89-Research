# PUI89 Global Real-World Data Discovery — 2026-12-28

## Scope and controls
Six products / twelve canonical topics: Coconut Harvest AI (P01–P02), AI HOME (P03–P04), PUI89 Sentinel (P05–P06), AI NOMAD (P07–P08), PUI89 AI Global SUV (P09–P10), and PUI89 AI Step-Through Scooter (P11–P12).

Public-source discovery only. No binaries downloaded; no training, evaluation, checksum verification, or file-level archive inspection performed. Real, synthetic, simulated, and generated data remain separate. No Kaggle, purchases, paid cloud/GPU, Actions, main-branch writes, merges, or deployments.

## New and rechecked candidates

| Candidate | Publicly stated contents | Licence / decision | Topic fit and unresolved checks |
|---|---|---|---|
| Longan cluster weight estimation, University of Bologna repository | 51 real clusters; RealSense D435i RGB-D at 0.4–0.7 m; harvested weights 0.64–3.28 kg; two commercial orchards in Samut Sakhon, Feb–Mar 2026 | CC BY 4.0 stated; CONDITIONAL-HOLD | P02 analogue only, not coconut. Need full record/version/file inventory, contributor rights, capture protocol and privacy review. |
| Coconut harvesting Roboflow v1 | 55 images; coconut, coconut stem, Coconut-harvesting classes | CC BY 4.0 stated; CONDITIONAL-HOLD | Direct P01/P02 subject relevance but small; maturity, 3D geometry, depth, physical measurements and annotation QA not established. |
| da-coconut Roboflow v1 | 322 images; coconut-tree instance segmentation | CC BY 4.0 stated; CONDITIONAL-HOLD | P01 canopy context only; not harvesting or fruit maturity ground truth. |
| RipSetCocoaCNCH12, Zenodo v1 (2023) | 4,116 RGB images, 7,917 instances, five cocoa pod classes, COCO and segmentation masks; listed archive 27.0 GB | CC BY 4.0; CONDITIONAL-HOLD | P01/P02 cross-crop analogue only. Need archive inventory, contributor rights and privacy/provenance checks. |
| QCAT quadruped terrain classification, CSIRO | DyRET; four 3-axis foot-force sensors and IMU; labelled concrete, grass, gravel, mulch, dirt, sand | CC BY 4.0; CONDITIONAL-HOLD | P05/P06 terrain/contact analogue. Need exact version/file inventory, calibration, sampling/timing and data integrity checks. |
| FrictionCoefficient / WaterFilmDepth / VisibleDistance, Mendeley Data v1 (13 Nov 2025) | Spreadsheet measurements of tire–pavement friction by surface/speed, visibility distance and road water-film thickness | CC BY 4.0 stated; CONDITIONAL-HOLD | P09/P10/P11/P12 potentially useful. Chang’an University affiliation means China-origin data exception applies; collection provenance, instruments, authorship rights, exact files and privacy remain unverified. No China-origin technology dependencies permitted. |
| AGHRI | 65 sequences, ~27.4 min, RGB-D/fisheye/LiDAR, 138,741 camera frames, 13,963 LiDAR frames, human 2D/3D boxes and tracks | CONDITIONAL-HOLD | P04/agricultural safety. Dataset index states CC BY 4.0, while SSRN preprint says all rights reserved/no reuse. Resolve dataset-versus-preprint rights distinction; review consent/privacy and files. |
| GrandTour / ANYmal D | 150k images, 40k LiDAR clouds, 49+ environments, cameras, RGB-D, depth, LiDAR, IMU, proprioception and RTK-GPS | CC BY-SA 4.0 stated by project; CONDITIONAL-HOLD | P05/P06/P07/P08 analogue. ShareAlike implications and earlier conflicting rights record remain unresolved. |
| Wheels4Wheels scooter telemetry | 175 ride files, ~1.1 GB telemetry / 122 hours, ~13 GB / 162k+ camera frames | Dataset licence not established; CONDITIONAL-HOLD | P11/P12 strong modality fit. MIT applies to software, not automatically dataset. Consent, exact data rights and file inventory missing. |
| FRED flooded-road dataset | Multi-sensor flood-road camera, LiDAR, IMU/GNSS and semantic labels | CC BY-NC-SA 4.0; REJECT | P09/P10/P11/P12 technically relevant but non-commercial restriction disqualifies. |
| AG-LOAM dataset | Agricultural LiDAR/ROS recordings; ROS1/ROS2 and ground-truth files | CC BY-SA 4.0; CONDITIONAL-HOLD | Potential P02/P05/P07/P08 localization analogue. ShareAlike compatibility and actual rig/dependency origin screening required. |
| Multimodal Agricultural Aerial and Ground Robotics Simulation Dataset | Webots-generated RGB/segmentation and simulated GPS/IMU/LiDAR | Simulation only; CONDITIONAL-HOLD | P01/P02/P05/P07. Keep in SIMULATED partition, never call real-world data. Exact rights and simulator asset provenance need review. |
| NVIDIA PhysicalAI Autonomous Vehicles | 1,700 hours, 306,150 clips, multi-camera with LiDAR/radar subsets | REJECT for current PUI89 reuse plan | Agreement restrictions and technology pathway do not meet current independent reusable commercial data plan. Recheck exact agreement before reconsideration. |

## Per-topic coverage and meaningful gaps

All topics remain NOT ENOUGH for their next stage. No topic meets the exact stopping declaration: ENOUGH — READY FOR NEXT STAGE.

| Topic | Status | Material gap |
|---|---|---|
| P01 | NOT ENOUGH | Coconut maturity/condition labels, orchard/lighting variation, independently auditable annotations. |
| P02 | NOT ENOUGH | Coconut RGB-D/3D geometry, peduncle and cut-point coordinates, force/harvest outcome and physical ground truth. |
| P03 | NOT ENOUGH | Rights-cleared indoor household hazard sequences with reliable event/object labels. |
| P04 | NOT ENOUGH | Privacy/consent-cleared indoor human–robot interaction, synchronized RGB-D/sensors and safety-event labels. |
| P05 | NOT ENOUGH | Non-China-origin/control terrain recordings with calibration and task-relevant ground truth. |
| P06 | NOT ENOUGH | Real slip, fall, impact, balance-loss and recovery recordings with synchronized force/IMU/state labels. |
| P07 | NOT ENOUGH | Four-wheel suitcase-scale robot trajectories and obstacle/handling interactions. |
| P08 | NOT ENOUGH | Wheel torque/current, traction, slip, load, braking and thermal measurements across surfaces. |
| P09 | NOT ENOUGH | Commercially reusable road imagery and measured water-depth/road-condition ground truth with provenance. |
| P10 | NOT ENOUGH | Time-synchronized vehicle, sensor, hazard and intervention/outcome records. |
| P11 | NOT ENOUGH | Scooter imagery/video paired with independently measured road surface and water depth. |
| P12 | NOT ENOUGH | Rights-cleared synchronized scooter IMU, wheel speed, current/voltage, braking, speed and energy telemetry. |

## Gate and evidence status

- Gate A (dataset-level commercial rights, provenance, contributor rights, privacy basis): NOT PASSED.
- Gate B (file inventory, modality integrity, checksums, capture conditions, annotation QA, task fit): NOT PASSED.
- Founder approval for training: NOT GRANTED.
- Downloads / training / independent evaluation: NOT PERFORMED.
- SHA-256: NOT YET VERIFIED.
- Candidate source and stated metadata: DOCUMENTED; no file-level validation claimed.

## Sources
- Longan RGB-D measured-weight dataset: https://amsacta.unibo.it/id/eprint/9240/
- Coconut harvesting: https://universe.roboflow.com/vishnupriya-a-v-s-workspace/coconut-harvesting
- da-coconut: https://universe.roboflow.com/coconut-idnnc/da-coconut-16bgr
- RipSetCocoaCNCH12: https://zenodo.org/records/7968315
- QCAT: https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263
- Road friction / water film / visibility: https://data.mendeley.com/datasets/trrcrgzg75/1
- AGHRI dataset index: https://agri-opencore.org/software-stacks/datasets/
- AGHRI SSRN rights notice: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7360013
- GrandTour: https://grand-tour.leggedrobotics.com/
- Wheels4Wheels: https://wheels4wheels.com/Get_Involved
- FRED: https://huggingface.co/datasets/CMalone-Jupiter/FRED
- AG-LOAM: https://github.com/UCR-Robotics/AG-LOAM
- Agricultural simulation dataset: https://zenodo.org/records/10159039
- NVIDIA PhysicalAI Autonomous Vehicles: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles