# PUI89 Wave 58 — Real-World Data Coverage Expansion and Evidence-Gated Intake
Date: 2026-12-09
Status: DOCUMENTED / IMPLEMENTED AS A RESEARCH REGISTER; NOT YET VERIFIED BY DOWNLOAD OR EXECUTION

## Objective
Expand real-world images, video, RGB-D, LiDAR, radar, IMU, proprioception, odometry, control and physical-measurement discovery for the six PUI89 products and twelve research topics. The target is evidence-complete coverage, not a high count of links.

## Operating gates
1. Data origin and technology dependency are separate decisions. China-origin data may be considered if the exact dataset licence, consent, provenance, privacy and integrity gates pass. China-origin or China-controlled models, weights, hardware, sensors, SDKs, cloud/compute and platform dependencies remain excluded.
2. Commercial use must be expressly supported by the dataset-level licence or a written commercial grant. A paper's open-access licence does not automatically license its dataset or media.
3. Record exact version, source owner, capture geography/date, sensor modalities, annotation provenance, raw/derived status, checksum, privacy treatment, download route, size and redistribution/model-training restrictions.
4. Keep real, synthetic, simulated, rendered and generated samples in separate partitions and report metrics separately.
5. No dataset enters training until Gate A (source and rights) and Gate B (technical, privacy, integrity and task-fit) pass and Founder approval is recorded.
6. No bulk download, paid service, cloud GPU, purchase, GitHub Actions, merge, deployment or main-branch change is authorised by this wave.

## Newly surfaced candidates and current disposition

| ID | Source | Relevant topics | Evidence and modalities | Rights / decision | Next safe action |
|---|---|---|---|---|---|
| W58-001 | CMHT Autonomous Dataset (McMaster / FRDR) | P09-P10; limited transfer to P11 | Published data article reports >9,000 frames, synchronized RGB and infrared cameras, Velodyne LiDAR, mmWave radar, GPS/IMU, 10–20 Hz, raw ROS2 bags and 3D tracklets; includes night and poor-weather scenes. | CONDITIONAL / HOLD intake: article is open access but exact dataset licence, repository terms and raw-file access must be confirmed. | Resolve canonical FRDR record, licence text, file inventory, consent/privacy notes and checksum availability. |
| W58-002 | CEAR quadruped dataset | P05-P06; P03-P04 and P07-P08 transfer | Real agile quadruped recordings in 31 environments; event camera, RGB-D, IMU, LiDAR, joint encoders and 6-DoF poses; calibration and synchronization parameters. | HOLD: dataset-specific commercial licence not yet verified. | Inspect official release for exact data licence, file inventory, release version, platform dependencies and privacy conditions. |
| W58-003 | Kled Consumer Dashcam Video | P09-P10; potential P11-P12 long-tail road transfer | Vendor advertises 1.2M+ raw clips, MP4/MOV, 720p–4K, 100+ countries, owner-contributed recordings and no sensor labels; claims non-exclusive commercial training rights and contributor opt-in. | CONDITIONAL / HOLD pending contract: vendor claims are not a substitute for executed rights and file-level provenance. | Request sample manifest, jurisdiction/source breakdown, opt-in evidence, licence grant, retention/deletion terms, privacy/plate handling and permitted redistribution/model use. No purchase or contact initiated. |
| W58-004 | AGT-CV aerial-ground team dataset | P05-P06; P01-P02 and P07-P08 transfer | 13,326 synchronized frames across four unstructured environments; ground robot LiDAR/stereo/IMU/GPS plus UAV RGB/thermal/GPS; teleoperation logs and manual labels. | HOLD: exact dataset licence and component rights not yet verified; UAV/hardware references are metadata only, not approved PUI89 dependencies. | Verify official release licence, data/archive version, annotations and any third-party components. |
| W58-005 | Realsee3D | P03-P04; P07-P08 | Real indoor multi-view RGB-D, poses, 3D reconstruction and calibration; Phase II includes predicted segmentation, not necessarily human ground truth. | REJECT for commercial training under current public terms: research-only access; commercial use requires separate licence. | Reconsider only with a written commercial grant. |
| W58-006 | OVR OverMaps_213k | Shared geometry / P03-P04, P07-P10 transfer | Vendor describes 213k scenes / 106M images with poses, 3DGS, COLMAP, depth and annotations; full dataset is under commercial licence. | CONDITIONAL / HOLD: commercial terms, sample access, provenance, modality-level availability and costs must be reviewed; no purchase authorized. | Seek exact commercial terms and a no-cost sample/manifest route before any decision. Do not use the research-only OverMaps_1k subset for commercial training. |

## Previously identified candidates retained in the coverage register
- Orange Fruit and Peduncle RGB-D v2: real orchard RGB-D, fruit/peduncle annotations, measurements and harvest outcomes; CC BY-SA 4.0 reported on the official Zenodo record. Transfer-only for coconut P01-P02; inspect paired image/depth file relationships and attribution/ShareAlike obligations. Exclude bundled model weights from PUI89 technology dependencies.
- Zenseact Open Dataset (ZOD): 100k curated images plus sequences/drives with camera, LiDAR, radar and vehicle sensor context; CC BY-SA 4.0. Conditional for P09-P10, subject to version pinning and ShareAlike review.
- FZI-AURA: 2,473 scenes, 13.70 hours, eight cameras, up to twelve LiDARs, up to three radars, 4.11M 3D boxes and 30B segmented LiDAR points; CC BY-SA 4.0. Conditional for P09-P10 and Shared Core, with exact subset and licence obligations pinned.
- GrandTour / ANYmal D: 49+ environments, 150k images, 40k LiDAR clouds, multiple cameras/depth/IMUs/proprioception and high-quality calibration; CC BY-SA 4.0. Conditional for P05-P06 and transfer-only for indoor/mobile navigation.
- TartanGround: simulated environments and trajectories; CC BY 4.0 dataset / MIT toolkit reported in prior screening. Simulation-only and never pooled with real-world training/evaluation evidence.
- THUD++: mixed real/synthetic dynamic indoor RGB-D, >90k frames, >20M object annotations and >6k pedestrian trajectories. HOLD pending explicit dataset licence, platform provenance, privacy and real/synthetic partition metadata.
- Audi A2D2: real driving data with six cameras, five LiDAR units, annotated frames and sequential LiDAR-depth; CC BY-ND 4.0. HOLD pending legal interpretation for ML training, preprocessing, derivatives and model distribution.
- CropDriveSD: real agricultural rover data with RGB-D, LiDAR, IMU, RTK-GPS and controls; CC BY 4.0 reported. CONDITIONAL; metadata-first and one-run preflight only; not direct coconut maturity ground truth.
- CitrusFarm: real citrus field multimodal data (stereo RGB, depth, NIR, thermal, LiDAR, IMU, GPS-RTK, odometry); CC BY-SA 4.0 reported. CONDITIONAL; official AWS route only; do not use China-controlled mirrors.
- GOOSE: off-road real robot RGB/NIR, point clouds and localization; CC BY-SA 4.0 reported. CONDITIONAL after release/platform provenance pinning.
- Baby Broccoli RGB-Depth v3: real paired RGB and 16-bit depth; CC BY 4.0 reported. Transfer-only pipeline pilot, not coconut ground truth.
- Orange Fruit and Peduncle RGB-D v2: see above; do not treat citrus as coconut labels.
- MotoVerse, RawRipe and QCAT remain HOLD for unresolved licence, asset provenance or authoritative release verification.

## Six-product / twelve-topic coverage status

| Product | Topics | Current real-data evidence | Critical missing evidence |
|---|---|---|---|
| Coconut Harvest AI | P01-P02 | Orange RGB-D and citrus/orchard datasets are transfer sources only; CropDriveSD offers field-robot context. | Large, diverse coconut orchard RGB/video with four maturity labels (light green, dark green, yellow, brown), bunch instances, peduncle/cut point, depth/3D pose, height/range, occlusion, wind/light variation and expert-reviewed ground truth. |
| AI HOME | P03-P04 | THUD++ and GrandTour provide partial indoor RGB-D/mobile robot context; CEAR offers sensor-transfer possibilities. | Commercially cleared real domestic/common-area sequences with dynamic people/pets/objects, privacy-safe labels, hazards, free-space/traversability, near-miss and safe-hold outcomes; separate non-private areas from private spaces. |
| PUI89 Sentinel | P05-P06 | GrandTour and CEAR offer real quadruped multimodal sensing; AGT-CV offers unstructured terrain and synchronized aerial/ground views pending rights. | PUI89-relevant quadruped terrain-contact, foot slip, body attitude, falls, recovery attempts, force/joint/IMU synchronized to video and independently measured terrain ground truth. |
| AI NOMAD | P07-P08 | GrandTour, CEAR and indoor RGB-D sources offer transfer for navigation and geometry. | Compact four-wheel suitcase-scale robot recordings: wheel odometry, motor current/torque, IMU, RGB-D, curb/threshold/ramp/gap interactions, tip risk, wheel slip, payload and center-of-mass variations. |
| PUI89 AI Global SUV | P09-P10 | ZOD, FZI-AURA, A2D2, CMHT and potential commercial raw dashcam sources cover road scenes and sensor fusion to varying rights status. | Product-relevant synchronized camera/radar/LiDAR/vehicle-state data with hazard event timing, uncertainty/OOD labels, road friction, water depth, ground truth and clear commercial model-training rights. |
| PUI89 AI Step-Through Scooter | P11-P12 | Kled potential raw road video; A2D2/CMHT only transfer for traffic/sensor methods; MotoVerse remains HOLD. | Commercially cleared real two-wheeler recordings with rider/vehicle dynamics, wheel speed, IMU, braking/steering/throttle, road/water depth, traction, near-miss and intervention/advisory outcomes. |

## Trust and readiness standard
A source is not “PASS for training” until all applicable checks are recorded:
- Identity: canonical owner, stable URL/DOI, release/version and retrieval timestamp.
- Rights: exact dataset/file licence or signed grant; commercial training, adaptation, evaluation, model distribution and retention explicitly addressed.
- Provenance: capture geography/date, original recorder, device/sensor and chain of custody.
- Privacy: consent/legal basis, faces/plates/voices/locations, sensitive environments, redaction and deletion process.
- Technical: raw files, schema, units, calibration, synchronization, label ontology, missingness, corruption and checksum.
- Scientific: representative sampling, independent ground truth, annotation guide, inter-annotator quality, train/validation/test split integrity and leakage checks.
- Coverage: product/task relevance, operating domain, adverse conditions, edge cases and known limitations.
- Reproducibility: manifest, scripts, pinned versions, exact preprocessing, immutable source hashes and evaluation protocol.

## Intake policy and next actions
1. Prioritize no-cost metadata and file-manifest inspection for Orange RGB-D v2, CropDriveSD, CitrusFarm, GOOSE, GrandTour, ZOD and FZI-AURA.
2. Resolve licence and access before downloading CMHT, CEAR, THUD++ or any vendor dashcam source.
3. Start with small, representative quarantine subsets only after rights and access checks; record file-level SHA-256 and run the offline archive preflight tool. No archive extraction or execution during preflight.
4. Do not bulk-download multi-GB/TB corpora before a byte-level subset plan and Founder approval.
5. Commission targeted data collection only after defining missing ground-truth protocols; do not substitute generic internet images for measured product evidence.
6. Keep a per-topic gap register until all twelve topics meet the trust standard. A topic remains NOT READY when critical product-specific ground truth is absent.

## Execution truth
- This wave documents discovery and screening only.
- No new binary data was downloaded.
- No dataset archive was scanned by the Wave57A tool.
- No training, testing, validation or evaluation was run.
- No paid service, cloud GPU, purchase, GitHub Actions, merge or deployment was initiated.
- This report is not legal advice and is not a licence approval.


## Wave 58A — Focused gap discoveries (same review date)

| ID | Source | Relevant topics | Evidence and modalities | Rights / decision | Next safe action |
|---|---|---|---|---|---|
| W58-007 | QCAT DyRET quadruped terrain dataset (CSIRO DOI 10.25919/5f88b9c730442) | P05-P06 | Real quadruped recordings on six surfaces (concrete, grass, gravel, mulch, dirt, sand); four foot-end 3-axis force sensors plus IMU; 2,880 steps with multiple speeds/step lengths; collected in Brisbane in Nov 2019. | CONDITIONAL PASS for metadata/rights gate: CSIRO record explicitly lists CC BY 4.0 and free access. It is force/IMU time-series, not image/video data; task coverage is narrow. | Verify actual file inventory, units, missingness and checksums; preserve attribution. Use as a small terrain-contact/IMU pilot only after Gate B and Founder approval. |
| W58-008 | Indi2Go two-wheeler dataset | P11-P12; P09-P10 transfer | Real Indian mixed-traffic scooter recordings: ~9 hours, 69 rides, 1,080 scenes, 59,657 six-camera keyframes and ~1.43M images including sweeps; timestamped ego poses, GPS/IMU, camera calibration and recording-disjoint splits. Raw iPhone depth is not calibrated as metric ground truth for the external camera rig. | HOLD: paper/release record located, but exact dataset-level commercial licence not verified. | Verify official data release, licence, privacy/consent, annotation scope, file inventory and checksums. Do not infer permission from the paper. |
| W58-009 | NavWareSet socially compliant robot navigation | P03-P04; P07-P08 transfer | Real indoor human-robot interaction: >192 minutes, >172 minutes annotated trajectories, >1,000 human tracks, >600 robot tracks; LiDAR, RGB-D, video, odometry, positions and occupancy grids. | HOLD: exact dataset licence and component rights not yet verified. | Verify official download terms, consent/privacy, annotations, data version and file hashes. |
| W58-010 | RawRipe coconut subset | P01 transfer only | Repository reports 72 raw and 78 ripe coconut images among 1,630 fruit images, image-level labels only. The README says source images came from search engines/agricultural sources; repository CC BY 4.0 may cover its code/structure but does not establish rights to original image assets. | HOLD: original asset-level licence/provenance unresolved; two classes do not match PUI89's four-stage colour taxonomy. | Trace each original image to source and rights; exclude any untraceable image. Not suitable as four-stage or detection ground truth. |
| W58-011 | MOTOR two-wheeler rider behaviour dataset | P11-P12 | 106 GB; 1,629 sequences / 25+ hours / 16 riders (as previously screened); video/telemetry and rider behaviour. | REJECT for commercial training: current release states CC BY-NC 4.0. | Keep only as non-commercial literature reference; do not ingest into PUI89 training. |

### Wave 58A coverage correction
- QCAT upgrades from unresolved HOLD to CONDITIONAL PASS at the source-rights/metadata level only. It does not provide camera imagery or video, and it does not validate a full locomotion model by itself.
- Indi2Go is a particularly strong task match for scooter P11-P12 because it is recorded from a scooter in real mixed traffic with six calibrated views and timestamped motion. It remains HOLD until commercial rights and privacy are confirmed.
- NavWareSet is a strong real indoor social-navigation candidate, but it remains HOLD pending rights and privacy.
- RawRipe remains HOLD; the repository's licence must not be assumed to cover third-party image assets.
- MOTOR is explicitly non-commercial and is rejected for commercial PUI89 training.

