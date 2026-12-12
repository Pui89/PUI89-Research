# PUI89 Wave 69 — Real media and raw-data intake pathways
**Date:** 2026-12-12  
**Status:** IMPLEMENTED as a documented intake pathway proposal; not yet a live external upload service or data acquisition.

## Objective
Open lawful, zero-cost routes for original real-world images, video and raw sensor/machine data for all six PUI89 products and 12 Q1 research topics total (two topics per product). The portfolio audit separately specifies 120 lower-level perception tasks (20 per product and 10 per topic).. Preserve original files and provenance. Synthetic fixtures are not real-world evidence.

## Five acquisition channels
1. **Open research repositories:** original institutional/author releases on repositories such as Zenodo, Mendeley Data, institutional repositories and project sites. Record DOI, version, rights statement, file inventory and exact file-level licence. A paper's open-access licence does not automatically license its supplementary media.
2. **Government and public institutions:** open geospatial, agriculture, road, weather, infrastructure and environmental datasets. Verify reuse terms, commercial use, privacy, collection provenance and restrictions on redistribution/training.
3. **Manufacturer and technology-owner releases:** official press/media portals, technical demonstrations, sample recordings and developer datasets. Marketing visibility is not a training licence. Accept only explicit commercial AI-training permission or public-domain/permissive terms covering the actual media; do not bypass access controls or scrape platform videos.
4. **PUI89 / contributor field capture:** original capture by PUI89 or a contributor with documented authority. Capture consent/release, location sensitivity, device/operator, timestamp, sensor configuration, calibration, environment, intended purpose and retention limits before upload.
5. **Raw machine and sensor exports:** original RGB/RGB-D/depth, thermal, LiDAR/point clouds, IMU, GNSS/RTK, wheel encoders, odometry, CAN/vehicle telemetry and machine logs where applicable. Preserve native units, timestamps, calibration, sync offsets, missing values and firmware/device metadata. Never invent absent channels.

## Product modality priorities
- **Coconut Harvest AI:** real orchard RGB/video of whole trees, crowns and bunches; four maturity labels (light green, dark green, yellow, brown); RGB-D/stereo, camera calibration, GNSS/RTK, boom pose/range and harvest-event records when lawfully captured. Apple/other fruit data is transfer-only, not coconut ground truth.
- **PUI89 Sentinel:** outdoor/industrial RGB and video, depth, thermal, LiDAR, IMU, joint/foot state, odometry, terrain and obstacle labels; exclude identity, biometrics, narcotics, X-ray and chemical-identification use.
- **AI HOME:** identity-free indoor RGB/depth/thermal, room/scene context, appliance/environment state and navigation observations; avoid private spaces and sensitive personal content; not medical or certified alarm data.
- **AI NOMAD:** user-directed indoor/outdoor RGB/depth, traversability, curb/ramp/door/obstacle sequences, wheel odometry, IMU and failure/recovery observations; no autonomous-following assumption.
- **PUI89 AI Global SUV:** road-scene video/images, weather/lighting, lane/road geometry, obstacle and hazard labels, depth/LiDAR where licensed, vehicle motion/IMU/GNSS and synchronized event logs; advisory-only scope.
- **PUI89 AI Step-Through Scooter:** rider-perspective and vehicle-mounted road video, road surface/water/flood observations, depth where available, IMU, wheel speed/odometry, GNSS and braking/vehicle-state logs where lawfully collected; rider remains in control.

## 12-topic coverage
The companion CSV now contains 12 topic rows (P01–P12), mapped as two topics per product. The exact original Q1 title wording was not recovered from the available files; the task archetypes are retained as provisional mappings, not represented as the submitted paper titles. The portfolio audit specifies 120 lower-level perception tasks (20 per product, 10 per topic); those are task specifications, not 120 trained models.

## Intake gates
- **G0 Discover:** source lead only; capture canonical URL, owner, country/origin, source type, modality, DOI/release and candidate topic mapping.
- **G1 Rights and authority:** exact file/release terms; explicit commercial use and AI training/adaptation permission; licensor authority; attribution/share-alike obligations; platform terms; contributor consent; privacy/PII; China-origin media is permitted as media under current exception, but China-origin or China-controlled technology, tooling, hardware, dependencies and compute remain excluded.
- **G2 Cost and transfer:** no purchase, subscription, paid API, paid cloud/GPU or hidden access fee. Record exact archive/file sizes, transfer method and bandwidth implications. Do not initiate large transfers until exact size and zero-cost route are confirmed; >2 GB requires explicit user approval before transfer.
- **G3 Quarantine:** acquire only approved sample/files; preserve originals read-only; record source URL, access time, licence snapshot, version, file path, byte size and SHA-256. No training at this gate.
- **G4 Integrity and privacy:** decode/read test, format and dimensions, corruption, duplicates, timestamp/synchronization, metadata, calibration, privacy scan, provenance and label audit. Keep rejected files quarantined or delete according to rights/retention.
- **G5 Dataset approval:** rights + provenance + quality + privacy + product relevance reviewed; create immutable manifest and split by source/session/site/time to prevent leakage. Training approval is a separate explicit decision.
- **G6 Train/evaluate:** only approved dataset IDs and approved splits; record code/model/data hashes, config, compute, metrics, subgroup/condition results, failure analysis and reproducibility. Synthetic smoke must be labelled synthetic.

## Required manifest fields
candidate_id, dataset_id, source_owner, source_url, DOI_or_release, version_or_commit, access_date_utc, capture_country, capture_context, media_origin, modality, exact_file_path, file_bytes, sha256, file_level_license, commercial_use, ai_training_permission, adaptation_permission, attribution_text, share_alike_obligation, contributor_release, privacy_review, china_media_origin, china_technology_dependency, cost_status, quarantine_status, quality_status, product_ids, topic_ids, download_authorized, training_authorized, reviewer, decision, blocker.

## Decisions
- **PASS:** evidence complete for the stated next gate only.
- **CONDITIONAL:** promising source; named evidence still missing; no download/training until cleared.
- **HOLD:** unresolved rights, provenance, privacy, cost, or quality.
- **REJECT:** incompatible licence, unlawful access, prohibited technology dependency, or unmitigable risk.
- A dataset can be usable for exploration but not training; state the permitted action precisely.

## Operational boundary and present status
This PR documents the pathway and coverage matrix. It does not create an external upload portal, download media, grant licences, contact rights holders, or authorize training. Current known baseline remains 0 real media ingested and 0 rights-cleared PUI89 training datasets. Do not report any topic/product as data-ready until its actual files pass G0–G5.
