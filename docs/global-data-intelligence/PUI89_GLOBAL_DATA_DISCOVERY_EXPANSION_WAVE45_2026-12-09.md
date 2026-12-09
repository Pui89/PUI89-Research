# PUI89 Global Dataset Discovery Expansion — Wave 45

**Record date:** 9 December 2026  
**Status:** Documentation and candidate-source registry only — owner review required  
**Scope:** Six active products, twelve research workstreams, shared AI infrastructure  
**Branch:** `docs/pui89-global-data-discovery-wave45`

## 1. Purpose

This wave converts the latest global discovery findings into a traceable candidate register. It expands discovery across robotics, physical AI, agriculture, road scenes, motorcycles, indoor environments, mapping and multimodal sensors.

This is not an acquisition or training authorisation. A dataset appearing here means only that it is a candidate worth investigating. It does not mean files have been downloaded, the licence has been independently verified, the origin/control chain has passed, or the data is approved for training.

## 2. Mandatory PUI89 gates

Every candidate remains **HOLD / DISCOVERED** until all applicable evidence is recorded:

1. Exact canonical publisher page and dataset version.
2. Rights holder and authority to license the actual images, videos, annotations and sensor records.
3. Exact licence text/version, including attribution, ShareAlike, no-derivatives, database rights, platform terms and any additional contract.
4. Explicit permission for commercial use and machine-learning training; separately record evaluation, modification, annotation, publication and redistribution.
5. Country of creation/capture, creator, owner, maintainer, controlling entity, supplier and relevant processing/hosting control. Reject China-origin or China-controlled sources under current PUI89 policy; unresolved provenance remains HOLD.
6. Privacy, consent, personal-data, property/site and safety restrictions.
7. Permitted acquisition method, storage location, file integrity, SHA-256, metadata and dataset version.
8. Product/task suitability, label quality, duplicate/leakage risks and known sampling bias.

A licence badge, public download, paper statement, search result or permissive code licence does not by itself establish rights to underlying media or commercial ML use. CC BY-SA and other ShareAlike licences require a separate obligations review; do not assume they are automatically compatible with every PUI89 distribution plan.

## 3. Candidate discovery priorities

### A. Cross-product robotics and physical AI

| Candidate | Discovery information | Potential PUI89 use | Initial disposition |
|---|---|---|---|
| DROID | Real robot manipulation trajectories with RGB/depth/stereo and action/state records; publisher-reported scale is about 76k trajectories and 350 hours | AI HOME, NOMAD, Shared AI Core; manipulation and action-conditioned perception | HOLD — verify exact version, media rights, commercial ML terms and provenance |
| NVIDIA PhysicalAI Autonomous Vehicles | Publisher describes a large multi-country, multi-city multimodal driving corpus with camera and selected LiDAR/radar modalities | SUV, Scooter, Sentinel environment perception, sensor fusion | HOLD — access/use is governed by dataset agreement; review terms and origin/control |
| ETH Zurich GrandTour / ANYmal | Multimodal quadruped field data with images, LiDAR, depth, IMU and positioning; publisher describes 49+ environments | Sentinel, NOMAD, 3D perception, localization and mapping | HOLD — CC BY-SA obligations and previously identified licence/source clarification must be resolved |
| Google DeepMind Open X-Embodiment | Aggregated robot datasets from multiple labs and embodiments | Shared AI Core, HOME, NOMAD | HOLD — top-level release terms do not replace per-component dataset checks |
| BridgeData V2 | Robot manipulation trajectories and language/task information | HOME, NOMAD, Shared AI Core | HOLD — reconcile published dataset version/count and verify underlying dataset terms |
| Dobb·E / Homes of New York | Real home environments, robot trajectories and RGB/depth observations | AI HOME, indoor navigation and assistance | HOLD — commercial ML licence not confirmed in this review |
| ANYmal Perceptive Locomotion / Parkour | Quadruped locomotion and terrain interaction research data | Sentinel balance, terrain and recovery research | HOLD — verify research/data licence and commercial-use permission |

### B. Agriculture and coconut-adjacent evidence

| Candidate | Discovery information | Potential PUI89 use | Initial disposition |
|---|---|---|---|
| RawRipe | Real fruit imagery; reported coconut subset is small and does not represent PUI89's four orchard maturity classes | Coconut image pipeline smoke tests and label taxonomy comparison | HOLD pending original-media rights review; insufficient alone for four-stage maturity training |
| DeepWeeds | 17,509 in-situ weed images reported by the dataset publisher | Coconut orchard context, vegetation and ground-scene perception | HOLD pending asset-level rights, provenance and task-fit review |
| BonnBeetClouds3D | Agricultural 3D point-cloud data from Germany | Sentinel/Coconut 3D geometry pipeline and point-cloud tooling | HOLD pending source/version and intended-use confirmation |
| WE3DS | RGB-D agricultural imagery | Coconut/Sentinel depth and 3D perception methods | HOLD pending source/version and rights review |
| PhenoBench | UAV crop imagery and plant/weed annotations | Agricultural segmentation and scene understanding | HOLD — ShareAlike and source-media terms require review |
| Sugar Beets 2016 (Bonn) | Large multimodal agricultural collection reported to include RGB-NIR, LiDAR and positioning data | Agricultural 3D/sensor-fusion methods | HOLD — large download, source rights, storage feasibility and ShareAlike review |
| Weed-AI | Collection/index of agricultural weed datasets | Orchard vegetation and agricultural perception discovery | HOLD — assess each constituent dataset separately |
| PlantExpertVQA | Plant-focused image/question-answer material reported in a dataset directory | Vision-language research and agricultural QA | HOLD — verify canonical publisher, image provenance and commercial ML rights |
| PlantDoc | Web-sourced plant disease imagery | Possible classification baseline only | HOLD / likely exclude unless each underlying image's rights and provenance can be established |

**Coconut-specific gap:** none of these candidates is established as a sufficient, rights-cleared dataset for PUI89's four orchard maturity labels (Young Green, Mature Green, Yellow, Brown), bunch-level localisation, canopy height and ground-based crane reachability. Do not relabel unrelated fruit maturity or stem-end laboratory images as orchard ground truth.

### C. Roads, vehicles and two-wheel safety

| Candidate | Discovery information | Potential PUI89 use | Initial disposition |
|---|---|---|---|
| BDRS2025 road-surface dataset | Reported real road images and supplementary videos covering potholes, cracks, speed breakers and signs | SUV and Scooter road-surface perception | HOLD — verify publisher, version, image/video rights and licence |
| Multi-Weather Pothole Detection | Road images across weather/light conditions | SUV/Scooter adverse-condition testing | HOLD — verify canonical source and commercial ML rights |
| Motorcycle Helmet Video Dataset (Mexico) | Reported 32 videos with helmet/no-helmet scenarios | Scooter rider-safety perception | HOLD — verify original publisher, releases, video rights and ML permission |
| Mendeley EdgeVision 2026 | Reported motorcycle traffic images and object boxes | Scooter detection baseline | HOLD — licence not established in the discovery record |
| Zenseact Open Dataset | Driving images/sequences from European road scenes | SUV road-scene perception and robustness | HOLD — ShareAlike obligations, access conditions and exact asset terms need review |
| Husky UAL LiDAR-inertial dataset | Reported LiDAR, stereo, IMU, wheel odometry and RTK GNSS sequences | Sentinel localization; mobile platform SLAM baseline | HOLD — verify dataset licence and non-China provenance |
| Malaga Urban Dataset | Urban stereo/LiDAR/GPS/IMU data | SUV/Sentinel localization and mapping | HOLD — verify exact dataset version and rights |
| RDD2022 | Multi-country road-damage images | SUV/Scooter road-surface benchmark | HOLD — provenance must be audited by contributing country/source; exclude any China-origin/control subset |
| nuScenes | Multimodal autonomous-driving benchmark | Technical comparison only | HOLD / do not train commercially unless a no-cost commercial licence is explicitly verified; no purchase is authorised |
| Waymo Open Dataset | Autonomous-driving benchmark | Technical comparison only | HOLD — non-commercial restrictions are incompatible unless exact commercial rights are independently granted |

### D. Indoor, synthetic and adjacent data

| Candidate | Discovery information | Potential PUI89 use | Initial disposition |
|---|---|---|---|
| InteriorNet | Large synthetic indoor imagery corpus | Synthetic-only pretraining or simulation comparison | HOLD — synthetic domain only; verify licence and keep separate from real-world evidence |
| Open Images / COCO | General image and annotation benchmarks | Generic pipeline smoke tests and baseline comparisons | HOLD — verify image-level terms and suitability; not product-domain validation |

## 4. Status semantics

- **DISCOVERED:** source lead identified; no use permission implied.
- **HOLD:** exact licence, commercial ML permission, origin/control, privacy, source authority or version remains unresolved.
- **PASS:** every required gate is supported by retained evidence for the specific asset/version and intended use.
- **REJECT:** rights, provenance, origin/control, privacy or policy fails.
- **APPROVED_FOR_ACQUISITION:** owner-authorised acquisition after rights and origin gates pass.
- **ACQUIRED_UNVERIFIED / INTEGRITY_VERIFIED:** file custody and integrity states; neither status implies training approval.
- **APPROVED_FOR_TRAINING:** explicit asset-level commercial ML permission, provenance, privacy, integrity and owner approval are recorded.

Do not count a candidate as an approved dataset or model-ready training sample. Count only assets with recorded evidence and the appropriate gate status.

## 5. Product mapping and immediate searches

| Product | Highest-priority discovery targets | Required missing real-world evidence |
|---|---|---|
| Coconut Harvest AI | Coconut-growing institutions, orchard operators, agricultural robotics, fruit maturity research, RGB-D/UAV/ground camera datasets | Four-stage orchard bunch labels, tree/canopy height, distance, occlusion, reachability, cut outcome and expert ground truth |
| Sentinel | Quadruped manufacturers/research labs, field robotics, SLAM, terrain and sensor datasets | Synchronized RGB/depth/LiDAR/IMU, robot pose, terrain ground truth, obstacle dimensions, recovery/failure episodes |
| AI HOME | Domestic robotics labs and rights-cleared indoor RGB-D datasets | Common-area scenes, corridors/doorways, floor/glass/reflective obstacles, privacy-cleared human-presence context |
| AI NOMAD | Indoor/outdoor mobile robot datasets, four-wheel navigation and public-space accessibility studies | Four-wheel viewpoint, ramps, thresholds, curb cuts, crowds, lighting/weather and collision-free navigation labels |
| Global SUV | Commercially usable road-scene sources, vehicle camera/radar/LiDAR datasets and weather/flood-road studies | Multi-country road scenes, water depth with physical ground truth, sensor calibration, hazards and temporal lead-time |
| Step-Through Scooter | Motorcycle rider-view video, road hazards, helmet/safety and two-wheel dynamics sources | Rider-mounted vibration/viewpoint, potholes/debris/water, helmet labels, measured speed and event lead-time |

## 6. File and data intake rules

Search for original downloadable media and structured sensor data, not just article thumbnails:

- Images: JPG/JPEG/PNG/TIFF.
- Video: MP4/MOV/AVI/MKV.
- Depth: PNG/EXR/NPY.
- Point clouds: PCD/PLY/LAS/LAZ.
- Robotics/sensor recordings: ROSBAG, MCAP, SVO.
- Tables/telemetry: CSV, HDF5, Parquet.
- Annotations/metadata: JSON, XML, TXT.
- Geospatial: GeoTIFF, GeoJSON, SHP.
- Archives: ZIP, TAR, TAR.GZ.

Do not commit media binaries, private data or large raw archives to Git. Keep the repository as documentation, manifests, schemas and audit evidence. Any future asset custody must use an owner-approved storage location and a separate, explicit approval process.

## 7. Immediate execution checklist

- [ ] Verify canonical publisher page and dataset version for each candidate.
- [ ] Capture exact licence text and asset-level commercial ML permissions.
- [ ] Verify country of creation/capture, owner, controller, supplier and processing/hosting chain.
- [ ] Review privacy, consent, releases and retention.
- [ ] Record source URL, access route, file formats, published scale and known limitations.
- [ ] Record each candidate in the six-product dataset register; use HOLD where evidence is missing.
- [ ] Obtain owner approval before any acquisition.
- [ ] Only after approval: acquire permitted files, compute SHA-256, inspect metadata and run duplicate/privacy/quality checks.
- [ ] Freeze group-aware train/validation/test splits before experiments.
- [ ] Train and evaluate only against the approved dataset manifest and experiment contract.

## 8. Evidence boundary and current result

**DOCUMENTED:** candidate source families, reported dataset characteristics, product mapping, screening requirements and next actions are recorded in this wave.

**NOT YET VERIFIED:** source-level licence text for every candidate, asset-level commercial ML rights, non-China provenance/control, privacy/releases, download availability and file integrity.

**NOT IMPLEMENTED:** no dataset files were downloaded, no media was ingested, no annotation was performed, no model was trained, and no test/validation/evaluation run was performed by this documentation change.

**No GitHub Actions were triggered. No paid service, cloud GPU, purchase, external outreach, merge or deployment was performed. Main branch remains unchanged.**

---
PUI89 — Independent AI & Robotics Initiative  
Build the Core. Prove the Products. Scale Globally.
