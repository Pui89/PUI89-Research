# PUI89 Shared AI Core — P01–P12 real-data capture and annotation protocol

**Status:** IMPLEMENTED AS A COLLECTION SPECIFICATION; no data captured or approved by this document.  
**Scope:** six products, 12 workstreams. All collection must be lawful, no-cost, commercial-AI-training compatible, and exclude China-origin/China-controlled equipment, platforms, operators, processors, and data sources.

## Common intake rules

1. Record source URL or field-session evidence, exact capture date/time/time zone, country, site owner/rights holder, camera/sensor make/model and origin, firmware/software, operator, processing/storage country, consent/notice basis, licence/permission evidence, and SHA-256 for every original file.
2. Store raw files outside Git in a restricted quarantine. Never commit images, video, telemetry, credentials, faces, plates, addresses, or private location metadata.
3. Keep source-level PASS separate from asset-level D0–D8 review. A source-level PASS only permits sample-first acquisition. No training until asset-level rights, privacy, provenance, annotation, leakage and human D7/D8 approval are all PASS.
4. Use immutable original files. Derivatives must have parent asset ID, transformation code/version, parameters, timestamp and output hash. No destructive edits.
5. Split by independent group, never random adjacent frames: orchard/tree/season; building/site/day; robot/platform/terrain/site; road trip/vehicle/route/day; flood site/event/day. Keep near-duplicates and all frames from one sequence in one split.
6. Double-annotate at least 10% of pilot items; adjudicate disagreements; record annotator IDs, guideline version, confidence and provenance. Never treat model predictions as ground truth.
7. Every dataset record must state permitted product/topic scope. Transfer learning evidence is not product validation.

## Pilot design targets

The following are feasibility-pilot targets, not statistically powered training-set sizes, Q1 publication guarantees, or product safety evidence. Begin with 50 independent scenes/episodes per topic where practical, spread across at least five conditions and three capture sessions/sites. If that target is infeasible or unsafe, document the limitation rather than fabricate or duplicate samples.

| Topic | Pilot capture unit and modalities | Required ground truth | Diversity and grouping | Primary evaluation |
|---|---|---|---|---|
| P01 Coconut maturity | Independent bunch/tree views; RGB stills and short video | Four classes: Young Green, Mature Green, Yellow, Brown; mixed/pressed-colour selection label; expert consensus | Tree, orchard, cultivar if known, season, illumination, distance, occlusion; split by tree/orchard/season | Macro-F1, per-class recall, confusion matrix, calibration, abstention |
| P02 Coconut 3D localization | Synchronized RGB + depth/stereo; calibration and boom pose metadata | 3D fruit/bunch centre, surface/approach point, cut-point and uncertainty from measured reference | Tree/orchard, range bands, sensor calibration, pose, foliage; split by tree/site/session | 3D position error, cut-point error, success within tolerance, coverage-risk |
| P03 HOME hazards | Common-area RGB/depth/thermal clips only; no bedrooms/bathrooms/private spaces | Hazard type, location, onset/offset, severity rubric; identity-free labels | Building, room type, day/night, lighting, clutter, hazard type; split by building/day | Event precision/recall, mAP/IoU, time-to-detect, false alerts/hour |
| P04 HOME scene/navigation | RGB-D, odometry, IMU sequences in consented common areas | Static scene classes, traversable regions, obstacle boundaries, occupancy-free map | Building, floor, route, surface, lighting; split by building/route/day | mIoU, traversability IoU, localization drift, collision-free simulated replay |
| P05 Sentinel terrain | RGB/RGB-D, LiDAR, IMU and synchronized robot state from eligible non-China platform | Terrain class, obstacle geometry, traversability and safe/unsafe segment labels | Platform, terrain, slope, wet/dry, vegetation, site; split by platform/site/day | mIoU, obstacle recall, traversability AUROC, distance/height error |
| P06 Sentinel stability | Synchronized IMU, joint/proprioception, foot contact and RGB video | Slip, stumble, fall, recovery onset/end; expert event adjudication | Platform, gait, surface, slope, payload, speed; split by platform/site/session | Event F1, onset latency, false alarms/hour, recovery-state classification |
| P07 NOMAD mobility perception | Four-wheel small-base RGB-D/video, wheel odometry and IMU | Obstacle class/geometry, free-space and traversable path | Wheelbase/load, floor, curb/ramp, lighting, indoor/outdoor; split by site/day/configuration | mIoU, obstacle recall, path clearance, localization drift |
| P08 NOMAD wheel interaction | Wheel speed/current, IMU, odometry, RGB-D and controlled test log | Slip ratio/state, stuck onset, wheel-ground contact and recovery outcome | Surface, slope, wheel/load, speed, moisture; split by physical test session/surface | Slip MAE, stuck-event F1, prediction lead time, recovery success |
| P09 SUV temporal road scene | Forward road video with synchronized depth/LiDAR/radar only where lawful; vehicle signals | Frame/track labels, lane/road segmentation, hazard onset and temporal association | Country, route, weather, day/night, road type, vehicle; split by trip/route/day | mAP, mIoU, HOTA/IDF1 where tracking applies, event recall, latency |
| P10 SUV risk/uncertainty | Road sequences with independent expert risk review and evidence references | Risk category, evidence spans, uncertainty/unknown, abstain/hand-off decision | Route, hazard class, weather, annotator; split by trip/site/day | Macro-F1, Brier/ECE, selective risk-coverage, false high-risk rate |
| P11 Scooter flood depth | Fixed reference camera + calibrated depth/stereo where possible; water gauge and road/wheel reference | Independently measured water depth, water boundary, road edge, uncertainty | Site, depth band, flow, turbidity, rain, road surface, vehicle geometry; split by site/event/day | Depth MAE/RMSE, boundary IoU, error by depth band, abstention rate |
| P12 Scooter temporal hazards | Scooter/motorcycle camera + IMU/vehicle telemetry from lawful controlled/public collection | Hazard/event labels, temporal state, future-state horizon and expert outcome | Vehicle, route, speed band, road type, weather, rider consent; split by trip/route/day | Event F1, horizon-wise recall, time-to-event error, calibration |

## Topic-specific safety and privacy constraints

- P01/P02: no climbing; no human placed under suspended loads; cut-point labels from safe ground-based reference trials only.
- P03/P04: no face recognition, identity inference, private-room capture, audio recording by default, or occupancy identity labels. Blur incidental faces/plates before annotation where lawful.
- P05/P06: no hazardous fall induction, unsafe slopes, or unapproved autonomous trials. Use instrumented low-risk tests and safety observer.
- P07/P08: use safe test fixtures and guarded obstacle courses; never infer passenger safety from suitcase prototype tests.
- P09/P10: advisory perception only; no control actuation or public-road experiments that create risk. Remove/obscure plates and faces as required.
- P11/P12: no riding into floodwater for data collection; use fixed sensors, controlled shallow test rigs, closed-course capture and independently measured depth.

## Exit criteria before a training run

- Exact source/version/file and commercial AI-training permission documented.
- Non-China capture, ownership/control, sensor/platform and processing provenance verified.
- SHA-256 and byte size match the source receipt; archive inspection completed safely before extraction.
- Asset-level privacy review and any redaction completed.
- Annotation guideline frozen; double-label agreement and adjudication report stored.
- Grouped train/validation/test split reviewed for site, sequence, subject, route and near-duplicate leakage.
- Baseline and metrics pre-registered; human reviewer approves D7/D8 in the asset manifest.
- Training run records code commit, config, dependency versions, random seed, hardware/runtime, dataset manifest hash, checkpoint hash and evaluation report.
