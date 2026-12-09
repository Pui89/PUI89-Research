# PUI89 Global Data Discovery — Wave 53
Date: 2026-12-09

## Purpose
Wave 53 extends data discovery to directly relevant sources for all six products and P01–P12. Seven new source records are appended to the global register. The full six-product/twelve-topic architecture and 72-cell crosswalk are published separately.

## New candidate decisions
| ID | Source | Relevance | Reported evidence | Decision |
|---|---|---|---|---|
| W53-001 | Zenseact Open Dataset (ZOD) | SUV P09/P10 | 100k frames, 1,473 sequences, 29 drives; camera, 3 LiDAR, radar, GNSS/IMU, vehicle controls; 14 European countries | CONDITIONAL — CC BY-SA 4.0 legal review |
| W53-002 | Multi-Stage Apple Dataset (Mendeley V4) | Coconut P01/P02 transfer | 1,406 images, 2,574 fruit instances, three stages, China orchard | HOLD — Mendeley page says CC BY 4.0 but associated 2026 article states CC BY-NC |
| W53-003 | Flood Depth Estimation 2026 | SUV P09; Scooter P11 | 13,752 renderings plus two 200-image evaluation sets | CONDITIONAL — exact CC subtype and real image provenance |
| W53-004 | NVIDIA PhysicalAI Autonomous Vehicles | SUV P09/P10 | 1,700 hours, 306,150 clips, 25 countries, 2,500+ cities; multi-camera/LiDAR/radar | HOLD — gated licence limited to internal AV/ADAS development using NVIDIA technology |
| W53-005 | MOTOR two-wheeler rider behaviour | Scooter P11/P12 | 1,629 sequences, 25+ hours, 16 riders; front/rear/helmet video, gaze, audio, telemetry | REJECT — CC BY-NC 4.0 |
| W53-006 | nuScenes / nuImages | SUV/Scooter transfer | nuScenes: 1,000 scenes, 1.4M images, 390k LiDAR; nuImages: 93k clips / 150 hours | REJECT — official default terms are non-commercial |
| W53-007 | MVTec AD | HOME/Sentinel/NOMAD method transfer | 5,354+ images, 15 categories, pixel-precise anomaly masks | REJECT — CC BY-NC-SA 4.0 explicitly excludes commercial use |

## Important findings
### ZOD — best current SUV candidate, conditional
The official ZOD site reports 100,000 curated frames, 1,473 sequences and 29 drives from 14 European countries. Sensor suite includes high-resolution RGB, three LiDARs, radar, high-precision GNSS/IMU and vehicle control signals. It provides 2D/3D boxes, lane markings, ego-road segmentation, traffic-sign classes and road-condition labels. It is released under CC BY-SA 4.0, which allows commercial use but creates ShareAlike obligations requiring review before training/distribution. Its images are anonymized, but PUI89 must still review data processing, privacy and exact terms.

### Apple maturity data — licence conflict; do not use yet
The Mendeley V4 record lists CC BY 4.0 and 1,406 images / 2,574 instances. The associated 2026 article full text states CC BY-NC. This conflict is material: the dataset remains HOLD until the rights holder clarifies the controlling licence in writing. Data was collected in China; under current PUI89 rules, China-origin data itself is permitted for screening, while China-origin/control technology remains prohibited. This apple data is transfer-only and not coconut ground truth.

### Flood depth 2026 — high relevance, not yet cleared
The December 2026 article reports 13,752 renderings across viewpoints/depths and two evaluation datasets of 200 images each, one synthetic and one real-world. It is directly relevant to SUV/Scooter flood advisory. The exact Creative Commons subtype and underlying rights/provenance of real-world images must be checked before acquisition. Keep synthetic and real evaluation subsets separate.

### NVIDIA PhysicalAI AV — restricted-purpose HOLD
The dataset is described as 1,700 hours and 306,150 clips from 25 countries and 2,500+ cities, with multiple cameras, LiDAR and radar. However, the official agreement limits use to internal development of autonomous vehicles/ADAS using NVIDIA technology, and includes restrictions on redistribution and identity/re-identification. It is not a general permissive commercial training dataset. Do not use without explicit Founder acceptance of the NVIDIA technology dependency and legal terms; no use is approved.

### MOTOR — reject
MOTOR is highly relevant to two-wheelers, with 1,629 sequences and 25+ hours from 16 riders, multi-view videos, eye gaze and telemetry. The dataset card identifies CC BY-NC 4.0, so it fails PUI89's commercial-use-only rule. Do not train or ingest.

### nuScenes / nuImages — reject under default terms
Official nuScenes terms state free use is non-commercial and commercial licensing requires a separate agreement. With no purchase/paid-service approval, it is not eligible for PUI89 training under default terms.

### MVTec AD — reject
The official MVTec page states CC BY-NC-SA 4.0 and explicitly disallows commercial use. Do not train on it.

## Priority by product
- Coconut: continue to prioritize orchard-specific images with expert four-stage coconut labels. Apple/mango/litchi/orange/date datasets are transfer-only; resolve Apple rights conflict first.
- Sentinel: QCAT, Husky UAL and carefully filtered TartanGround remain first intake candidates from prior waves; platform and exact licence audits remain required.
- HOME: prioritize consented staged local common-area hazard data and privacy-first annotation. Do not use MVTec AD.
- NOMAD: use geometry/robotics datasets for transferable perception and build a synthetic footprint/threshold benchmark; validate later on consented real routes.
- SUV: ZOD is first multimodal source for legal review; CROWD structured metadata only; NVIDIA PhysicalAI remains restricted HOLD.
- Scooter: flood-depth paper dataset rights audit is priority; MOTOR and nuScenes are excluded under current default licences.

## Sources
- ZOD: https://zod.zenseact.com/
- Apple Mendeley V4: https://data.mendeley.com/datasets/gfcmdbvw65/4
- Apple 2026 article: https://pmc.ncbi.nlm.nih.gov/articles/PMC13226782/
- Flood-depth article: https://doi.org/10.1016/j.ijdrr.2026.106541
- NVIDIA PhysicalAI dataset: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- NVIDIA licence agreement: https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA_Autonomous_Vehicle_Dataset_License_Agreement.pdf
- MOTOR: https://huggingface.co/datasets/varunpaturkar/MOTOR
- nuScenes: https://www.nuscenes.org/
- MVTec AD: https://www.mvtec.com/research-teaching/datasets/mvtec-ad

## Acquisition gate
Do not download candidate archives solely because they are public or because a page displays a licence. Resolve exact version, rights holder, underlying media, derivative/model training permission, attribution, privacy, geography, source provenance, platform origin/control and free-access route. For approved no-cost files only: checksum → archive safety scan → file inventory → annotation validation → privacy/provenance review → duplicate/leakage scan → Founder approval → training.

## Execution evidence boundary
- New source records appended: 7.
- Dataset binaries downloaded/ingested in Wave 53: 0.
- Archive/privacy/integrity/annotation scans: 0.
- Training/test/validation/evaluation runs: 0.
- No paid service, purchase, cloud GPU, GitHub Actions, merge or deployment.
- Wave 53 is discovery and rights triage, not an approved training batch.
