# Wave 57A — Source Corrections and Safe Archive Preflight
Date: 2026-12-09
Status: DOCUMENTED / TOOL IMPLEMENTED; NO DATA DOWNLOADED

## Official-source verification and corrections

### W57-003 — Orange Fruit and Peduncle RGB-D, Zenodo v2
Official record: https://zenodo.org/records/23199294
- Published 2026-10-06, version v2; record reports 299.3 MB and CC BY-SA 4.0.
- Files include README, annotated_images.zip (1.4 MB), Calibrated_weights.pt (6.8 MB), checksums.csv, citrus_images_numeric_stems.zip (34.6 MB), citrus_images_on_trees.zip (174.1 MB), citrus_images_realsense.zip (36.2 MB), depth_images.zip (46.0 MB), image_information.csv and changelog.
- Collected on Navel orange trees at California State University Fresno Campus Farm from 2025-10-15 to 2026-02-23.
- Intake correction: exclude Calibrated_weights.pt from PUI89 model dependencies. Do not assume annotated_images.zip alone is the full paired RGB-D corpus. Inspect README, checksums, image_information.csv and RGB/depth pair relationships first. Prefer annotated images plus matching depth and metadata only. ShareAlike review required.
- Coconut applicability is transfer-only, not coconut maturity or cut-point ground truth.

### W57-001 — CropDriveSD v1.1
Official record: https://huggingface.co/datasets/Sainath001/CropDriveSD
- Dataset card confirms v1.1, CC BY 4.0, 4.93 hours, 9 runs, 4 fields, 532,436 forward and 532,372 side colour frames with depth, 3.55 billion LiDAR rows, and 167 GB total.
- Dataset card says people and vehicle plates were removed from camera frames.
- One run is still 9.6–28.3 GB. Metadata-only first; do not start a multi-GB run without explicit Founder approval and storage confirmation.
- The recorded rover uses an NVIDIA Jetson AGX Orin computer. This is platform metadata only, not a PUI89 technology recommendation or dependency.

### W57-002 — CitrusFarm
Official download guide: https://ucr-robotics.github.io/Citrus-Farm-Dataset/download.html
AWS Open Data: https://registry.opendata.aws/citrus-farm/
- Seven sequences, three fields, nine modalities, 1.7 hours, 7.5 km and 1.3 TB; CC BY-SA 4.0.
- Official downloader supports folder_list and modality_list; ROS bags are split into blocks up to 4 GB. Official tools can generate file lists and download selected bags.
- Approved investigation route: official AWS S3 bucket only. Do not use Baidu Pan or China-controlled storage, mirrors, platforms or dependencies.
- No S3 listing or download was executed in this wave.

### W57-004 — GOOSE / GOOSE-Ex
Official source: https://goose-dataset.de/
- GOOSE reports 10,000 frames; GOOSE-Ex adds 5,000 frames from additional platforms, including ALICE and Spot.
- Annotated RGB/NIR segmentation, point clouds and localization are described. Official setup page lists CC BY-SA 4.0 and split download sizes.
- Project states raw imagery has faces and number plates blurred.
- Next step: pin exact GOOSE-Ex release and inspect ALICE/Spot platform provenance and file lists. Do not infer that robot hardware or SDKs are PUI89 dependencies.

### W57-005 MotoVerse
Remains HOLD. No dataset-specific commercial licence established. Code MIT terms are not a proxy for dataset rights.

### W57-006 RawRipe
Remains HOLD. Repository README/CC BY 4.0 claims do not yet prove original image archive asset-level rights or complete provenance.

### W57-007 QCAT
Remains HOLD; authoritative dataset version, exact files and licence still not independently verified.

## Safe archive preflight utility
The new offline standard-library utility tools/data_intake/pui89_archive_preflight.py:
- Computes SHA-256 for a local archive.
- Lists ZIP members and expanded-byte estimates without extracting.
- Flags absolute paths, path traversal, symlinks, encrypted entries, excessive compression ratios, excessive member count and excessive expanded size.
- Supports optional expected SHA-256 and JSON report output.
- Does not download, extract, execute, upload, train or run antivirus.
- It is archive-structure/integrity preflight only, not malware scanning, privacy review, licence approval or training authorization.

## Execution ledger
- Official source metadata reviewed: Orange v2, CropDriveSD v1.1, CitrusFarm and GOOSE/GOOSE-Ex.
- GitHub documentation/tooling: IMPLEMENTED when committed.
- Dataset binaries downloaded: 0.
- Real archive scans: 0; utility not run against real dataset files.
- Training/test/validation/evaluation: NOT RUN.
- No China-controlled endpoints, cloud, hardware, models or dependencies adopted.
- No GitHub Actions, paid services, cloud GPU, purchases, merge or deployment.
