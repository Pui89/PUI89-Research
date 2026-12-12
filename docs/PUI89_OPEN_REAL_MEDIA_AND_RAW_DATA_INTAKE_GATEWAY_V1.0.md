# PUI89 Open Intake Gateway — Real Media & Raw Data (v1.0)

Status: IMPLEMENTED AS AN INTAKE SPECIFICATION + METADATA SUBMISSION ROUTE. NOT YET A BINARY UPLOAD SERVICE.
Date: 2026-12-12
Scope: all six PUI89 products and research workstreams P01–P12.

## 1. Purpose

Open discovery and submission for:
- real photographs and image sequences;
- real video, dashcam, action-camera and robot-camera footage;
- raw sensor and machine data (RGB, depth, thermal, LiDAR, IMU, force/torque, odometry, GNSS where lawful, CAN/OBD where lawful, actuator and telemetry logs);
- annotations, calibration files, data dictionaries, capture protocols and provenance records.

The gateway accepts leads from any country except China-origin or China-controlled sources. No source is approved merely because it is free, publicly visible, hosted on a known platform, or described as an open dataset.

## 2. Product and topic routing (P01–P12)

| Product | Topic | Intake targets |
|---|---|---|
| Coconut Harvest AI | P01 maturity / bunch-state perception | Real coconut bunch photos/video, four maturity classes (Light Green, Dark Green, Yellow, Brown), orchard lighting, occlusion, weather, expert labels |
| Coconut Harvest AI | P02 bunch localization | RGB/stereo/depth, camera calibration, bunch/fruit masks or boxes, boom/arm viewpoints, distance and pose ground truth |
| AI HOME | P03 identity-free hazard perception | Common-area real images/video, spills, smoke, clutter, obstacles, kitchen hazards; no face recognition |
| AI HOME | P04 indoor navigation state | RGB/depth/thermal where lawful, occupancy, maps, odometry, safe navigation events; exclude private spaces and unnecessary personal data |
| PUI89 Sentinel | P05 terrain classification | Real quadruped/rover RGB, depth, thermal, LiDAR, IMU and terrain labels (grass, gravel, mud, sand, concrete, etc.) |
| PUI89 Sentinel | P06 stability / recovery events | Synchronized IMU, joint/foot force, contact, pose, slip, fall/recovery and terrain sequences |
| AI NOMAD | P07 traversability | Real suitcase/wheeled-robot camera video, depth, wheel odometry, curb/ramp/gap/surface labels, indoor/outdoor transitions |
| AI NOMAD | P08 wheel/terrain failure | Wheel current/encoder, IMU, motor temperature where available, slip, stall, obstacle and recovery logs |
| PUI89 AI Global SUV | P09 temporal road hazard | Real multi-camera road video, weather/lighting, road surface, water, obstacle and time-aligned vehicle/sensor data |
| PUI89 AI Global SUV | P10 evidence-conditioned risk | Real road/vehicle evidence, sensor context and expert risk labels; advisory only, no enforcement or identity tracking |
| PUI89 AI Step-Through Scooter | P11 flood-depth estimation | Real scooter-mounted/roadside video, measured water depth, wheel reference, road profile, flow and capture conditions |
| PUI89 AI Step-Through Scooter | P12 action-conditioned future state | Real synchronized video, IMU, wheel speed, brake/throttle state, vehicle dynamics and outcome labels |

Each asset may be routed to multiple topics only when the rights, provenance, privacy and technical scope support each use. Never infer labels or ground truth from filenames alone.

## 3. Intake routes

A. Public metadata submission: use the GitHub Issue form at `.github/ISSUE_TEMPLATE/real_media_intake.yml`. Submit one source/dataset per issue and include a stable source URL, asset type, creator/owner, capture country, license URL and intended PUI89 topic(s).

B. Existing public catalogues: register metadata and canonical source links only. Do not mirror, scrape, bulk-download or copy assets until access terms and storage permission are checked.

C. Direct contributor / institution / manufacturer: accept a no-fee offer or controlled-access proposal with written authority, item-level license, intended commercial AI training rights, privacy statement, origin/control declaration, file manifest and checksum list. No fee or purchase commitment.

D. Raw data handoff: prefer an owner-controlled download endpoint or approved no-cost repository. Before transfer, confirm file-level permission, allowed recipient, retention, access controls and whether redistribution is prohibited. Large binaries must not be committed to Git. Store only metadata, manifests, hashes and review records in this repository unless a separately approved storage location exists.

E. User-originated field capture: accept only when the submitting party confirms authority to provide the files, capture consent/notice where required, and commercial AI/ML training rights. Keep personal, private and sensitive content out unless specifically justified and cleared.

## 4. Mandatory submission fields

Required to register a candidate:
- source/dataset title and canonical URL;
- asset type: REAL_IMAGE, REAL_VIDEO, REAL_SENSOR, REAL_MULTIMODAL, ANNOTATION, or SIMULATION;
- proposed product and P01–P12 topic;
- creator, publisher, rights holder and uploader identity/authority;
- capture country and capture context (not merely hosting country);
- source origin, beneficial ownership/control, processing/hosting country;
- exact license/contract URL and version/date;
- explicit evidence for commercial AI/ML training, adaptation, evaluation and intended product deployment;
- privacy/consent/de-identification status;
- file manifest, formats, sizes, dimensions/rates, time synchronization and checksums where available;
- access, storage, retention and redistribution constraints.

Unknown is a valid answer and must be marked UNKNOWN; never fill gaps by guessing.

## 5. Gate sequence and statuses

G0 DISCOVERED: source lead found.
G1 METADATA-ONLY: metadata may be recorded, but no asset copied.
G2 ACCESS-CLEARED: lawful access and storage permission evidenced.
G3 RIGHTS-CLEARED: exact assets permit commercial AI/ML training and relevant adaptation/evaluation/product use.
G4 ORIGIN-CLEARED: non-China origin and non-China control verified.
G5 PRIVACY-CLEARED: consent, lawful basis, minimization and de-identification reviewed.
G6 QUALITY-CLEARED: authenticity, capture context, manifest, hashes, schema and quality checked.
G7 APPROVED-FOR-ANNOTATION: annotation scope and instructions approved.
G8 APPROVED-FOR-TRAINING: split, leakage controls, model, compute and experiment plan approved.
G9 TRAINED / TESTED / VALIDATED: use only after each activity is actually performed and documented.

Use PASS, CONDITIONAL, HOLD or REJECT for the decision:
- PASS: evidence supports the specific gate.
- CONDITIONAL: obligations or checks remain; do not train.
- HOLD: evidence is missing or ambiguous; do not download/copy unless access itself is cleared.
- REJECT: prohibited or incompatible, including non-commercial-only terms without separate permission, explicit AI-training prohibition, China origin/control, unlawful access or unmitigable privacy risk.

Free access is not a license. A research-only license is not commercial permission. A license permitting commercial use may still restrict derivatives, database extraction, redistribution or model use. Escalate ambiguity; do not assume.

## 6. Quarantine and handling

- Level A: metadata-only discovery.
- Level B: lawful quarantine and non-ML file QA only after access/storage clearance (manifest, file count, format, dimensions, duration, hashes, duplicate detection, malware screening and permitted schema inspection).
- Level C: annotation, preprocessing, embeddings, training, fine-tuning and evaluation only after all relevant gates and Founder approval.
- Do not perform ML inference, embeddings, annotation or training on HOLD/CONDITIONAL assets.
- Separate REAL_CAPTURE from SIMULATED_RENDER and SYNTHETIC_GENERATED in every manifest and report.
- Do not place raw personal data, credentials, restricted files or large binaries in public GitHub issues/repository.
- No scraping, paywall bypass, access-control circumvention or unauthorized mirroring.

## 7. Fast-lane prioritization

Prioritize in parallel:
1. explicit CC0/public-domain or permissive commercial-training grants with verified scope;
2. government, university, lab and manufacturer datasets with item-level commercial AI-training terms;
3. direct no-fee contributor agreements;
4. real-world capture collections with machine-readable manifests and checksums;
5. sensor datasets that close measurable P01–P12 coverage gaps.

Score each candidate by rights certainty, origin certainty, real-world authenticity, topic fit, sensor diversity, label quality, coverage diversity, file accessibility and zero-cost feasibility. Rights, origin, privacy and lawful access are hard gates, not weighted scores.

## 8. Current operating constraints

- Worldwide search, excluding China-origin and China-controlled sources.
- Commercial-use-only; no paid data, subscriptions, paid APIs, paid cloud or paid GPU.
- No Kaggle.
- No unapproved GitHub Actions.
- No main-branch edits, merges or deployments without Founder approval.
- This repository stores intake metadata and code, not raw dataset binaries.
- Synthetic smoke tests never count as real-data intake, training or validation.

## 9. Current truthful baseline

At implementation time, the previously reported baseline remains:
- new real binary assets acquired through this gateway: 0;
- new real assets with verified hashes: 0;
- new real assets approved for training: 0;
- real-data training runs: 0.
Existing candidates in the Wave 01–07 register retain their individual statuses; this gateway does not upgrade any candidate's rights status.

## 10. Next implementation layer

This specification and issue form provide an open, auditable metadata submission path. A secure binary upload/quarantine service is NOT deployed. Before enabling one, select an approved no-cost storage location, define access controls/retention, malware scanning, uploader authentication, file-size limits, privacy controls and deletion procedures. Do not represent GitHub Issues as a secure raw-data repository.
