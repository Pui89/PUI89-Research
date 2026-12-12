# PUI89 Global Perception Data Expansion — Wave 73
**Date:** 2026-12-12  
**Scope:** Six products × 12 Q1 workstreams; RGB, video, RGB-D, depth, LiDAR, IMU, proprioception, GNSS, temporal and vehicle-state perception.  
**Status:** DISCOVERY SCREENED · NO NEW FILES DOWNLOADED

## Mandatory admission policy
- Commercial-use rights must be explicit for the exact file/subset and intended use.
- Exclude all China-origin media, China-origin or China-controlled owners/rights holders, China-origin or China-controlled model/weight/code/hardware/sensors, and China-based processing. Unknown origin/control is HOLD.
- No paid API, subscription, cloud GPU, paid storage, purchase, Kaggle, scraping, access-control bypass or unapproved external outreach.
- Metadata discovery is not download permission. Download permission is not annotation, test, training or publication permission.
- Raw binaries remain outside Git. Quarantine is immutable and fail-closed; never auto-extract an archive before archive safety checks.
- A source's paper, code licence or dataset catalogue page does not automatically license the underlying media.

## New candidate sweep

| Candidate | Relevant workstreams | Publicly reported content | Rights/access screen | Decision |
|---|---|---|---|---|
| GrandTour (ANYmal legged robotics) | P05, P06, P07, P08; possible RGB-D/SLAM support for P04 | 150k images, 40k LiDAR point clouds, 3 LiDAR, 10 cameras, RGB-D/depth, 8 IMUs, proprioception and GNSS; 49+ environments | CC BY-SA 4.0 data; commercial use stated, but exact ShareAlike implications, per-file origin/control, privacy and downloadable file manifest need review | CONDITIONAL / HOLD |
| CROWD (City Road Observations With Dashcams) | P09, P10, P12 | 75,147 segment records, more than 26k hours reported, 238 countries; per-segment time/vehicle labels and derived detections/tracks | Dataset distributes video IDs/timestamps and derived CSVs, not the underlying YouTube videos. Underlying videos do not become licensed for PUI89 training by the metadata licence. Filter any China-origin segments out | METADATA-ONLY; NOT RAW-VIDEO TRAINING |
| RGB-D Object-Centric Robotic Scene Understanding (Zenodo 22902240) | P02, P03, P04 | 151 RGB-D observations with marker-based geometric reference | Exact dataset licence, per-file origin/control, privacy and commercial AI training permission not established in the inspected record | HOLD |
| RawRipe fruit maturity images | P01 | 1,630 labelled fruit images; coconut raw/ripe subset reported; CC BY 4.0 stated by project materials | Original data is pointed to IEEE Xplore; GitHub repository contains structure/conversion material, not the original media. Exact file access, provenance, country of capture and commercial AI training rights remain to be verified | HOLD |
| TAIL terrain-aware multimodal SLAM | P05, P07, P08 | LiDAR, stereo, ground-facing RGB-D, IMU, RTK-GPS and wheeled/quadruped data | Exact licence, origin/control and commercial reuse not established in the inspected project page | HOLD |
| Kled consumer dashcam video | P09, P10, P12 | 1.2M+ clips, 100+ countries, MP4/MOV, raw unlabelled video; commercial training licence claimed | Access is via sample request/provider delivery, not a verified free public download. PUI89 cannot assume a no-cost licence or initiate outreach | HOLD — ZERO-COST ACCESS NOT VERIFIED |
| DIML RGB-D | P03, P04, P07 | Raw RGB and depth, indoor/outdoor, 2,000 train/test images per setting reported | Publisher terms expressly prohibit commercial use | REJECT |
| ScanNet | P03, P04, P07 | RGB-D sequences, camera poses, 3D reconstructions and instance segmentation | Access requires signed terms; inspected page does not establish PUI89 commercial AI-training rights | HOLD |
| DIODE depth | P03, P04, P07 | High-resolution indoor/outdoor RGB with dense depth | Commercial-use and file-level rights not established in inspected source | HOLD |
| Realsee3D | P03, P04 | 1,000 real + 9,000 synthetic indoor RGB-D scenes, depth and segmentation | Academic/research access under Data Usage Agreement; commercial use requires separate licensing | REJECT for current zero-cost commercial route |
| STURM-FloodDepth | P11; limited P09/P10 context | Urban flood-depth image pipeline and related code | Repository licence is CC BY-NC-SA 4.0 | REJECT |
| InOutDoorPeople RGB-D | P03, P04 | 8,305 annotated RGB-D frames from a mobile robot | Publisher terms state research-only and prohibit commercial use | REJECT |

## Mapping to all 12 workstreams
- P01 coconut maturity: orchard/fruit RGB images with four-stage expert labels; current generic ripe/raw fruit data is transfer-only, not a substitute for coconut-specific four-stage labels.
- P02 fruit detection and 3D localisation: orchard RGB-D, calibration, metric depth and fruit-instance geometry; tabletop RGB-D is only a geometric smoke candidate, not orchard evidence.
- P03 identity-free indoor hazard perception: indoor RGB-D with hazard labels; exclude face/identity data and non-commercial datasets.
- P04 indoor traversability and safe-hold: RGB-D/pose/occupancy and robot navigation sequences; separate real and simulated evidence.
- P05 terrain/slip perception: quadruped RGB-D/LiDAR/IMU and labelled terrain/contact/slip data.
- P06 stability event prediction: synchronised IMU, joint/contact/proprioception sequences and event labels.
- P07 suitcase traversability: indoor/outdoor RGB-D/LiDAR free-space and clearance data; do not infer suitcase mobility validation from another robot.
- P08 wheel-terrain failure prediction: wheel odometry, IMU, motor telemetry and terrain context with time alignment.
- P09 road-hazard world model: licensed continuous road video, camera metadata, weather and vehicle state; exclude videos whose rights are not directly cleared.
- P10 evidence-conditioned risk: independently verified evidence bundles, source reliability and counter-evidence; requires human-adjudicated evaluation labels.
- P11 flood/water-depth estimation: road imagery paired with calibrated water-depth references and safe/unsafe labels.
- P12 two-wheeler future-state prediction: motorcycle/scooter video plus synchronised rider/vehicle state, action context, road/weather and future-state labels.

## Execution status
| Stage | Status |
|---|---|
| Global candidate discovery | IMPLEMENTED / Wave 73 candidates screened |
| Offline binary quarantine utility | IMPLEMENTED in related Draft PR #90; local-only, NOT DEPLOYED |
| Focused quarantine unit tests in PR #90 | 11/11 PASS in isolated cloud test run |
| P01–P12 synthetic numeric smoke | 12/12 routes PASS; 4 test methods PASS |
| Full repository / six-product test suites | NOT YET RUN |
| Exact file inventory for new candidates | NOT YET VERIFIED |
| Non-China origin/control by exact file | NOT YET VERIFIED |
| Commercial AI training rights by exact file/subset | NOT YET VERIFIED |
| New binary downloads | 0 |
| New quarantined files / verified SHA-256 | 0 |
| New human annotations | 0 |
| New real-data training/evaluation | 0 |
| Physical product validation | NOT RUN |

## Next gates
1. Pin exact downloadable file URLs and versions for candidates with a plausible zero-cost path.
2. Verify exact file country of capture, rights-holder beneficial ownership/control, hosting and processing locations; reject China-linked or unknown-origin items.
3. Verify explicit commercial ML training, derivative/annotation, evaluation and publication rights for each file/subset.
4. Acquire only the smallest approved file subset to quarantine; verify publisher checksum where available and calculate SHA-256.
5. Inspect media, privacy and corruption; obtain human annotation QA; create group-disjoint splits.
6. Run task-specific CPU baselines only where an approved task adapter and approved manifest exist.

**No source in this wave is declared TRAIN-READY. No raw media has been downloaded by this change.**
