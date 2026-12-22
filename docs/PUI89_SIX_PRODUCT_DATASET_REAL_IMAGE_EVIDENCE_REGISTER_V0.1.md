# PUI89 Six-Product Dataset & Real-Image Evidence Register

**Document ID:** PUI89-DATA-REG-001  
**Version:** 0.1  
**Date:** 3 December 2026  
**Status:** Proposed data-governance workflow — owner review required  
**Portfolio:** Exactly six active products. Shared AI Core is infrastructure, not a seventh product.

> **Current labeling policy:** No human annotation, manual correction or pseudo-labels are allowed. Automatic ground truth must come only from synthetic scene geometry, simulator states, physics, direct sensor measurements, calibrated geometry, deterministic rules or traceable metadata; unsupported labels are UNKNOWN.

**Status notice:** This is a schema and review workflow, not a dataset. No real images or videos are included or claimed as acquired, licensed, approved, annotated or validated. The six CSV files are empty templates. Do not download, copy, upload, train on or redistribute any asset until its rights, privacy and provenance have been reviewed and the required approval has been recorded under PUI89 policy. Media may originate from any country, including China; the separate non-China-origin/control restriction applies to non-media technology resources.

## 1. Purpose and mandatory rules

This register makes every proposed image, video, extracted frame, automatically generated ground-truth label and dataset split traceable to its source and permitted use. It connects the six-product AI Capability Matrix to future dataset/model experiments.

1. Commercial-use-only: non-commercial, research-only, personal-use, unclear or conflicting rights are unacceptable.
2. Media-origin neutrality: genuine images, videos and sensor recordings may originate in any country, including China. Do not reject media solely by capture country, publisher/contributor location, hosting country or historical device make. Each asset still requires source-authority, provenance, privacy and explicit commercial AI/ML rights review. Separately, PUI89 excludes China-origin or China-controlled non-media technology it would acquire or depend on (models/weights, software/tools/SDKs, cloud/services, hardware/sensors/robots/vehicles, suppliers and technology partners) unless separately approved.
3. Evidence before use: a URL, search result, model-card badge, free download or public visibility is not proof of a commercial-use licence.
4. Review rights separately for access, download, storage, modification, annotation, ML training, evaluation, publication, redistribution and commercial product use.
5. Code, model weights, datasets, images, videos, annotations and metadata may have different rights.
6. This register does not authorise downloading, purchases, subscriptions, external APIs, cloud processing or physical capture.
7. Proposed source is not an acquired asset; acquired is not rights-cleared; rights-cleared is not automatically ground-truth generated; ground-truth generated is not benchmarked; benchmarked is not product-validated.

## 2. Register files

| File | Purpose |
|---|---|
| datasets/register/coconut_harvest_ai_assets.csv | Coconut fruit/bunch imagery and video, including high-canopy coverage |
| datasets/register/sentinel_assets.csv | Terrain, obstacles, inspection and robot-sensor evidence |
| datasets/register/ai_home_assets.csv | Condo lobby/corridor/doorway and indoor obstacle evidence |
| datasets/register/ai_nomad_assets.csv | Four-wheel assistant surfaces, ramps, thresholds and obstacles |
| datasets/register/global_suv_assets.csv | Road users, road context, weather, hazards and water-on-road evidence |
| datasets/register/step_through_scooter_assets.csv | Rider-view road users, road surfaces, potholes, water and hazards |

Each CSV is intentionally header-only. Create one row per original source asset. For video, register the original video and each derived frame separately, linking every frame to its parent video and exact timestamp. Do not use one row to represent an unrelated collection.

## 3. Required record fields

| Group | Fields and meaning |
|---|---|
| Identity | asset_id (immutable PUI89 ID), product_id, asset_type (image/video/frame/depth/pointcloud/other), record_status |
| Source | source_title, source_url, source_owner, creator, source_platform, capture_date, access_date, original_filename |
| Licence | license_name, license_version, license_url, license_evidence_ref, attribution_text, license_review_status, reviewer, review_date, review_notes |
| Permitted acts | Separate yes/no/unknown fields for commercial_use, ml_training, evaluation, modification, annotation, publication, redistribution, local_storage and derivative_frames |
| Origin/provenance | creator_country, source_country, controlling_entity, hosting_country, supplier_origin, origin_review_status, origin_evidence_ref |
| Integrity | sha256, file_size_bytes, mime_type, width_px, height_px, duration_ms, frame_rate_fps, codec, metadata_status, transformation_log |
| Context | capture_location_code (non-identifying), environment, lighting, weather, sensor_type, viewpoint, range_m, session_id, parent_asset_id, frame_timestamp_ms |
| Automatic ground truth | task_ids, class_labels, label_generation_method, ground_truth_source, rule_or_simulator_version, source_ref, unknown_policy |
| Privacy | personal_data_present, consent_status, face_plate_screening, privacy_review_status, retention_rule |
| ML governance | split_group_id, dataset_split, leakage_check_status, duplicate_check_status, intended_use, approval_status, approval_scope, notes |

Use unknown rather than guessing. Use ISO 8601 dates/timestamps, SI units and controlled vocabulary. Do not store personal names, private addresses, phone numbers or unnecessary personal data.

## 4. Status vocabulary

Asset lifecycle:
- DISCOVERED — candidate source identified; not approved.
- METADATA_PENDING — basic source details are being checked.
- RIGHTS_HOLD — licence or commercial-use evidence is incomplete/ambiguous.
- ORIGIN_HOLD — origin/control is unclear.
- REJECTED_RIGHTS — rights fail PUI89 requirements.
- REJECTED_ORIGIN — origin/control conflicts with PUI89 policy.
- APPROVED_FOR_ACQUISITION — owner-authorised acquisition after rights and origin gates pass. Does not authorise spending or paid services.
- ACQUIRED_UNVERIFIED — file is in approved local custody but integrity/privacy checks are incomplete.
- INTEGRITY_VERIFIED — SHA-256 and file metadata recorded.
- AUTO_GT_PENDING — deterministic/synthetic/sensor ground-truth generation has not yet been completed.
- AUTO_GT_GENERATED_PENDING_QA — generated labels exist but automated integrity/consistency checks remain incomplete.
- AUTO_GT_VERIFIED — generation provenance, deterministic rules and integrity checks passed for the stated task/version; this is not independent physical validation.
- SPLIT_ASSIGNED — leakage-aware split group and partition recorded.
- EXCLUDED — excluded from a dataset with reason.
- REVOKED — permission withdrawn or evidence invalidated; quarantine/remove from permitted workflows following legal review.

Review status fields: PASS, FAIL, HOLD, NOT_REVIEWED, NOT_APPLICABLE. Missing licence or origin evidence is never PASS.

Dataset use status: NOT_FOR_USE, METADATA_ONLY, EVALUATION_ONLY, TRAINING_AND_EVALUATION, PUBLICATION_RESTRICTED — only where the exact rights permit that scope. Do not infer one permission from another.

## 5. Mandatory rights and origin review

Before acquisition or ML use, retain exact licence text or a durable evidence reference and review:
- Asset owner, creator, and whether the uploader had authority to license it.
- Exact licence name/version and platform terms, contractual restrictions, attribution, share-alike, field-of-use and no-derivatives clauses.
- Explicit commercial-use permission and separate permission for ML training, evaluation, modification, annotation, publication and redistribution.
- Whether the licence applies to the image/video itself, not merely the hosting website or surrounding code.
- Model releases, property releases, location restrictions and privacy/consent where relevant.
- For media assets, record capture country/date/site where known, creator/contributor, publisher/depositor, rights holder, source authority, hosting location and device make/model where known. Unknown media-origin details are provenance gaps to investigate; they are not an automatic country-based rejection.
- For non-media technology resources, record country of origin, owner/maintainer, controlling organisation, supplier and hosting/control relationships, and apply the separate PUI89 technology-origin restriction.
- If rights, source authority, privacy or relevant provenance evidence is unclear or conflicting, set HOLD. Non-commercial/research-only/personal-use or prohibited technology origin means reject.

A search thumbnail, social-media post, public web page, “free” label, unverified Creative Commons badge, unrelated permissive code licence or dataset page that omits underlying image rights is insufficient by itself.

## 6. Product-specific metadata

### Product 1 — Coconut Harvest AI

For high-canopy samples, record:
- tree_height_m, tree_height_method, tree_height_uncertainty_m.
- canopy_height_m, canopy_height_method, canopy_height_uncertainty_m.
- camera_to_target_distance_m as a separate measurement, never substituted for tree/canopy height.
- camera_height_m, viewpoint_elevation_m, view_angle_deg, tree_id, orchard_id and cultivar.
- C01 appearance_group: one of the four canonical observable external-appearance groups; derive only from declared synthetic appearance parameters or deterministic appearance rules. Do not infer biological maturity, cultivar, internal quality or harvest readiness. No human confirmation/annotation.
- fruit_count_visible, bunch_id, occlusion_level and harvest_outcome only when observed and verified.

Target coverage: tree/canopy height 0–30 m; an initial measured 0–20 m subset is acceptable. Height and camera-to-target distance remain separate. Capture only from safe, authorised ground/elevated platforms; no tree climbing or unsafe capture.

### Product 2 — Sentinel

Record actual sensor configuration (RGB/depth/stereo/LiDAR/IMU), mounting pose, calibration, robot pose if known, surface class, measured slope/roughness, obstacle dimensions/range and sensor health. Do not label traversability from appearance alone where physical ground truth is required.

### Product 3 — AI HOME

Limit scenarios to condominium common areas such as lobbies, corridors and doorways. Record zone code, floor type, lighting, reflective/glass surfaces, obstacle type, sensor mounting and privacy review. Do not collect private-room imagery or perform face identification.

### Product 4 — AI NOMAD

Record four-wheel platform viewpoint, floor/surface type, ramp gradient, threshold/step height, obstacle dimensions, payload only if measured, motion state and sensor configuration. Keep controlled indoor and outdoor evidence separate.

### Product 5 — AI Global SUV

Record camera/radar/LiDAR configuration, calibration, vehicle/sensor pose, road class, weather/light, road-user classes, event timestamps and measured reference values. Water-depth labels require a physical measurement method and uncertainty; visual appearance alone is not depth ground truth.

### Product 6 — AI Step-Through Scooter

Record rider/camera viewpoint, mounting and vibration, road surface, pothole/debris/water labels, weather/light, speed only when measured, sensor configuration and event lead-time reference. Flood depth requires measured ground truth. Never infer safe water-crossing capability from images.

## 7. Video and derived-frame rules

1. Register each original video as an asset with its own rights, source and SHA-256.
2. Register each extracted frame separately with parent_asset_id, timestamp_ms and extraction method/version.
3. Record frame sampling rate and temporal filtering; retain source-video ID in every derivative.
4. Do not split neighbouring frames from one video/session across train, validation and test.
5. Group by orchard/tree/session, building/site/session, route/day/session, or vehicle/rider/session as appropriate.
6. Check near-duplicates across videos and camera bursts; retain a duplicate report.
7. Preserve only metadata and derivatives permitted by the source licence. Rights revocation must propagate to derived frames and manifests where required.

## 8. Dataset split and leakage controls

- Define split_group_id as the real independent unit before assigning a split.
- Use group-wise train/validation/test separation. Examples: tree/orchard, robot mission/site, building/session, route/day, vehicle/rider/session.
- Lock final test data. Do not use it for threshold/prompt tuning, model selection or automatic-ground-truth rule tuning.
- Keep simulation/synthetic data in a separate domain label; do not mix it with real-world test results.
- Run exact SHA-256 and perceptual/near-duplicate checks before split assignment.
- Record split algorithm, random seed, date, code/config version and manual overrides.
- Re-splitting requires a new dataset version and written reason.

## 9. Integrity, storage and audit

- Calculate SHA-256 over exact original file bytes only after authorised acquisition; never invent or copy a hash from a web page.
- Keep originals read-only; derivatives receive new asset IDs and hashes.
- Store files only in owner-approved, access-controlled local storage. No public bucket or cloud upload is authorised here.
- Maintain an append-only change log for rights status, metadata corrections, annotation revisions, split changes and revocation.
- Do not commit image/video binaries or personal data to Git. This repository contains schemas, metadata templates and documentation only.
- For future transfers, verify hashes before and after transfer and record custodian/date.
- A checksum proves file integrity, not copyright permission, provenance or label truth.

## 10. Automatic ground-truth generation protocol

Human annotation, manual label correction and pseudo-labels are prohibited across all 12 topics. Generate labels only from traceable synthetic scene geometry, simulator states, physics, direct sensor measurements, calibrated geometry, deterministic rules and metadata.
- Record topic_id, label_generation_method, ground_truth_source, source_ref, generator/rule version and asset hash.
- Preserve synthetic ground truth separately from physical measurements; never describe simulation output as physical validation.
- AI/model predictions must never be used as ground truth or fed back as pseudo-labels.
- Use UNKNOWN when the permitted evidence does not support a label; do not guess or manually repair it.
- Run deterministic schema, range, geometry, timestamp, integrity and consistency checks; preserve failed records and reasons rather than manually correcting them.
- Independent physical ground truth, when required, must come from a separately measured and traceable sensor/reference process; it is not human annotation.

## 11. Approval gates

| Gate | Required evidence | Allowed status |
|---|---|---|
| R0 — Candidate | Source identified and asset ID assigned | DISCOVERED |
| R1 — Rights | Exact asset licence and explicit commercial/ML rights reviewed | PASS or HOLD/FAIL |
| R2 — Provenance & technology-origin scope | Media source/capture provenance reviewed without country-based exclusion; non-media technology origin/control reviewed against PUI89 restrictions | PASS or HOLD/FAIL |
| R3 — Acquisition | Explicit owner authorisation and permitted acquisition method | APPROVED_FOR_ACQUISITION |
| R4 — Integrity/privacy | Local file hash, metadata, privacy/consent and storage review | INTEGRITY_VERIFIED |
| R5 — Automatic ground truth | Deterministic/simulator/sensor source, generator/rule version, integrity checks and UNKNOWN handling | AUTO_GT_VERIFIED |
| R6 — Split | Group-wise split, duplicate/leakage checks and manifest version | SPLIT_ASSIGNED |
| R7 — Experiment | Reproducible dataset version, benchmark protocol and approved model | Experiment-specific approval |

No asset advances by implication. Rights/origin revocation returns affected assets and derivatives to HOLD/REVOKED and invalidates dependent dataset versions pending review.

## 12. Immediate operating sequence

1. Create candidate records from source leads without downloading files.
2. Review exact source rights and commercial ML permissions.
3. Review media provenance without country-based exclusion; separately screen non-media technology origin/control against PUI89 restrictions.
4. Obtain owner approval for acquisition scope and method.
5. Only then acquire permitted assets, hash originals and inspect metadata.
6. Implement topic-specific automatic-ground-truth generators and deterministic quality checks; do not create human-annotation workflows.
7. Assign leakage-aware groups and splits.
8. Publish a dataset manifest and evidence report before model experiments.

**Current evidence state:** This PR adds documentation and blank CSV templates only. It does not add real images/videos, claim licence clearance, establish a dataset, generate labels, compute asset hashes or conduct model benchmarks.

---
**PUI89 — Independent AI & Robotics Initiative**  
**Build the Core. Prove the Products. Scale Globally.**
