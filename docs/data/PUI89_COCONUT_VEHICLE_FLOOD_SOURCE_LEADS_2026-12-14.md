# PUI89 Coconut, Motorcycle, Flood and China-Origin Data Leads — Supplemental Round 2
**Review date:** 2026-12-14
**Branch:** pui89/max-speed-execution-20261214
**Purpose:** Add targeted real-data leads for Coconut Harvest AI, SUV/Scooter perception, and flood hazard research. All decisions are candidate-level; exact-file approval is still required.

## Executive result
- New targeted leads: 7.
- CONDITIONAL: 3 (Mendeley Coconut Tree Crown; Roboflow Coconut Maturity Estimation; Roboflow Mature Coconut Fruit Detection).
- HOLD: 4 (D²-City exact packages; Zipf scooter video commercial grant; STURM flood-depth assets; 2026 flood-depth paper's real-image evaluation sets).
- Exact files downloaded / SHA-256 verified / test-approved / train-approved: 0 / 0 / 0 / 0.

## Coconut image leads

### COC01 — Coconut Tree Crown (Mendeley Data)
- Source: https://data.mendeley.com/datasets/w4t73tvrf8/1
- Official page reports 400 RGB images at 512×512, collected during harvest season in a commercial coconut plantation, natural daylight, multiple viewpoints/angles/lighting conditions; CC BY 4.0; Download All control is present.
- Decision: CONDITIONAL. CC BY 4.0 is a commercial-use-compatible license with attribution, but inspect the exact archive/file manifest and any per-file exceptions before download approval. Confirm image content actually contains visible fruit clusters; do not assume maturity labels or 3D ground truth.
- Topic fit: P02 for exploratory coconut crown/cluster perception. P01 only if visible maturity evidence exists; not a four-stage maturity dataset and not metric 3D ground truth.
- No human annotation or existing labels are required; use images only if approved and keep any supplied labels out of ground-truth evaluation.

### COC02 — Coconut Maturity Estimation (Roboflow Universe, 165 images)
- Source: https://universe.roboflow.com/coconut-maturity/coconut-maturity-estimation
- Official page reports CC BY 4.0, 165 images, three classes: Matured, Over-matured, Pre-matured; a 155-image dataset version is listed with 109 train, 30 validation, 16 test.
- Decision: CONDITIONAL. License is promising, but project description and original image provenance are absent. Verify the exact downloaded image archive, file-level license/attribution, source provenance, and that access/export can be completed without paid service. Do not use its existing human/model labels as PUI89 ground truth.
- Topic fit: P01 exploratory appearance-only classification. Three classes do not match PUI89's four external appearance stages and must not be represented as equivalent.

### COC03 — Mature Coconut Fruit Detection (Roboflow Universe, 638 images)
- Source: https://universe.roboflow.com/majormt/mature-coconut-fruit-detection-92rjf/dataset/1
- Official page reports CC BY 4.0, 638 images, instance-segmentation task and 70/20/10 train/validation/test split.
- Decision: CONDITIONAL. Verify original image provenance, exact archive and file-level rights, attribution, and free/no-cost access. Exclude supplied annotations from PUI89 ground truth unless their provenance and method are independently established; no manual annotation by PUI89.
- Topic fit: P02 fruit instance perception exploratory only; P01 only if maturity classes/visual definitions are independently documented. No 3D target ground truth is established.

## Vehicle and two-wheeler video leads

### VEH01 — D²-City dashcam video packages
- Source: https://www.scidb.cn/en/detail?dataSetId=804399692560465920
- Science Data Bank record declares CC BY 4.0 and lists 10,000+ 720p/1080p dashcam videos, approximately 131.21 GB across 40 files. The description specifically includes motorcycles, bicycles, tricycles, cars, trucks, pedestrians and varied weather/road conditions in multiple Chinese cities. Some files have published MD5 values.
- Decision: HOLD pending inspection of authoritative package terms, per-file provenance/consent and privacy controls, and confirmation that acquisition does not rely on China-origin/controlled cloud, compute or storage. The Chinese capture/publisher context alone is not a rejection reason. Recompute SHA-256 locally for every downloaded file; MD5 supplied by source is not a substitute.
- Topic fit: P09/P10; P12 where scooter/motorcycle clips are identified; P11 only if flood scenes and suitable independent depth evidence are present.

### VEH02 — Zipf first-person scooter videos
- Source: https://huggingface.co/datasets/1sankalp/zipf
- Dataset card describes first-person scooter footage from Indian cities, about one minute per video, 1280×720, with faces and plates pixelated; public sample declares CC BY-NC 4.0. Commercial use/full dataset requires separate access by request.
- Decision: HOLD only for a separately granted no-cost commercial license covering exact files. Public CC BY-NC sample is NOT approved for PUI89 commercial training. If commercial permission requires payment, subscription, or purchase, REJECT under PUI89 resource policy.
- Topic fit: P09/P10 road hazards and P12 two-wheeler temporal state, if commercial rights are obtained.

## Flood leads

### FLOOD01 — STURM-FloodDepth
- Source: https://github.com/STURM-WEO/STURM-FloodDepth
- Repository states CC BY-NC-SA 4.0. This is non-commercial and incompatible with PUI89 commercial training unless a separate commercial grant is obtained.
- Decision: HOLD pending a separate no-cost commercial grant; otherwise REJECT. No paid license/purchase is authorized.
- Topic fit: P11 concept/reference research only while held; do not train on NC assets.

### FLOOD02 — Flood-depth images of vehicles (December 2026 paper)
- Source: https://www.sciencedirect.com/science/article/pii/S2212420926005534
- Article describes 13,752 synthetic renderings across viewpoints/depths plus two datasets of 200 images each for synthetic and real-world evaluation. The article is open access under a Creative Commons license, but the exact supplementary data files, their individual license, download route, and underlying real-image rights have not been confirmed.
- Decision: HOLD. Treat renderings as synthetic, not real-world evidence. Investigate the two 200-image sets and their exact rights separately. Do not claim metric depth validation unless independent measured depth references are supplied.
- Topic fit: P11; potential comparison of synthetic and real imagery, with real subset rights independently cleared.

## PUI89-specific constraints
- No Kaggle; no paid services, purchases, paid cloud GPU, or unapproved Actions.
- No China-origin/controlled hardware, cloud/compute/storage, AI models/weights/APIs. A China-captured image/video dataset is not excluded solely due to geography.
- No human annotation and no pseudo-label/model output as ground truth. Ignore/remove externally supplied labels where they conflict with this rule; use deterministic physical/sensor evidence or UNKNOWN.
- Keep test-use and train-use approvals separate and exact-file-specific.

## Next actions
1. Prioritize the Mendeley Coconut Tree Crown archive and inspect exact files, while confirming it contains visible coconut clusters suitable for P02.
2. Verify Roboflow coconut archives and no-cost export terms; retain images only if original image rights and provenance pass.
3. Resolve D²-City per-file privacy/consent and download infrastructure provenance; then consider a small approved package first.
4. Seek a no-cost commercial permission for Zipf only; otherwise reject its NC public sample for PUI89 commercial training.
5. Resolve STURM and the 2026 flood paper's exact supplementary image rights; keep synthetic and real assets separated.
6. For every approved download, record URL, exact file ID, license snapshot, file size, format, SHA-256, quarantine path and malware/integrity scan before any test/train approval.

**Execution status:** This document records source research only. No dataset archive was downloaded; no SHA-256 file hashes exist; no test/train authorization, training run, checkpoint, runtime test, or validation is claimed.