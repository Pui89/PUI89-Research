# PUI89 Global Real-World Media & Dataset Intake Register
**Created:** 2026-12-14  
**Branch:** pui89/max-speed-execution-20261214  
**Scope:** Six products, twelve Q1 topic archetypes, Shared AI Core  
**Policy:** Worldwide data geography is permitted, including China. China-origin/controlled hardware, cloud/hosted compute-storage, and AI models/weights/APIs remain excluded.

> This is a discovery and rights-screening register, not a download log. No item is marked downloaded, training-approved, or validated without file-level evidence.

## 1. Current source screening

| ID | Source / release | Authentic data and modalities | Candidate tasks | Rights / access evidence | Decision |
|---|---|---|---|---|---|
| DATA-001 | FPV Labs EgoAtlas first 1,000-hour release | Real skilled-work stereo video, images, calibrated stereo, IMU; 118 sites, 21 industries, 6 countries, including China | P03/P04, P05/P06, P07/P08; task relevance must be checked per subset | Dataset card states CC BY 4.0, commercial and research use allowed; workers recorded with consent; prohibits person identification, tracking, profiling, sensitive-attribute inference, and worker monitoring. Attribute and cite publisher/paper. Exact files, privacy scope, and access route still need per-file verification. | CONDITIONAL — highest-priority exact-file review; not downloaded |
| DATA-002 | FPV Labs EgoAtlas-100h | Real egocentric video, image/text and 6-DoF head pose; 109 sites, 21 industries, 6 countries | P03/P04, P07/P08 | Dataset card states CC BY 4.0 and commercial/research use allowed. Verify exact file list, upstream rights, privacy limits and hash. | CONDITIONAL — exact-file review; not downloaded |
| DATA-003 | Ego4D v2.x | Real first-person video, with subsets including audio, 3D, gaze and synchronized views; 9 countries | P03/P04, P07/P08; limited transfer to robot tasks only | Official access requires acceptance of dataset license agreement and access approval. Public access is not itself commercial training approval. Obtain and review current signed terms. | HOLD — contract/terms review; not downloaded |
| DATA-004 | Ego-Exo4D V2 | Real synchronized first/third-person video, audio, IMU, gaze, pose and expert commentary | P03/P04, P07/P08 | Separate official agreement/access process; confirm commercial model-development rights and restrictions in current agreement. | HOLD — contract/terms review; not downloaded |
| DATA-005 | nuScenes / nuImages / nuPlan | Real driving camera images/video clips, LiDAR, radar, IMU, GPS, maps and trajectories | P09/P10, P11/P12 (transferability must be justified) | Official site states free use is non-commercial and commercial licensing requires contacting Motional. | REJECT for PUI89 commercial training under currently published free terms; may reopen only with written commercial licence |
| DATA-006 | Waymo Open Dataset | Real camera and LiDAR data, motion trajectories and maps | P09/P10; selected road-user perception research | Official terms identify a non-commercial-use license and define derivative IP to include models/weights trained using the data. | REJECT for PUI89 commercial training under current public terms; do not download for training |
| DATA-007 | USDA ARS coconut/palm image records already in PUI89 candidate register (D1111-1, K5728-13) | Real coconut/palm photographs | P01/P02 | Agency-wide photo policy is not a substitute for checking each exact record, credit, exceptions and file terms. Confirm exact record metadata and rights. | HOLD — exact-file review; not downloaded |
| DATA-008 | USDA ARS RHEX field-test image record D4035-1 | Real field robotics image | P05/P06 (not quadruped-specific; only general terrain context) | Exact record rights and image suitability require review. Does not establish quadruped data coverage. | HOLD — exact-file review; not downloaded |

## 2. Product/topic coverage and acquisition priorities

| Product | Topics | Required real-world data targets | First search priority |
|---|---|---|---|
| Coconut Harvest AI | P01, P02 | Coconut/palm RGB images and videos, multi-view/temporal fruit observations, calibrated depth/stereo/3D geometry where available | Official agricultural research collections, botanical/agricultural institutions, licensed orchard operators, worldwide including China |
| AI HOME | P03, P04 | Real indoor RGB/RGB-D/thermal video, hazards, room geometry, human-aware navigation scenes; identity-free | EgoAtlas subsets, licensed indoor robotics datasets, public-sector safety datasets |
| PUI89 Sentinel | P05, P06 | Real quadruped robot camera/IMU/odometry, terrain, obstacle, slip, gait, recovery and synchronized force/torque data | Official robot research labs and non-China robot makers/research groups; exclude China hardware/model stack |
| AI NOMAD | P07, P08 | Real four-wheel mobile robot/suitcase video, RGB-D, wheel odometry, IMU, terrain interaction and failure observations | EgoAtlas for visual context; licensed mobile-robot datasets with matching wheel/sensor geometry |
| PUI89 AI Global SUV | P09, P10 | Real road video, multi-camera, LiDAR/radar, IMU/GPS, trajectories, adverse weather and rare hazards | Commercially licensable road datasets and direct rights-holder agreements; do not use non-commercial Waymo/nuScenes releases for commercial training |
| PUI89 AI Step-Through Scooter | P11, P12 | Real two-wheeler road/flood video, water-depth reference measurements, wheel/vehicle dynamics, action-conditioned trajectories | Commercially licensable motorcycle/scooter and flood datasets; instrumented non-China field studies under lawful permissions |

## 3. Mandatory per-file intake fields

Every asset or immutable subset must have:
- dataset_id, asset_id, exact source URL, publisher/rightsholder, release/version, retrieval timestamp
- capture_country (may be China), publisher_country, rightsholder/controller where known
- exact filename/path, byte size, SHA-256, media type, dimensions/frame rate/duration or sensor schema
- licence/contract URL and archived text/hash; explicit commercial AI training permission and permitted derivative/model use
- attribution obligations, share-alike/field-of-use restrictions, redistribution/retention restrictions
- privacy/consent/de-identification and sensitive-person/location review
- download route and infrastructure provider; do not use China-origin/controlled cloud, hosted compute/storage, or excluded technology
- separate flags: download_approved, test_use_approved, train_use_approved, redistribution_approved
- reviewer, decision date, rationale, evidence references, and unresolved questions

## 4. Fail-closed workflow

1. Discover exact dataset release and source page.
2. Inspect publisher's current data licence/contract and any supplemental terms.
3. Separate data geography and publisher from the infrastructure provider used to transfer/store it.
4. Reject non-commercial-only terms for PUI89 commercial training.
5. Hold unclear rights, privacy, provenance, or infrastructure origin/control.
6. Approve exact files/subsets only after rights and privacy review.
7. Download to permitted storage; record exact bytes and SHA-256; quarantine and scan.
8. Grant TEST and TRAIN permissions separately. Download permission does not imply training permission.
9. Generate labels only from deterministic rules, sensor measurements, geometry, physics or independently verifiable metadata. No human annotation; no pseudo-labels as ground truth; unsupported targets are UNKNOWN.
10. Train only after exact dataset/model/dependency preflight and explicit run authorization.

## 5. Evidence-backed initial findings

- EgoAtlas first release: dataset card reports 1,000 hours, 118 sites, 21 industries, 6 countries including China, calibrated stereo and IMU, CC BY 4.0, commercial/research use allowed, and consent/privacy constraints. This is the best immediate candidate for detailed subset review; it is not yet approved for PUI89 ingestion.
- EgoAtlas-100h: dataset card reports CC BY 4.0 and commercial/research use allowed; exact subset review still required.
- Ego4D: official site requires license agreement acceptance and access approval. Treat as HOLD until the actual current agreement is reviewed for commercial model development.
- nuScenes/nuImages/nuPlan: official site says free use is non-commercial; reject for commercial training unless separate commercial licence is obtained.
- Waymo Open Dataset: official license is explicitly non-commercial; reject for PUI89 commercial training under that public agreement.

## 6. Source links

- EgoAtlas: https://huggingface.co/datasets/fpvlabs/ego-atlas
- EgoAtlas-100h: https://huggingface.co/datasets/fpvlabs/ego-atlas-100
- Ego4D access and terms: https://ego4d-data.org/docs/
- Ego-Exo4D source repository/access: https://github.com/facebookresearch/Ego4d
- nuScenes official site and licence: https://www.nuscenes.org/
- nuScenes data format/licensing: https://www.nuscenes.org/data-format
- Waymo Open Dataset terms: https://waymo.com/open/terms/
- Waymo Open Dataset contents: https://waymo.com/open/about/

## 7. Live acquisition scoreboard (this register only)

| State | Count |
|---|---:|
| Discovered candidates | 8 |
| Conditional exact-file review | 2 |
| HOLD pending contract / exact-file review | 4 |
| Rejected for commercial training under public terms | 2 |
| Downloaded with verified hash | 0 |
| Quarantined | 0 |
| Test-use approved | 0 |
| Train-use approved | 0 |
| Training runs / verified checkpoints / runtime tests / validations | 0 |

Counts refer only to this initial shortlist, not the entire worldwide data universe. Expand discovery in parallel for all twelve topics; do not infer that every topic is covered by a candidate merely because it is listed in the table.
