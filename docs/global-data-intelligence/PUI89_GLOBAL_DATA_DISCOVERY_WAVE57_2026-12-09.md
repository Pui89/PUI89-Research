# PUI89 Global Data Discovery — Wave 57
Date: 2026-12-09
Status: DOCUMENTED / SCREENING ONLY — NOT DOWNLOADED, NOT TRAINED

## Scope
Expand lawful, commercial-use data discovery across all six PUI89 products and 12 research workstreams. This wave prioritizes real agricultural robotics, orchard RGB-D, off-road/legged robotics, and two-wheeler traffic prediction.

## Governance gates
1. Data provenance: exact dataset version, origin, capture context, platform, contributor and chain of custody.
2. Rights: exact dataset/archive/file licence must permit commercial ML training, modification, evaluation and intended model distribution. Paper/code licences do not automatically license data.
3. Technology independence: China-origin data may be considered, but exclude China-origin/China-controlled models, weights, hardware, sensors, SDKs, cloud, compute and required dependencies.
4. Privacy/safety: inspect people, faces, plates, location traces, consent and sensitive scenes; quarantine or reject as appropriate.
5. Integrity: archive manifest, byte size, SHA-256, file types, duplicate checks, schema, annotation consistency and malware/path traversal checks.
6. Training gate: public availability or conditional rights is not training approval. No training until Gate B and explicit Founder approval.

## Candidate decisions

| ID | Dataset | Relevant workstreams | Evidence / scale | Rights and decision | Next action |
|---|---|---|---|---|---|
| W57-001 | CropDriveSD v1.1 | P01/P02 transfer; P05/P06; Shared Core | Real under-canopy corn robot; 4.93 h, 9 runs, 2 RGB-D cameras, LiDAR, IMU, RTK-GPS, encoders and control commands; 167 GB | CC BY 4.0 reported by dataset card. CONDITIONAL PASS for metadata/selective preflight; not coconut ground truth | Inspect exact repo files, version, checksums, privacy treatment, sample one run's manifest and byte estimate. No full 167 GB pull |
| W57-002 | CitrusFarm | P01/P02 transfer; P05/P06; P09/P10; Shared Core | 7 sequences, 3 citrus fields, 1.7 h, 7.5 km, 9 modalities: stereo RGB, depth, mono, NIR, thermal, odometry, LiDAR, IMU, GPS-RTK; 1.3 TB | CC BY-SA 4.0 listed by AWS Open Data. CONDITIONAL; assess ShareAlike obligations and selective sequence/modality download | Use official selective downloader configuration; metadata/listing first; estimate one sequence and 2-3 modalities |
| W57-003 | Orange Fruit and Peduncle RGB-D v2 | P01/P02 transfer; Shared Core | Zenodo record lists 299.3 MB total, annotated RGB-D orchard images, fruit measurements and harvesting outcomes; multiple archives | CC BY-SA 4.0 explicitly listed on record. CONDITIONAL; review individual files, annotation schema and ShareAlike | Inspect README/checksums and select annotated images + matching depth/metadata; no model weights unless separately approved |
| W57-004 | GOOSE off-road dataset | P05/P06; P09/P10; P07/P08 transfer; Shared Core | Annotated point clouds, RGB/NIR segmentation, localization; later release includes excavator and legged-robot platform data | CC BY-SA reported by official project. CONDITIONAL; release/platform-level provenance and exact terms must be pinned | Identify legged-robot subset and one small annotated sequence; inspect metadata and archive sizes |
| W57-005 | MotoVerse | P11/P12; P09/P10 transfer; Shared Core | 949 maneuver clips; trajectories for >31,000 road agents including >16,000 two-wheelers | Dataset licence not established by official project page reviewed. HOLD — public access/code MIT does not establish dataset rights | Locate dataset terms/notice and file-level download terms; do not download/train until explicit commercial permission |
| W57-006 | RawRipe | P01 transfer only; Shared Core | Repository describes 1,630 real RGB images, 10 fruit types × raw/ripe, including 72 raw and 78 ripe coconut images; COCO-compatible image-level labels | Repository README states CC BY 4.0, but repository also says original dataset is available through IEEE and repository hosts structure/conversion scripts. HOLD pending original image archive provenance and rights | Inspect LICENSE, repository assets and original paper/archive; confirm actual image binaries are included and covered |
| W57-007 | QCAT quadruped contact/terrain data | P05/P06 | Candidate surfaced in prior discovery; exact authoritative record, file manifest, sample count and licence not independently verified in this wave | HOLD — insufficient source verification | Re-search authoritative CSIRO record and verify exact dataset version and licence before adding intake |

## Product × topic coverage
- Coconut Harvest AI: P01 maturity/fruit perception; P02 instance detection, geometry and cut-target localization. W57-001/002/003/006 are transfer candidates only; none supplies the required four-class coconut bunch ground truth or validated cut point.
- AI HOME: P03 privacy-preserving indoor hazard perception; P04 human-aware navigation/safe-hold. No new directly matched indoor dataset passed this wave.
- PUI89 Sentinel: P05 terrain/obstacle/slip perception; P06 balance and recovery. W57-001/002/004 are cross-domain transfer sources; W57-004's legged subset is the priority.
- AI NOMAD: P07 free-space/traversability; P08 wheel-terrain interaction/mobility failure. No new directly matched compact suitcase-robot dataset passed this wave.
- PUI89 AI Global SUV: P09 multimodal temporal road-hazard world model; P10 ECHO-Safe evidence-conditioned self-challenging intelligence. W57-002/004/005 are transfer candidates; not automotive homologation data.
- PUI89 AI Step-Through Scooter: P11 flood-hazard/depth and rider risk; P12 action-conditioned two-wheeler world models. W57-005 is highly relevant but HOLD on data rights.

## Intake execution order
1. W57-003: smallest and clearly versioned candidate; metadata/checksum/annotation inspection first.
2. W57-006: repository-only audit; do not assume raw data hosted.
3. W57-004: identify the legged platform subset and smallest annotated sample.
4. W57-002: metadata-only selective sequence plan; avoid 1.3 TB bulk transfer.
5. W57-001: metadata-only one-run plan; avoid 167 GB bulk transfer.
6. W57-005: rights investigation only until dataset licence is explicit.
7. W57-007: source verification only.

## Execution ledger
- Source discovery and initial rights triage: DOCUMENTED.
- GitHub branch and review artifacts: IMPLEMENTED when commit results are recorded.
- Dataset binaries downloaded: 0 in this wave.
- Quarantine scans: NOT YET VERIFIED / not run.
- Training, test, validation, evaluation: NOT RUN.
- No GitHub Actions, paid services, cloud GPU, purchases, merges or deployments used.
