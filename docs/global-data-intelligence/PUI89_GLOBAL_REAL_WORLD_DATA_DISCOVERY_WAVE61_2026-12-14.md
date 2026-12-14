# PUI89 Wave61 — Dataset Rights and Coverage Update
Date: 2026-12-14
Status: DOCUMENTED — source review only; no data intake or testing

## Executive result
This pass found one useful new coconut image source with a clearly stated CC BY 4.0 dataset licence, refreshed evidence for large real-world quadruped and indoor-navigation datasets, and reaffirmed several attractive autonomous-driving datasets are non-commercial or restricted. No topic meets the sufficiency stopping rule. All twelve remain NOT ENOUGH.

## New and refreshed source decisions

| ID | Candidate | Topics | Source evidence | Decision | Remaining gate |
|---|---|---|---|---|---|
| W61-001 | Coconut tree crown, Mendeley Data V1 (DOI 10.17632/w4t73tvrf8.1; 2022-11-23) | P01-P02 | 400 RGB images, 512×512, daylight 08:00–17:00, commercial plantation, ground-based DSLR, varied elevation/angles and lighting; record states CC BY 4.0. | CONDITIONAL-HOLD | Good real coconut canopy/crown discovery, but not bunch-level four-stage maturity GT, peduncle/cut-point or 3D depth. Verify downloaded file inventory, per-file metadata, attribution and any third-party content before Gate A/B. |
| W61-002 | GrandTour / ANYmal D | P05-P06, P07-P08 transfer | Official page reports 150k images, 40k LiDAR clouds, 49+ environments, 3 LiDAR, 10 cameras, RGB-D/depth, 8 IMUs, proprioception, RTK-GPS; dataset CC BY-SA 4.0, software MIT. | CONDITIONAL-HOLD | Strong real quadruped multi-modal coverage. Review ShareAlike implications and exact version/files; not evidence of PUI89-specific recovery/failure performance. |
| W61-003 | THUD++ dynamic indoor mobile-robot dataset | P03-P04, P07-P08 transfer | Article describes separate Real_Scenes and Synthetic_Scenes; real component includes aligned RGB, depth, PLY point clouds, camera intrinsics, 2D/3D detection, segmentation and pose labels. | HOLD | Exact Zenodo dataset-level licence, privacy terms and component-level provenance must be confirmed. Keep real and synthetic separate. |
| W61-004 | NavWareSet | P03-P04, P07-P08 | Official page reports 192+ minutes interaction data, 172+ minutes annotated trajectories, >1,000 human tracks and >600 robot tracks; LiDAR, RGB-D, video, odometry, occupancy grids. | HOLD | Dataset-level commercial licence and privacy/consent not established from overview. |
| W61-005 | TAIL terrain-aware multimodal SLAM | P05-P08 | Official page confirms 3D LiDAR, stereo, three ground-facing RGB-D cameras, IMU, RTK-GPS and wheeled/quadruped kinematics in deformable granular terrain. | HOLD | Exact dataset licence, release inventory, platform provenance and commercial ML rights unresolved. |
| W61-006 | QuadSLAM | P05-P06 | Official repository describes leg kinematics, joint encoders/contact sensors, IMU and LiDAR over grass, leaf litter, concrete, slopes, stairs, parking and corridors. | HOLD | Public repository does not by itself establish dataset commercial-use rights; verify raw files and licence. |
| W61-007 | ANYmal Perceptive Locomotion & Parkour (RobotData index) | P05-P06 | Index describes real-world terrain episodes with RGB/depth, state/actions, slips and recovery; index labels it Research Only and reports 21k episodes / 780h / 1.4TB. | REJECT for commercial use on current terms | Index is secondary metadata, but explicitly research-only. Do not ingest unless original publisher grants commercial rights. |
| W61-008 | Waymo Open Dataset | P09-P10 | Official terms page identifies March 2025 Non-Commercial Use licence; includes camera/LiDAR data and privacy modifications. | REJECT for commercial PUI89 training absent separate grant | Non-commercial licence is incompatible with commercial-only policy. |
| W61-009 | nuScenes / nuPlan | P09-P10 | Official pages state free use is non-commercial; commercial licensing requires contacting Motional. | REJECT under current public terms | No commercial training until a separate executed licence is obtained. |
| W61-010 | Zenseact Open Dataset (ZOD) | P09-P10 | Official page reports 100k curated frames, 1,473 sequences, 29 drives across 14 European countries; CC BY-SA 4.0. | CONDITIONAL-HOLD | Commercial use is stated, but ShareAlike implications, exact release/file subset and downstream model distribution require legal review. |
| W61-011 | NVIDIA PhysicalAI Autonomous Vehicles v26.09 | P09-P10 | Official dataset page reports 1,700 hours, 306,150 clips, multi-camera, LiDAR and radar; Purdue access record lists 121 TB / 73,941 files and restrictions including AV/ADAS-only use, no surveillance/identification/redistribution and 12-month expiry. | CONDITIONAL-HOLD — restricted | Read and accept full agreement; confirm permitted PUI89 SUV use, download expiry, handling and no prohibited surveillance. This is not a general-purpose dataset. |
| W61-012 | RawRipe | P01 | Repository reports 1,630 real fruit images, including only 72 raw and 78 ripe coconut images; CC BY 4.0 shown in repository. | HOLD | Repository says it hosts structure/scripts while original data is elsewhere; establish image-level provenance and licence. Binary image set not reviewed. |
| W61-013 | QCAT DyRET | P05-P06 | CSIRO record states CC BY 4.0; four foot-end 3-axis force sensors and IMU. | CONDITIONAL PASS — rights/metadata only | Narrow proprioception/contact source; no visual imagery, no broad terrain corpus. Verify actual files before intake. |

## Topic-by-topic coverage register

| Topic | Status | Material remaining gap |
|---|---|---|
| P01 Coconut four-stage appearance maturity | NOT ENOUGH | Need large, rights-cleared bunch-level images across Light Green / Dark Green / Yellow / Brown with independently grounded stage references; canopy-only 400-image set is insufficient. |
| P02 Coconut instance count and 3D harvest target | NOT ENOUGH | Need bunch-instance annotations, aligned depth/point clouds, peduncle/cut-point localization and physical measurements. |
| P03 Privacy-preserving indoor hazard perception | NOT ENOUGH | Need rights-cleared real indoor RGB-D/thermal hazard data and privacy-safe labels; confirm THUD++ real subset licence. |
| P04 Human-aware navigation and safe-hold | NOT ENOUGH | Need rights-cleared human trajectories synchronized with robot pose/odometry and measurable near-miss/uncertainty/safe-stop outcomes. Oxford-IHM and NavWareSet rights remain unresolved. |
| P05 Quadruped terrain/obstacle/slip perception | NOT ENOUGH | GrandTour/QCAT/TAIL/QuadSLAM offer complementary modalities, but no fully cleared unified corpus or exact PUI89 terrain labels. |
| P06 Quadruped stability and recovery | NOT ENOUGH | Need commercially cleared synchronized contact, IMU, joint-state, action and independently defined fall/slip/recovery outcome sequences. |
| P07 Compact four-wheel free-space/traversability | NOT ENOUGH | Need real compact four-wheel robot camera/depth/odometry data over thresholds, curbs, ramps, tight indoor paths. Wheeled TAIL transfer is not enough. |
| P08 Wheel-terrain interaction/failure prediction | NOT ENOUGH | Need wheel torque/current/encoder, suspension/contact and terrain geometry with independently measured slip/stall/immobility outcomes. |
| P09 SUV road-hazard temporal perception | NOT ENOUGH | ZOD and PhysicalAI are candidates, but licensing constraints remain; need unrestricted commercial rights and PUI89-relevant wet/flood/low-visibility coverage. |
| P10 ECHO-Safe evidence-conditioned self-challenge | NOT ENOUGH | Need rights-cleared temporal multimodal data with traceable evidence and independently adjudicable uncertainty/challenge outcomes; no dataset alone proves the method. |
| P11 Scooter flood-hazard perception | NOT ENOUGH | Indi2Go and other scooter sources remain rights-held; need real wet/flood imagery with synchronized calibrated water-depth/road-depth measurements. |
| P12 Two-wheeler action-conditioned world model | NOT ENOUGH | Need commercial-use-cleared scooter trajectories with synchronized camera, IMU/GNSS, controls, wheel/vehicle dynamics and outcomes across manoeuvres and road surfaces. |

## Counts and controls
- New binaries downloaded: 0
- Archive scans / checksums: 0
- Dataset Gate A passed in this wave: 0
- Dataset Gate B passed in this wave: 0
- Training approvals: 0
- Training runs / tests / independent evaluations: 0
- Topics declared ENOUGH — READY FOR NEXT STAGE: 0

## Priority next steps
1. Coconut: verify Mendeley V1 archive inventory and exact file rights; treat as canopy/harvest-context data only, not maturity ground truth.
2. Sentinel: resolve exact GrandTour CC BY-SA and QCAT CC BY intake terms; obtain primary TAIL and QuadSLAM dataset licence records.
3. HOME/NOMAD: obtain THUD++ Zenodo record licence and separate real/synthetic inventories; verify NavWareSet licence/privacy.
4. SUV: reject Waymo/nuScenes public non-commercial terms for current commercial programme; legal review ZOD ShareAlike and NVIDIA's restricted agreement.
5. Scooter: continue seeking freely licensed real scooter camera + telemetry + calibrated water-depth data.

## Sources
- Coconut tree crown Mendeley record: https://data.mendeley.com/datasets/w4t73tvrf8/1
- GrandTour official dataset: https://grand-tour.leggedrobotics.com/
- THUD++ Scientific Data article: https://www.nature.com/articles/s41597-026-07993-8
- NavWareSet official page: https://anr-navware.github.io/navwareset/
- TAIL official page: https://tailrobot.github.io/
- QuadSLAM repository: https://github.com/EN3D-Lab/Quadruped-SLAM-dataset
- ANYmal parkour dataset index: https://robotdata.dev/dataset/anymal-perceptive-parkour
- Waymo Open Dataset terms: https://waymo.com/open/terms/
- nuScenes official data/licensing: https://www.nuscenes.org/
- ZOD official page: https://zod.zenseact.com/
- NVIDIA PhysicalAI dataset card: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- Purdue PhysicalAI access/usage record: https://docs.rcac.purdue.edu/datasets/ai/PhysicalAI-Autonomous-Vehicles/
- RawRipe repository: https://github.com/ai-agriculture-circuits-and-systems/RawRipe
- QCAT CSIRO data record: https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263
