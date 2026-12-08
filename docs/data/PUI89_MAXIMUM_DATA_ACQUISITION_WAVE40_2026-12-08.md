# PUI89 Maximum Data Acquisition — Global Discovery Wave 40

**Date:** 2026-12-08  
**Scope:** Read-only discovery and desk-based rights review for 6 products / 12 topics.  
**Status:** Discovery snapshot only; no dataset, image, video, frame, model or sensor file was downloaded, installed, purchased, or used for training.

## Controls
- No China-origin or China-controlled resources. Country/origin must be established before admission; unknown origin remains HOLD.
- No downloads, installations, paid APIs, paid datasets, paid services, purchases, cloud GPU, Actions or training.
- No resource is approved for training by discovery alone. Require exact primary-source licence and asset scope, commercial ML/training permission, provenance, privacy/ethics, technical QA, deduplication, topic mapping and explicit owner approval.
- A code repository licence does not automatically license images/video in the repository. A research paper's open-access status does not automatically license its dataset.
- Search indexes and catalogues are discovery aids only, not rights authorities.

## Canonical 12-topic coverage
C01/C02 Coconut Harvest AI; S01/S02 Sentinel; H01/H02 AI HOME; N01/N02 AI NOMAD; V01/V02 Global SUV; M01/M02 Step-Through Scooter. The detailed canonical topic titles remain in the V2 base register.

## New source leads reviewed in this wave

| ID | Source | Topic fit | Publicly surfaced evidence | Decision |
|---|---|---|---|---|
| W40-001 | [Coconut tree crown — Mendeley Data](https://data.mendeley.com/datasets/w4t73tvrf8/1) | C01/C02 | Publisher page describes 400 RGB crown images from a commercial coconut plantation; CC BY 4.0 stated. Does not establish four-stage bunch maturity labels or calibrated range. | HOLD — primary licence/version, creator authority, asset availability and ML-training scope not independently confirmed; domain fit limited |
| W40-002 | [RawRipe — GitHub project](https://github.com/ai-agriculture-circuits-and-systems/RawRipe) | C01 | Project describes 150 coconut images among 1,630 fruit images and states CC BY 4.0; original image files are linked to IEEE Xplore, while repository hosts structure/scripts. | HOLD — image-level rights and original publisher terms unresolved; binary maturity labels do not meet four-stage bunch labels |
| W40-003 | [GrandTour / ANYmal](https://grandtour.leggedrobotics.com/) | S01/S02 | Official page describes 150k images, 40k LiDAR point clouds, multiple cameras/depth/IMU/proprioception and states CC BY-SA 4.0. Prior register flagged conflicting licence details. | HOLD — conflict must be resolved against exact dataset files and governing terms |
| W40-004 | [Experimental Locomotion and Telemetry Dataset for Low-Cost Quadruped Robot](https://data.mendeley.com/datasets/4cv5kdsr7v/1) | S01/S02 | Mendeley page describes 25 indoor trials, gait/velocity, ultrasonic triggers and battery profiles; CC BY 4.0 stated. | HOLD — verify publisher record, exact file contents, provenance and commercial ML rights; indoor low-cost platform is only adjacent evidence |
| W40-005 | [Bonn Sugar Beets 2016](https://www.ipb.uni-bonn.de/data/sugarbeets2016/) | N01/N02, C02 transfer | Official Bonn page describes RGB-D, multispectral, LiDAR, GPS and wheel encoders from an agricultural robot; CC BY-SA 4.0 stated. | HOLD — commercial use may be allowed with share-alike obligations; evaluate derivative/database obligations and domain mismatch before any approval |
| W40-006 | [Acoustic Wheel Slip Dataset for a Planetary Rover Wheel](https://experts.illinois.edu/en/datasets/acoustic-wheel-slip-dataset-for-a-planetary-rover-wheel/) | N01/N02, S01 transfer | University of Illinois page describes audio/vibration, video reference and 3-axis force/torque for wheel slip; approx. 22 GB. No clear licence shown on surfaced record. | HOLD — no verified commercial/ML licence; no acquisition |
| W40-007 | [ViewSuite-AI2-THOR](https://huggingface.co/datasets/MLL-Lab/ViewSuite-AI2-THOR) | H01/H02 | Dataset card reports 5,040 rows and Apache-2.0 for rendered AI2-THOR images/code. | HOLD — verify creator/institution origin against no-China rule and inspect all asset/NOTICE scope; simulation only, not real residential imagery |
| W40-008 | [ScanNet](https://www.scan-net.org/ScanNet/) | H01/H02 | Official site describes 2.5M RGB-D views across 1,500+ scans; access requires signed Terms of Use. No commercial grant established. | REJECT / DO NOT ACQUIRE under current policy until terms explicitly permit commercial ML training; current terms not cleared |
| W40-009 | [NVIDIA PhysicalAI Autonomous Vehicles](https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles) | V01/V02 | Dataset card states commercial/non-commercial use per licence agreement; reports 1,700 hours, 306,151 clips and multi-camera/LiDAR/radar coverage. | HOLD — exact agreement, asset scope, redistribution/derivative/training rights and geographic/source provenance need primary review; registration is not approval |
| W40-010 | [Audi A2D2](https://a2d2-dataset.github.io/) | V01/V02 | Official dataset page states CC BY-ND 4.0, commercial use permitted subject to terms; 41,277 annotated frames and multi-sensor data. | HOLD — NoDerivatives implications for preprocessing, derived labels and model-training workflows require legal review; not automatically training-ready |
| W40-011 | [Inundation2Depth](https://zenodo.org/records/17308287) | M01/V01/V02 | Zenodo record describes flood-depth/extent geospatial dataset; associated paper describes 5,925 tiles. Exact licence grant not established from surfaced record. | HOLD — rights field/primary terms and whether source imagery permits ML use must be verified; geospatial depth labels are not rider-view images |
| W40-012 | [STURM-Flood](https://zenodo.org/records/12748983) | M01/V01/V02 | Zenodo record describes Sentinel-1/2 imagery and water masks for 60 flood events; associated catalogue reports CC BY 4.0. | HOLD — verify exact record licence and underlying Copernicus/source terms; satellite imagery is complementary, not road-level rider video |
| W40-013 | [STURM-FloodDepth code repository](https://github.com/STURM-WEO/STURM-FloodDepth) | M01 | Repository states CC BY-NC-SA 4.0. | REJECT — explicit non-commercial restriction |
| W40-014 | [CROWD — City Road Observations With Dashcams](https://crowd-dataset.github.io/) | V01/V02/M01/M02 | Project page reports 75,147 segment records and 26,274 hours across 238 countries; release contains video IDs/timestamps, not the original video files. | HOLD — each original video has separate rights; IDs/metadata do not grant video or frame training rights; privacy and creator permissions unresolved |
| W40-015 | [Consumer Dashcam Video catalogue](https://www.kled.ai/datasets/upload-your-dashcam) | V01/V02/M01/M02 | Vendor page claims contributor opt-in and commercial training licence for 1.2M+ clips, but describes commercial licensing/procurement. | EXCLUDED — paid/commercial procurement conflicts with no-purchase/no-paid-service instruction; do not contact/order/access paid sample |

## Existing exclusions retained
- Waymo Open Dataset: non-commercial terms; REJECT for PUI89 commercial pipeline.
- Construction Traversability Dataset: CC BY-NC 4.0; REJECT.
- Any source with China origin/control, unknown provenance, unclear commercial ML rights, or paid access remains excluded/HOLD.

## Counts for this desk-research wave
These are **source records**, not image/video/file counts:
- New source records reviewed: **15**
- Explicitly rejected/excluded in this wave: **2** (STURM-FloodDepth is explicit non-commercial; Kled excluded for paid procurement). ScanNet remains HOLD because its commercial grant is not established.
- HOLD / pending primary review: **12**
- Training-approved datasets/assets: **0**
- Downloaded files: **0**
- Inspected original image/video files: **0**
- Retained unique frames: **0**
- Model training runs: **0**

Note: statuses are per source record and may include conservative operational exclusion, not a legal finding that every asset is unusable. The row-level status is authoritative; do not infer a single total by adding overlapping topic mappings.

## Topic gap report
- **C01:** no verified four-stage coconut bunch dataset with expert ground truth; only small adjacent crown/fruit leads.
- **C02:** no verified calibrated coconut bunch range/pose dataset or measured 0–30 m ground truth.
- **S01/S02:** multimodal quadruped leads exist, but rights conflict/verification and outdoor terrain, slip, foot-contact and balance-recovery labels remain incomplete.
- **H01:** no cleared privacy-reviewed real residential common-area dataset; simulation is not a substitute.
- **H02:** indoor RGB-D and navigation leads need explicit commercial terms, origin and privacy clearance.
- **N01/N02:** wheel/terrain leads are adjacent; no verified four-wheel compact assistant telemetry with synchronized wheel speed/current, IMU, payload, slip and surface labels.
- **V01/V02:** large multi-sensor road-scene leads exist, but exact commercial training terms and asset-level provenance need review; hard negatives and uncertainty/evidence labels remain gaps.
- **M01:** flood-depth geospatial datasets exist, but measured street-level/rider-view imagery paired with water-depth ground truth remains a major gap.
- **M02:** no verified commercial two-wheeler telemetry dataset with synchronized rider inputs, vehicle dynamics, road context and Mild-Hybrid state found in this pass.

## Video and frame policy
No original videos were downloaded or extracted. Do not scrape video platforms or use thumbnails/previews. Before frame extraction, clear the original video for commercial ML training, derivative frames, storage and publication. Preserve source URL, creator, licence/version, capture metadata, timestamp, source hash and extraction method. Deduplicate near-identical frames and count unique retained frames only after lawful acquisition.

## Multi-model inspection policy
Not executed. After item-level rights approval only, candidate inspection may use independently licensed non-China-origin detection, segmentation, depth/geometry, VLM, temporal-event, blur/quality, duplicate and OOD models. Record model/version, code and weight licences, origin, hashes, settings and human verification. Model-generated labels are not ground truth.

## Next verification priorities
1. Resolve GrandTour rights conflict and exact file scope.
2. Obtain primary-source terms for coconut crown and RawRipe image assets.
3. Verify the quadruped telemetry dataset and its original data files.
4. Verify PhysicalAI agreement and A2D2 NoDerivatives implications.
5. Resolve Inundation2Depth and STURM-Flood underlying imagery rights.
6. Search for rights-cleared rider-view flood videos, coconut bunch imagery, compact rover wheel telemetry and real privacy-reviewed residential data.

No further action beyond read-only source-page research and metadata recording is authorized by this wave.


## Global Discovery Wave 41 — 2026-12-08

This continuation adds seven source records from official dataset pages and institutional catalogues. All were desk-reviewed only; no files were downloaded, installed, previewed as media, or passed to model inference.

| ID | Source | Topic mapping | Evidence surfaced | Decision |
|---|---|---|---|---|
| W41-001 | [Zenseact Open Dataset](https://zod.zenseact.com/) | V01/V02/M01/M02 | Official creator page states 100k curated images, 1,473 sequences, 29 drives, camera, 3 LiDAR, radar, GNSS/IMU and vehicle controls; CC BY-SA 4.0; European collection and anonymization described. | HOLD — strong candidate; verify full licence, share-alike implications, third-party scope and anonymization details. |
| W41-002 | [AG-LOAM](https://registry.opendata.aws/ag-loam/) | N01/N02/C02 | AWS Open Data Registry states UCR wheeled agricultural robot data, 18 sequences, 3 hours, LiDAR + RTK-GPS; CC BY-SA 4.0. | HOLD — commercial use subject to share-alike; verify source package and adaptation obligations. |
| W41-003 | [CitrusFarm](https://registry.opendata.aws/citrus-farm/) | C02/N01/N02/H02 | AWS registry states stereo RGB, depth, NIR, thermal, wheel odometry, LiDAR, IMU and GPS-RTK; seven sequences; CC BY-SA 4.0; UCR collection. | HOLD — strong agricultural/robotics transfer candidate; citrus domain and share-alike obligations; 1.3 TB reported, no download. |
| W41-004 | [CropDriveSD](https://huggingface.co/datasets/Sainath001/CropDriveSD) | N01/N02/C02 | Dataset card states 4.93 hours, 2 RGB-D cameras, LiDAR, IMU, RTK, encoders and operator commands; CC BY 4.0; 97 segments; South Dakota field collection. | HOLD — creator origin/control and complete provenance still require confirmation; 167 GB reported, no download. |
| W41-005 | [FZI-AURA](https://huggingface.co/datasets/fzi-forschungszentrum-informatik/FZI-AURA) | V01/V02/M01/M02/N01/N02 | FZI institutional page states 2,473 scenes, 8 cameras, up to 12 LiDAR, up to 3 radar, IMU/GNSS, 4.1M 3D boxes and 30B semantic points; CC BY-SA 4.0. | HOLD — commercial use is stated, but share-alike, OSM/OpenWeather third-party metadata, attribution and exact revision scope need review. |
| W41-006 | [CEAR quadruped event-camera dataset](https://daroslab.github.io/cear/) | S01/S02 | Official lab page describes 100+ real-world sequences with event camera, RGB-D, IMU, LiDAR, joint encoders and 6DoF poses; UMass Amherst lab. | HOLD — no commercial dataset licence displayed on official page; not training eligible. |
| W41-007 | [nuScenes / nuImages](https://www.nuscenes.org/) | V01/V02/M01/M02 | Official page states free use is non-commercial and commercial licence requires contact. | REJECT — standard free terms do not meet commercial-use-only; paid/contact route conflicts with no-paid-service instruction. |

### Wave 41 topic gaps and implications
- **C01/C02:** CitrusFarm/AG-LOAM/CropDriveSD offer agricultural RGB-D and navigation transfer, but none provides coconut bunch four-stage maturity labels or calibrated coconut reach distance.
- **S01/S02:** CEAR offers unusually strong quadruped multimodal sensor coverage, but the official landing page does not show a commercial licence; retain HOLD.
- **H01/H02:** no new real residential common-area dataset cleared. CitrusFarm is outdoor agricultural data and only a weak transfer source.
- **N01/N02:** AG-LOAM, CitrusFarm and CropDriveSD materially improve wheel/terrain and synchronized sensing discovery, but none is the exact compact four-wheel assistant platform.
- **V01/V02:** ZOD and FZI-AURA provide substantial multimodal road-scene coverage with stated commercial-capable licences, subject to share-alike and third-party checks.
- **M01/M02:** ZOD/FZI-AURA improve general road and weather coverage, but no measured street-level flood-depth rider POV or two-wheeler Mild-Hybrid telemetry was cleared.

### Updated cumulative discovery counts (Wave 40 + Wave 41)
- Source records: **22**
- HOLD / pending primary review: **19**
- Excluded: **3** (two explicit non-commercial/paid-route exclusions plus one paid procurement exclusion; see row-level status)
- Training-approved datasets/assets: **0**
- Downloaded files: **0**
- Original media files visually inspected: **0**
- Extracted/retained frames: **0**
- Model inference or training runs: **0**

Counts refer to source records, not individual images, videos, frames, or files. Topic mappings overlap; do not sum topic counts to infer unique datasets.

### Additional review cautions
- CC BY-SA 4.0 permits commercial use but imposes share-alike conditions; PUI89 must obtain legal review of adaptations, derived datasets and model artefacts before any use.
- CropDriveSD's stated CC BY 4.0 is not enough by itself to clear creator origin/control and full data provenance.
- CEAR's research publication and lab hosting do not substitute for a dataset commercial licence.
- ZOD anonymization is a positive privacy signal but does not replace PUI89's own privacy review.
- No source in Wave 41 is approved for training. All new CSV rows set `downloaded=false` and `training_approved=false`.

No main-branch edits, merges, downloads, installations, purchases, paid services, Actions, model inference, frame extraction or training were performed.
