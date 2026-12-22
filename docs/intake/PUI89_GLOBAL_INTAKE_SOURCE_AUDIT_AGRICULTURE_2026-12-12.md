# PUI89 Global Intake Source Audit — 2026-12-12 (Agriculture & Orchard Expansion)

## Scope

Seven additional source leads were screened for real-world agricultural/orchard imagery, RGB-D, sensor measurements and crop time series. The objective is to expand lawful, zero-cost discovery for Coconut Harvest AI and the Shared AI Core without misclassifying transfer data as product ground truth.

**No media files were downloaded or copied during this audit.** All seven entries remain metadata-stage candidates. Download authorization and training authorization remain NO.

## Candidate decisions

| ID | Source | Initial decision | PUI89 relevance | Main unresolved gate |
|---|---|---|---|---|
| INT-045 | Tomato Leaf and Fruit Disease Dataset, Bangladesh; 3,500 field images; CC BY 4.0 | CONDITIONAL | Crop/fruit visual transfer only | README, file manifest, image provenance, disease-vs-harvest task mismatch |
| INT-046 | Sikkim Solanaceae Leaf Dataset, India; 362 field images; CC BY 4.0 | CONDITIONAL | Field appearance and lighting transfer | No verified plant-level independent split; labels and crop separation |
| INT-047 | UAV Tomato Dataset, Bangladesh; aerial/multispectral imagery | HOLD | Canopy/orchard mapping transfer only | Authoritative licence not established in reviewed record |
| INT-048 | Agri-IoT Data and RGB Images, IIT Kharagpur; potato field measurements and images; CC BY 4.0 | CONDITIONAL | Environmental/sensor-fusion methods | Exact RGB file inventory, timestamp alignment, sensor ownership and modality audit |
| INT-049 | Orange Fruit and Peduncle RGB-D Robotic Harvesting Dataset, Fresno; CC BY-SA 4.0 | CONDITIONAL | Fruit/peduncle localization and robotic harvest transfer | ShareAlike implications; 299.3 MB record vs visible file-list discrepancy; depth calibration and harvest-outcome definitions |
| INT-050 | SEEmear Apple Orchard RGB-D, Brazil; 47.8 GB; CC BY 4.0 | CONDITIONAL | Orchard RGB-D geometry and localization transfer | Large files, SVO2 decoder/SDK, GNSS/location privacy and smallest lawful sample |
| INT-051 | Field-Level Sentinel-2 Reflectance and Crop-Type Time Series; 13 farms; CC BY 4.0 | CONDITIONAL | Seasonal/context and multispectral research | Separate data from bundled code; geospatial privacy; farm/time leakage |

## Evidence and source records

- INT-045: https://data.mendeley.com/datasets/swtt5wy2pr/1 — Mendeley record describes 3,500 field-captured tomato images, 8.44 GB raw archive, 801 MB resized archive and CC BY 4.0.
- INT-046: https://data.mendeley.com/datasets/4wz7zbk635/1 — Mendeley record describes field-acquired Sikkim RGB leaf images, 163 MB ZIP and CC BY 4.0; record warns plant-level independent partitions are not verified.
- INT-047: https://data.mendeley.com/datasets/9m2mnnkk42/1 — Mendeley record describes UAV tomato imagery, orthomosaic patches, annotations and plot metadata. The licence was not established from the reviewed record; HOLD.
- INT-048: https://data.mendeley.com/datasets/rf6zfchm54/1 — Mendeley record describes two years of Agri-IoT measurements and one year of RGB images from potato field experiments; CC BY 4.0.
- INT-049: https://zenodo.org/records/23199294 — Zenodo v2 describes annotated RGB-D Navel orange orchard images, physical fruit measurements and robotic harvesting outcomes; CC BY-SA 4.0.
- INT-050: https://zenodo.org/records/17750202 — Zenodo record lists two large SVO2 recordings, GNSS PPK solution and example RGB-D image; CC BY 4.0.
- INT-051: https://data.mendeley.com/datasets/3pwvwkmvht/1 — Mendeley record describes Sentinel-2 reflectance/crop-type time series from 13 farms, documentation/checksums and bundled T-MAE code; CC BY 4.0.

## Rights and data-integrity rules applied

1. A public download or CC licence does not bypass file-level rights, attribution, privacy, provenance or PUI89 gate checks.
2. CC BY 4.0 and CC BY-SA 4.0 are commercial-use-compatible licences in principle, but the exact dataset components, database rights, third-party content, attribution and derivative obligations must still be checked. CC BY-SA requires additional review before creating share-alike derivatives.
3. INT-047 remains HOLD because a licence was not verified. Do not infer permission from public availability.
4. Cross-crop and cross-sensor data are transfer/evaluation candidates only. None of these sources provides coconut bunch maturity ground truth or validates PUI89 harvesting performance.
5. No data may enter training until the exact files pass PUI89 rights, privacy, provenance, quality, annotation and split gates.
6. No China-origin or China-controlled technology is introduced by these data candidates. The PUI89 distinction between media origin and technology sourcing remains in force.
7. No paid storage, cloud, GPU, API or subscription is authorized. Avoid bulk downloads; prioritize the smallest lawful sample and exact manifest.

## Execution result

| Activity | Result |
|---|---:|
| New source leads added | 7 |
| Metadata-stage queue entries | INT-045–INT-051 |
| Media bytes downloaded | 0 |
| Quarantine files created | 0 |
| SHA-256 hashes computed | 0 |
| Annotation approved | 0 |
| Training approved | 0 |
| Training runs | 0 |
| Product validation | 0 |

## Next bounded actions

- Obtain exact README/file manifests and checksum lists for the conditional sources.
- Resolve the INT-049 inventory/size discrepancy and the INT-050 SVO2 decoding and GNSS privacy requirements.
- Keep INT-047 at HOLD until the authoritative licence is located.
- Continue global source discovery across the other five products; this audit is agriculture/orchard-focused and does not imply portfolio-wide coverage.
- Retry actual media acquisition only from an already available zero-cost runtime with outbound network and lawful storage. The previous Zenodo acquisition attempt failed before transfer due runtime DNS/network egress; do not claim acquisition or repeat the same failed path without a changed execution environment.
