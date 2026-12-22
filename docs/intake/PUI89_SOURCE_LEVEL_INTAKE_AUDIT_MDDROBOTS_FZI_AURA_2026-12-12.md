# PUI89 Source-Level Intake Audit — MDDRobots and FZI-AURA

**Audit date:** 2026-12-12  
**Status:** IMPLEMENTED — source metadata and public file inventories reviewed; no media downloaded.  
**Scope:** Zero-cost, commercial-use-compatible media intake for PUI89's six products and Shared AI Core. This audit does not authorize copying, annotation, training, testing, validation, or publication.

## Executive decision

| Candidate | Evidence reviewed | Intake decision | Media copy | Training |
|---|---|---|---|---|
| MDDRobots (Zenodo v3) | Official record, licence, archive inventory, published dataset paper | CONDITIONAL — D0.5 complete; D1-S blocked by sample route/storage preflight | Not authorized | Not authorized |
| FZI-AURA (Hugging Face v1.0.1 preview) | Official dataset card, licence statement, split and SDK documentation, repository inventory | CONDITIONAL — metadata reviewed; ShareAlike and third-party terms remain a legal gate | Not authorized | Not authorized |

## 1. MDDRobots — Multi-Domain Indoor Dataset for Robots

**Official record:** https://zenodo.org/records/15340287  
**DOI:** 10.5281/zenodo.15340287  
**Version:** v3, published 2025-05-08  
**Licence:** CC BY 4.0, as stated on the official Zenodo record.

### Verified source facts
- 89,550 RGB PNG images across five camera groups: robot-mounted Pi Camera and Xtion, plus handheld GoPro, iPhone and P40Pro.
- Sequences include training, Test 1, Test 2 and Test 3. Test 2 contains moving people and occlusions; Test 3 includes changes in time, lighting and layout.
- The publisher says observed faces were manually blurred.
- The record requires citation of Wozniak, Krzeszowski & Kwolek, Scientific Data 12, 817 (2025), DOI: https://doi.org/10.1038/s41597-025-05124-3.
- The record summary states 34.3 GB, but the current file table labels the archive collection as 36.3 GB. Treat the discrepancy as unresolved; use the actual file inventory and checksums at acquisition time.
- The record lists 20 ZIP archives. The smallest listed archive is 578.8 MB. The published route is archive-based; no image-level single-file sampling route was identified in the reviewed record.

### PUI89 decision
**CONDITIONAL / D0.5 complete.** CC BY 4.0 is compatible with commercial reuse subject to attribution, but no media was copied. A 578.8 MB minimum archive is not a suitably small sample for a no-cost, zero-cloud workflow, and the record does not expose a verified image-level selective download route. Do not download an archive merely to claim intake progress.

Potential relevance:
- AI HOME: indoor scene understanding and visual place recognition.
- Sentinel and NOMAD: indoor visual localization transfer only.
- Shared AI Core: RGB visual representation and robustness research.

Limitations:
- RGB only; no depth, thermal, LiDAR, or product-specific safety ground truth.
- University interior and camera paths are not representative of every customer home or industrial site.
- Keep robot-mounted and handheld camera domains separate. Preserve official splits; group any future derived split by route, camera and recording session to prevent leakage.
- Face blurring is documented, but residual privacy and incidental personal information still require a sample-level check before annotation or training.

### Next gate
1. Preserve DOI/version and capture the live file inventory, per-file sizes and MD5 values in an acquisition manifest.
2. Resolve the 34.3 GB vs 36.3 GB discrepancy against the downloaded file table.
3. Identify an approved, genuinely no-cost storage route and a legally permitted minimum-sample route. No paid cloud, paid storage, paid API or user-laptop dependency.
4. If no selective route exists, keep this source at D0.5 and do not download the smallest archive solely for inspection.
5. If a sample is later acquired under approved conditions, calculate SHA-256, inspect image integrity, verify blur quality, record camera/session metadata, and keep the official test sets frozen.

## 2. FZI-AURA — Multimodal Autonomous Driving Dataset

**Official dataset card:** https://huggingface.co/datasets/fzi-forschungszentrum-informatik/FZI-AURA  
**Repository inventory:** https://huggingface.co/datasets/fzi-forschungszentrum-informatik/FZI-AURA/tree/main  
**SDK documentation:** https://github.com/fzi-forschungszentrum-informatik/fzi-aura-sdk

### Verified source facts
- FZI Research Center for Information Technology real-world recordings in southern Germany using the CoCar NextGen research vehicle.
- 2,473 scenes, 13.70 hours, eight cameras, up to 12 LiDAR sensors, up to three radar sensors, IMU/GNSS and vehicle signals.
- 4.1 million 3D-box rows and approximately 30 billion semantic LiDAR points.
- The public repository inventory reports 6.77 TB.
- Dataset card states CC BY-SA 4.0, allowing commercial use subject to attribution and ShareAlike obligations.
- Version 1.0.1 is described as a public preview; the card recommends pinning an immutable Hugging Face commit revision.
- Official scene-level v1.0 splits are 1,979 train / 247 validation / 247 test, with no geographic overlap between partitions.
- OSM-derived metadata has separate ODbL obligations; OpenWeather-derived fields have separate applicable terms. Review the repository's THIRD_PARTY_NOTICES.MD.
- The official SDK supports dry-run size estimation, selective layers/splits, integrity verification and dataset validation.

### PUI89 decision
**CONDITIONAL.** High-value for SUV road perception, 3D detection, LiDAR segmentation, sensor fusion and temporal tracking. Scooter use is transfer-only; car-mounted camera/LiDAR data do not establish rider-view or scooter-specific performance.

No download was attempted. The 6.77 TB repository size makes bulk acquisition inappropriate. A dry-run is a preflight, not a download, but it has not been executed in this environment. CC BY-SA and third-party data obligations require documented legal review before any training or product use.

### Next gate
1. Pin the exact dataset commit and SDK version before any reproducible experiment.
2. Review LICENSE, THIRD_PARTY_NOTICES.MD, and the precise dataset terms; determine how ShareAlike applies to adaptations, derived datasets, model weights and commercial product use.
3. Use the official SDK dry-run only after a zero-cost execution environment is confirmed; select the smallest relevant scene blocks and layers. Never fetch the full 6.77 TB repository.
4. Exclude or separately track OSM/OpenWeather fields unless their terms are approved for the intended use.
5. Preserve the official v1.0 scene split. Verify sensor calibration, time synchronization, annotation availability and scene-level provenance.
6. Do not claim scooter validation from automotive data; use only clearly labelled transfer experiments.

## 3. Operating rules applied

- “Free” means no purchase, subscription, paid sample, paid API, paid cloud or paid GPU. It does not mean unrestricted copyright or automatic training permission.
- Public listing, open-access paper or downloadable archive is not by itself proof of all file-level rights.
- China-origin media remains eligible under the approved media exception; China-origin or China-controlled technology resources remain excluded from PUI89 technology sourcing. Do not conflate data origin with technology provenance.
- No source is training-authorized until exact assets pass rights, privacy, provenance, integrity, annotation and split gates.
- Record candidate, quarantined, rights-cleared, annotation-approved, training-approved, trained, tested and validated states separately.
- No media files were downloaded, copied, quarantined, annotated, trained, tested or validated during this audit.

## References
- MDDRobots Zenodo v3: https://zenodo.org/records/15340287
- MDDRobots paper: https://doi.org/10.1038/s41597-025-05124-3
- FZI-AURA dataset card: https://huggingface.co/datasets/fzi-forschungszentrum-informatik/FZI-AURA
- FZI-AURA repository inventory: https://huggingface.co/datasets/fzi-forschungszentrum-informatik/FZI-AURA/tree/main
- FZI-AURA SDK: https://github.com/fzi-forschungszentrum-informatik/fzi-aura-sdk
