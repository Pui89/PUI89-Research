# PUI89 Wave62 — Flood Evidence and Quadruped Data Dependency Review
Date: 2026-12-15
Status: DOCUMENTED — discovery and preliminary screening only

## Executive summary
Wave62 focused on two material gaps: (1) real flood-depth evidence that can support rider/vehicle hazard perception, and (2) quadruped sensor corpora whose platform provenance does not violate PUI89's China-technology exclusion.

No binaries were downloaded, no hashes were computed locally, no archives were scanned, and no training or evaluation was performed.

## New and refreshed candidates

| ID | Candidate | Topic fit | Source facts | Decision | Reason / next gate |
|---|---|---|---|---|---|
| W62-001 | HKFlood-SMDepth | P09-P11 transfer | 62 geolocated social-media images from Hong Kong 2023 flood, with flood-depth annotations; 44.8 MB ZIP; CC BY 4.0; record v1 published 2025-12-13, modified 2026-04-21. | CONDITIONAL-HOLD | Strong image + depth annotation lead, but verify consent/platform rights, exact depth measurement methodology, privacy, image provenance and whether annotations are measured or inferred. Social-media image rights/privacy need particular scrutiny. |
| W62-002 | STURM-FloodDepth Flooded Cars | P09-P11 transfer | 3,367 cropped vehicle images, five flood levels; Zenodo v1, 2025-02-07. Images derived from another dataset and further processed/upscaled. | HOLD | Exact dataset licence and original-image rights were not established in the accessible record. Labels are relative vehicle-feature levels, not direct water-depth measurements. Trace original source and model-generated/upscaled processing. |
| W62-003 | HISEA-1 SAR Floodwater Mapping | P09-P11 contextual only | 20 SAR scenes from three 2021 flood events; 2,340 labelled samples; 119.7 MB; CC BY 4.0. | CONDITIONAL-HOLD | Satellite SAR water-body masks are not street-level camera perception or calibrated road water depth. Verify source-data rights and label provenance. |
| W62-004 | Groundsource global flood-event records | P09-P11 contextual only | 2.6 million historical flood events from news articles, >150 countries; 667.1 MB Parquet; CC BY 4.0. | CONDITIONAL-HOLD | Useful event/context metadata, not image/video or pointwise water-depth ground truth. Check upstream news-source attribution and field schema. |
| W62-005 | EuroFlood / CEMS-EFAS depth-map index | P09-P11 contextual only | Index describes ~3,610 satellite-derived observed flood-depth maps across Europe, 2015–2025; source maps described as CC BY 4.0. | CONDITIONAL-HOLD | Potential spatial flood-depth context, not vehicle-mounted perception; verify index and upstream raster licences/version and actual data access. |
| W62-006 | JEPLO quadruped dataset | P05-P06 | 8 sequences; LiDAR, built-in IMU, joint encoders, 6-DoF GT; indoor GT at 100 Hz; 9.85 GB. Dataset card says GPL-3.0. Recorded on Unitree Go2. | REJECT for PUI89 technology policy | Although modalities and GT are valuable, collection depends on Unitree Go2, a China-origin platform explicitly excluded by PUI89's technology-dependency rule. Do not ingest as an approved technology/data dependency. |
| W62-007 | QuadSLAM quadruped dataset | P05-P06 | 22 sequences; ROS bags with LiDAR, IMU, joint encoders, contact sensors; reported millimetre-level total-station trajectory GT; example sequence 12.1 GB. | REJECT for PUI89 technology policy | Captured on Unitree Go2, a China-origin platform. Platform dependency exclusion overrides task fit and does not imply the raw data are unusable for every purpose outside PUI89. |
| W62-008 | GrandTour / ANYmal D | P05-P06 | 49+ environments; 150k images; 40k LiDAR clouds; 3 LiDAR, 10 cameras, RGB-D, depth cameras, IMUs, proprioception and RTK-GPS; CC BY-SA 4.0. | CONDITIONAL-HOLD | Strong non-China platform lead (ANYmal D / ETH ecosystem). Review ShareAlike impact, exact dataset release, component provenance and file-level integrity before intake. |
| W62-009 | TartanGround | P05-P08 transfer only | >1.44M samples; stereo RGB, depth, segmentation, flow, disparity, LiDAR, IMU, 6-DoF poses and occupancy; CC BY 4.0; 17.9 TB. | CONDITIONAL-HOLD — SIMULATED ONLY | Explicitly keep separate from real-world data. Very large download burden; use metadata/selective access only if free and authorized. |
| W62-010 | Wheels4Wheels Bolt phototelemetry | P07-P12 transfer | ~122 hours telemetry, 175 rides, ~1.1 GB JSON; ~13 GB / >162k JPEG frames, May 2025. | HOLD | Software is MIT but dataset access is by request; MIT software licence does not grant dataset rights. Need explicit commercial data rights, privacy, vehicle/sensor provenance. |
| W62-011 | MOTOR two-wheeler rider dataset | P11-P12 | 1,629 sequences, 25+ hours, multi-view video, gaze, audio, GPS/IMU; 106 GB; current card CC BY-NC 4.0. | REJECT | Non-commercial licence; no PUI89 commercial training. |

## Source-level notes
- JEPLO's dataset card explicitly shows GPL-3.0 and documents Unitree Go2 capture, 8 sequences and 9.85 GB. PUI89 rejection is based on the platform dependency policy, not an assumption that GPL-3.0 is non-commercial.
- QuadSLAM documents 22 sequences and detailed raw sensor types but also identifies Unitree Go2 as the collection platform; reject under PUI89's China-platform exclusion.
- GrandTour's official page describes ANYmal D, multimodal payload, 49+ environments and CC BY-SA 4.0. This is a stronger platform-policy fit, but ShareAlike still requires legal review.
- MOTOR's current dataset card explicitly states CC BY-NC 4.0; reject for commercial use.
- HKFlood-SMDepth and HISEA-1 show CC BY 4.0 on their records; this does not remove privacy, upstream provenance or label-methodology checks.

## Per-topic coverage decision

| Topic | Status | Material remaining gap |
|---|---|---|
| P01 | NOT ENOUGH | Commercially cleared real coconut images with defensible four observable appearance groups and capture diversity; no unsupported maturity claims. |
| P02 | NOT ENOUGH | Coconut bunch instances, aligned depth/3D pose, peduncle/cut-point geometry and independent measurement ground truth. |
| P03 | NOT ENOUGH | Commercially cleared real indoor hazard imagery with privacy-safe provenance. |
| P04 | NOT ENOUGH | Real synchronized human/robot trajectories, obstacle geometry and safe-hold outcomes under varied dynamic conditions. |
| P05 | NOT ENOUGH | Non-China-platform quadruped visual + LiDAR + proprioceptive data across terrain types with commercial rights. |
| P06 | NOT ENOUGH | Non-China-platform slip, disturbance, loss-of-balance and recovery sequences with reliable ground truth. |
| P07 | NOT ENOUGH | Cleared real compact four-wheel mobility sequences over thresholds, curbs, ramps and uneven surfaces. |
| P08 | NOT ENOUGH | Wheel-terrain forces, slip, torque/current, wheel speed and mobility-failure labels for compact wheeled robots. |
| P09 | NOT ENOUGH | Commercially cleared real road temporal multi-sensor data plus measured flood/road hazard evidence. Satellite/event records are contextual only. |
| P10 | NOT ENOUGH | Independent evidence streams and timestamped outcomes for uncertainty-conditioned challenge/response; no benchmark corpus identified. |
| P11 | NOT ENOUGH | Vehicle-mounted real video paired with measured water depth and safe/unsafe passage outcomes; flood image leads remain conditional or indirect. |
| P12 | NOT ENOUGH | Commercially cleared two-wheeler video + synchronized IMU/GNSS/vehicle dynamics, including adverse surface and water conditions. |

No topic reached the stopping threshold. Do not emit ENOUGH — READY FOR NEXT STAGE.

## Intake and execution status
- Candidate records added: 11
- Binary downloads: 0
- Local SHA-256 checks: 0
- Archive scans: 0
- Gate A passes: 0
- Gate B passes: 0
- Training approvals: 0
- Training runs: 0
- Independent tests / validation / evaluation: 0

## Next priorities
1. Prioritize HKFlood-SMDepth only for rights/provenance and label-method review; do not treat social-media reuse as automatically permitted.
2. Seek directly measured street-level flood depth paired with road/vehicle camera imagery, not only satellite flood masks or event records.
3. For quadruped research, prioritize GrandTour and other non-China-platform corpora; exclude Unitree Go2-derived JEPLO and QuadSLAM from PUI89's technology dependency pool.
4. For P01-P02, continue targeted coconut orchard RGB/RGB-D search; citrus and generic fruit data remain transfer-only.
5. For P07-P08, pursue non-China compact wheeled robot datasets with wheel encoders, motor current/torque and contact/slip labels.
6. For P11-P12, keep MOTOR rejected and seek a commercial-rights scooter dataset or a direct lawful acquisition route.

## Governance
This PR contains documentation and a candidate manifest only. No data were acquired or approved. No paid services, purchases, cloud GPU, Kaggle, GitHub Actions, main-branch changes, merge or deployment.
