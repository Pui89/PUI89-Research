# PUI89 Global Real-Media & Raw-Data Acquisition Pathways
**Version:** 1.0  
**Date:** 2026-12-12  
**Scope:** Six products × twelve research topics (72 workstreams)

## 1. Objective

Create a continuous, zero-purchase-cost pipeline for lawful real-world images, video, depth, LiDAR, thermal, IMU, GNSS, CAN/vehicle telemetry, robot state, force/contact, environmental and agricultural sensor data. The goal is evidence-backed research and commercial product development across all six PUI89 products.

"Zero cost" means no dataset purchase, subscription, paid API, paid cloud/GPU or paid storage. It does not mean rights-free. No dataset enters training merely because it is public or downloadable.

## 2. Five parallel acquisition routes

### Route A — Open and public datasets
Search official dataset publishers, DOI repositories, university repositories, government open-data portals, research consortia, and official dataset cards. Prefer public-domain/CC0 or permissive licences that expressly allow commercial reuse. Record the exact version, licence URL, file-level scope, attribution and restrictions. If unclear, metadata-only D0.5 or link-only D1-L.

### Route B — University, public-sector and research-lab data
Identify research groups working in agricultural robotics, orchard phenotyping, indoor mobile robotics, quadruped locomotion, road safety, vehicle perception, sensor fusion and automotive engineering. Use existing public data first. Where terms require a separate agreement, prepare a permission package for Founder review; do not email, sign, or make commitments without approval.

### Route C — Manufacturer, fleet, farm and operator data
Seek sample packages from vehicle makers, component suppliers, robot makers, farm operators, orchard owners, fleet operators, sensor makers and test facilities. Require a written grant covering commercial AI training/evaluation, copying/retention, annotation, transformations, derivative models, product deployment, attribution, privacy, retention and termination. No implied permission from a press kit, product page or marketing video.

### Route D — PUI89-controlled field capture
Create PUI89 capture protocols and collect real data at controlled sites when equipment and permissions are available:
- Orchard: whole-tree and bunch RGB/video, multi-view, depth/stereo, LiDAR, arm pose, reach/geometry, cut-point and harvest outcome, weather/light and expert labels.
- Sentinel: synchronized RGB/depth/thermal, LiDAR, IMU, joint/leg state, foot contact/force, terrain labels, slip, obstacle and recovery outcomes.
- HOME: consented common-area RGB/depth/thermal, room/obstacle maps, events, sensor status and human-reviewed labels; exclude bedrooms, bathrooms, private conversations and unnecessary identifiable data.
- NOMAD: suitcase-mounted and external RGB/depth, IMU, wheel odometry, GNSS where appropriate, obstacle/curb/surface/weather and human-aware navigation events; privacy-safe public-space capture.
- SUV: synchronized surround cameras, depth/radar/LiDAR where available, IMU/GNSS, vehicle telemetry, road/weather/water-depth observations and human-reviewed road-user labels; test track or permitted routes.
- Scooter: rider-perspective and vehicle-mounted RGB/video, IMU, wheel speed, braking/steering signals where available, road surface, water depth, visibility and mixed-traffic interactions; controlled track before public-road trials.
All field capture requires site/participant permission, lawful basis, safety plan, privacy controls, retention policy and provenance. Never capture private spaces or sensitive personal data by default.

### Route E — Voluntary contributor and owner submissions
Create a contribution portal or structured submission process for orchard owners, drivers, riders, fleet operators, researchers and robot operators. Provide plain-language terms, explicit commercial AI-training opt-in, permitted purposes, withdrawal process for future use, privacy instructions, metadata schema and acknowledgement. Do not scrape personal cloud drives or social media. A contributor must have authority over the submitted media and any third-party content.

## 3. Product × topic intake map

P01 detection/recognition; P02 segmentation; P03 metric geometry/3D; P04 spatial reasoning/localization; P05 temporal perception/tracking; P06 sensor fusion; P07 uncertainty/OOD/failure detection; P08 adverse conditions/robustness; P09 physical interaction/action context; P10 safety/privacy/human-aware operation; P11 generalisation/data integrity/provenance; P12 decision quality/system outcomes.

| Product | Priority real data and labels across P01–P12 |
|---|---|
| Coconut Harvest AI | RGB/video of whole palms, fronds and bunches; expert four-class colour labels (Young Green, Mature Green, Yellow, Brown); bunch masks, peduncle/cut-point, depth/3D geometry, tree/arm localization, reach strata, temporal motion, wind/lighting/rain, occlusion, arm/cut outcomes, safety zones, orchard/session IDs and harvest success/damage. Citrus/apple/tomato are transfer-only, never coconut maturity ground truth. |
| PUI89 Sentinel | Real terrain RGB/depth/thermal, LiDAR, IMU, joint states, foot force/contact, slip, slope, steps, mud, sand, grass, wet surfaces, obstacle/clearance, localization drift, recovery episodes, human proximity, operator interventions and task completion. |
| AI HOME | Consented common-area RGB/depth/thermal, room and object geometry, door/stair/obstacle state, people-presence without identity, event timelines, lighting, sensor failures, near misses, human override and task outcome. |
| AI NOMAD | Suitcase-mounted/external RGB/depth, wheel odometry, IMU, localization, curb/ramp/elevator/door transitions, crowds and obstacles, weather/surface conditions, luggage stability, human-aware distance, alert quality and intervention/outcome. |
| PUI89 AI Global SUV | Real road RGB/surround video, depth/LiDAR/radar, IMU/GNSS, road-user boxes/masks/tracks, lane/road geometry, weather/night/glare, water-depth and wading conditions, vehicle telemetry, localization uncertainty, advisory decisions and safety outcomes. |
| PUI89 AI Step-Through Scooter | Rider/vehicle-mounted road video, two-wheeler and pedestrian interactions, road surface/potholes, water depth, visibility/weather, IMU, speed/brake/steering telemetry, tracking, rider posture/context where consented, alert timing and controlled-test outcomes. |

Every product must cover all P01–P12; the table identifies the modality and ground-truth emphasis, not permission to skip a topic.

## 4. Intake gates and allowed actions

- D0 Discover: public source metadata and contact route.
- D0.5 Metadata intake: title, DOI, owner, source URL, licence text, file inventory, version, modalities, size, geography, terms and checksums published by source. No media bytes copied.
- D1-L Link-only: rights/access/copy permission uncertain; retain only minimal metadata and source link.
- D1-M Quarantine: copy only where applicable law and exact terms permit retention; no annotation, model input, training or redistribution.
- D1-S Small sample: smallest lawful sample only after copy/retention permission and privacy pre-screen; quarantine only.
- D2 Rights/origin: verify rights holder, exact file coverage, commercial AI/ML training and evaluation, derivatives, model/product deployment, attribution/share-alike, redistribution, third-party material and provenance.
- D3 Privacy/ethics/safety: consent/legal basis, faces/plates/voices/location, private spaces, sensitive metadata, redaction and retention.
- D4 Integrity/quality: original hashes, file integrity, capture authenticity, calibration, timestamps, units, duplicates, sensor synchronization and label fitness.
- D5 Annotation approval: task-specific ontology, expert guide, annotator qualification, adjudication and agreement.
- D6 Split approval: group by orchard/tree/session, property/site, robot, vehicle, route, driver/rider and time as applicable; prevent frame/clip/sequence leakage; freeze external test set.
- D7 Training/evaluation: exact approved manifest + model/checkpoint + purpose + reproducible config only.
- D8 Release: separate product, publication, redistribution and deployment approval.

PASS / CONDITIONAL / HOLD / REJECT must be recorded. CONDITIONAL and HOLD are not training permissions. A training manifest must list each asset ID, immutable source version, original filename, byte size, SHA-256, licence/permission evidence, privacy decision, modality, labels, split and approved purpose.

## 5. Candidate source families to operationalise

These are source leads, not blanket approvals:
- GrandTour (LeggedRobotics): multi-modal quadruped data with RGB, RGB-D, depth, LiDAR, IMU and proprioception; CC BY-SA 4.0 stated by publisher. Review share-alike implications before model/product use. https://grand-tour.leggedrobotics.com/
- CitrusFarm (UC Riverside): agricultural robot sequences with stereo RGB, depth, thermal, LiDAR, IMU, GPS-RTK and other modalities; CC BY-SA 4.0. Transfer to orchard geometry/localization only; not coconut maturity labels. https://registry.opendata.aws/citrus-farm/
- QCAT (CSIRO): quadruped leg force and IMU time series; CC BY 4.0 and free access stated by Research Data Australia. Sensor-only, no RGB. https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263
- AI in Agriculture dataset directory: useful discovery index; re-check every original publisher licence. TomatoMAP currently has conflicting commercial-use statements, so HOLD pending rights-holder clarification. https://aiinagriculture.org/datasets/
- CROWD: global dashcam index/segments and derived labels; underlying YouTube video files are not redistributed and remain subject to original platform/uploader rights. Use for metadata/research discovery only unless each video is independently cleared. Do not adopt its YOLO11-derived labels/models as PUI89 dependencies. https://crowd-dataset.github.io/
- nuScenes and Waymo Open Dataset: useful technical reference leads, but published terms are non-commercial; do not use for PUI89 commercial training without a separate written commercial licence. https://www.nuscenes.org/ ; https://waymo.com/open/terms/
- Kled Consumer Dashcam Video: provider states contributors opted into non-exclusive commercial training and offers sample requests; not assumed free/no-cost. HOLD until zero-cost access and all contractual terms are confirmed. https://www.kled.ai/datasets/upload-your-dashcam

## 6. Zero-cost acquisition and storage execution

1. Use existing free publisher download routes and public institutional repositories only after rights screening.
2. Use small representative samples and dry-run inventories before any large transfer.
3. Do not download multi-terabyte releases wholesale. Check available storage, bandwidth, file sizes, rate limits and hashes first.
4. Prefer publisher-provided checksums; calculate SHA-256 locally after lawful acquisition.
5. Store source files read-only in a quarantine layout; store manifests, rights evidence, annotation derivatives and training splits separately.
6. If runtime network egress or storage is unavailable, continue D0/D0.5 metadata intake and record the blocker. Do not claim media acquisition.
7. No paid cloud/GPU/API/storage, no unapproved GitHub Actions, no requirement to use the user's personal laptop.

## 7. Required source record

Every candidate row must include: intake ID; product(s); P01–P12 topic(s); source/publisher; DOI/version/revision; country and capture context; modalities; raw file inventory and sizes; exact licence/permission URL and text; commercial AI-training status; copy/retention status; privacy/consent status; provenance; checksum status; annotation status; split status; current gate; blockers; next action; download authorization; training authorization.

## 8. Operating rule

Run source discovery, rights review, privacy review, sample planning and protocol design in parallel across all six products × 12 topics. Never confuse a lead with acquired media, quarantine with approved training data, or a benchmark result with product validation. Expand the queue continuously; promote assets only on evidence.
