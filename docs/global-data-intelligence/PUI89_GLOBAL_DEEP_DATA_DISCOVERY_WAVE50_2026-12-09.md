# PUI89 Global Deep Data Discovery — Wave 50
Date: 2026-12-09

## Objective
Expand the global real-data search beyond catalogue-level discovery into raw images, videos, sensor streams, annotations, provenance, licence scope and product-domain fit for six PUI89 products plus Shared AI Core.

## China/data and technology boundary
China-origin images, videos, annotations and raw data are eligible for review if the exact dataset and asset rights permit PUI89 commercial ML use and provenance, privacy, integrity and attribution checks pass. This does NOT permit China-origin or China-controlled AI models, weights, cloud/compute, hardware, sensors, SDKs, robotics platforms or technology dependencies. Data origin and technology supply-chain control are separate gates.

## Wave 50 additions
Eleven candidate records were added to the global dataset register.

| ID | Candidate | Reported content | Initial disposition |
|---|---|---|---|
| W50-001 | OctoSense | 382 sequences across car/boat/quadruped; car subset 59 h, 2,474 km, 8.43 TB; stereo RGB, event, infrared, LiDAR, IMU, GPS and labels | HOLD — licence/platform audit |
| W50-002 | The Great Outdoors | 17 raw ROS bag trajectories; 64-channel LiDAR, RGB, thermal, radar, INS/RTK-GPS; 23 classes | HOLD — commercial/government rights |
| W50-003 | QCAT | Quadruped foot-force/contact sensing and IMU terrain data; CC BY 4.0 stated by Australian catalogue | CONDITIONAL — quarantine only |
| W50-004 | AGT-CV | 13,326 synchronized aerial/ground frames; 4 environments; 29 minutes; 8,000 reviewed labels | HOLD — licence/access |
| W50-005 | AmodalAppleSize RGB-D | 3,925 Fuji orchard RGB-D images; 15,335 apple instances with modal/amodal masks | CONDITIONAL — quarantine only; confirm exact licence |
| W50-006 | Date Fruit Maturity Detection | 9,010 images; 15,238 boxes; four maturity classes; 38.4 GB reported | CONDITIONAL — quarantine only; verify Zenodo source terms |
| W50-007 | CampanetaOrangeFruit | 550 synchronized captures; 2,750 RGB/multispectral images; 301,232 orange instances | CONDITIONAL — quarantine only; confirm exact licence |
| W50-008 | RawRipe | 1,630 real fruit images; coconut subset 72 raw + 78 ripe | HOLD — underlying image rights; small classification-only coconut subset |
| W50-009 | GOOSE | RGB/NIR segmentation, 3D point clouds and raw sequence metadata; off-road and legged robot data | HOLD — CC BY-SA and platform review |
| W50-010 | RELLIS-3D | 6,235 images; 13,556 LiDAR scans; 20 semantic classes | HOLD — commercial licence/access |
| W50-011 | N-RDD2024 object detection package | 24,020 images; 55,546 annotations; 10 defect classes; six-country source collection including China | CONDITIONAL — quarantine only after per-image country/source isolation |

## Important source findings
- OctoSense provides a large synchronized sensor collection, but its quadruped portion is only two sequences (~15 minutes) and the named Unitree platform requires a separate PUI89 platform/control check. The car data is more relevant to SUV sensor fusion. The licence still needs verification.
- The Great Outdoors offers useful off-road modalities (LiDAR, RGB, thermal, radar, INS/RTK-GPS) but a public dataset page is not enough to establish commercial training rights.
- QCAT has a stated CC BY 4.0 licence and is a compact quadruped force/IMU terrain dataset. Confirm the exact files and rights at intake.
- Amodal apple RGB-D data is valuable for occlusion/visibility and size estimation, but apples are not coconut ground truth.
- Date fruit and orange orchard datasets may help design fruit detection/maturity pipelines. Their label ontologies and viewpoints must remain separate from PUI89 coconut classes.
- RawRipe includes only about 150 coconut examples (72 raw, 78 ripe), collected from search engines/agricultural sources and image-level classification. The repository's CC BY claim must not be treated as proof of rights to every underlying image.
- N-RDD2024 Version 5 states CC BY 4.0 and ten road-defect classes. The derived package reports 24,020 images and 55,546 annotations. Country/source-level isolation remains mandatory before any use.

## PUI89-specific use boundaries
- Coconut Harvest AI: transfer data only from apple/date/orange/mango/citrus analogues. Do not map their labels to coconut classes. Coconut ground truth remains Light Green, Dark Green, Yellow and Brown, at bunch level, in real orchard conditions.
- Sentinel: terrain perception, contact sensing, traversability, localization and sensor fusion are relevant. Dataset robot platforms do not authorize importing prohibited China-controlled robots or hardware.
- HOME/NOMAD: some synchronized RGB/depth/thermal and navigation sequences may support general perception research, but privacy and commercial rights are strict blockers.
- SUV/Scooter: road defects and synchronized camera/IMU/LiDAR data may support perception and sensor-fusion research; road-scene identity and country provenance must be tracked.

## Acquisition gates
1. Explore: discover official publisher, paper, dataset card and canonical version.
2. Screen: verify commercial ML permission, source media rights, country of capture, contributors, platform/hardware origin and privacy conditions.
3. Quarantine: only after no-cost access and rights appear plausible; retain original archive, checksum, manifest, DOI/version and attribution.
4. Inspect: scan archives, file types, corruption, duplicates, image/video quality, faces/plates, metadata and annotation consistency.
5. Build: create immutable provenance records and leakage-resistant splits by source/drive/person/orchard/session.
6. Validate: test label quality, domain fit and independent split integrity.
7. Approve: explicit Founder approval before training; no inference from a public page or CC badge alone.

## Evidence boundary
- Candidate records added in Wave 50: 11.
- Newly training-approved datasets: 0.
- Binary images/videos/sensor archives downloaded in this wave: 0.
- Archive, privacy, PII, integrity and duplicate scans performed in this wave: 0.
- Model training/test/validation/evaluation performed in this wave: 0.
- No paid service, purchase, cloud GPU, GitHub Actions, deployment or merge performed.
- All work is documentation/register-only on feature branch `docs/pui89-global-data-discovery-wave50`; Draft PR targets main.

## Canonical sources
- OctoSense: https://huggingface.co/datasets/anthonytec2/OctoSense
- The Great Outdoors: https://unmannedlab.org/the-great-outdoors-dataset/
- QCAT: https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263
- AGT-CV: https://www.cs.drexel.edu/imaple/AGT-CV/
- AmodalAppleSize RGB-D: https://doi.org/10.1016/j.dib.2023.110000
- Date Fruit Maturity: https://huggingface.co/datasets/Project-AgML/date_fruit_maturity_detection
- CampanetaOrangeFruit: https://doi.org/10.1016/j.dib.2026.112733
- RawRipe: https://github.com/ai-agriculture-circuits-and-systems/RawRipe
- GOOSE: https://goose-dataset.de/
- RELLIS-3D: https://unmannedlab.org/datasets/
- N-RDD2024 V5: https://data.mendeley.com/datasets/27c8pwsd6v/5
- N-RDD2024 object detection package inventory: https://github.com/large-road-damage-datalake/n-rdd2024-object-detection
