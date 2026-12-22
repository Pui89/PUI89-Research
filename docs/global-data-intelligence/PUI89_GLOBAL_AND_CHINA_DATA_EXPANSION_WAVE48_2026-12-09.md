# PUI89 Global and China-Origin Image/Video Data Expansion — Wave 48
Date: 2026-12-09

## Scope and Founder rule
This wave expands discovery of real images and videos for all six PUI89 products and Shared AI Core. China-origin images, videos, annotations and raw data are eligible for review when the exact asset licence permits commercial ML use and provenance, privacy and integrity checks pass. China-origin/China-controlled AI models, weights, cloud, compute, hardware, sensors, SDKs, robot platforms and technology dependencies remain prohibited.

## New candidates

| Candidate | Evidence reported by source | PUI89 use | Gate |
|---|---|---|---|
| Forest Road Crack Dataset (China) | 1,100 annotated 512×512 crack images; collected with vehicle HD camera and low-altitude UAV; wet, sunny and overcast mountain-road conditions in Hunan | SUV, Scooter, Sentinel, Shared AI Core | **CONDITIONAL PASS — quarantine candidate**; Mendeley record displays CC BY 4.0. Verify archive and whether original videos are included; description confirms curated images but not that videos are distributed. |
| Kled Consumer Dashcam Video (global) | Provider reports 1.2M+ clips, 100+ countries, MP4/MOV, 720p–4K, raw video, ~180 TB | SUV, Scooter, Shared AI Core | **HOLD**; provider states non-exclusive commercial training licence and contributor opt-in, but PUI89 must verify no-cost access, full terms, opt-in evidence, country/asset provenance and privacy. No purchase/subscription/download initiated. |
| CROWD: City Road Observations With Dashcams | 36,204 hours; 10,538 cities; 238 countries/territories; 163M tracked road users; structured deposit and detection/tracking CSVs | SUV, Scooter, Shared AI Core | **HOLD for video training**; CC BY 4.0 covers structured deposit/annotations/derived outputs, not underlying YouTube videos. Do not use footage for training without separate uploader-level rights. Metadata can be evaluated separately after licence review. |

## Rights refinement — CaryaData
The 2026 Scientific Data article states that CaryaData is released under CC BY 4.0 and identifies Zenodo DOI 10.5281/zenodo.18661602. The register status is upgraded from HOLD to **CONDITIONAL PASS — QUARANTINE INTAKE CANDIDATE**. Before training, verify the exact Zenodo version, archive integrity, attribution, image provenance and privacy. It is a Chinese hickory orchard analogue, not coconut imagery or PUI89's four coconut maturity labels.

## Priority actions
1. Screen Forest Road Crack archive first for image integrity, annotation quality and the presence/absence of original video.
2. Seek Kled's complete terms and no-cost access details; do not purchase or subscribe under PUI89 constraints.
3. Keep CROWD footage excluded unless each underlying video has independently verified commercial rights; assess structured metadata separately.
4. Obtain CaryaData from the canonical Zenodo release only after confirming licence/version and complete attribution details.

## Execution status
- New rows added to the global candidate register: 3 (W48-001 to W48-003).
- Existing CaryaData row rights evidence refined; status upgraded to conditional quarantine only.
- Approved datasets for training: **0**.
- Binary files downloaded or ingested: **0**.
- Archive/privacy scans completed: **0**.
- Training/test/validation/evaluation runs: **0**.
- No China-origin model, weights, cloud, compute, hardware, sensor, SDK or robotics platform adopted.
- No purchases, paid services, cloud GPU, GitHub Actions, merge or deployment.
- GitHub contains registers and documentation only; no binary media committed.
- Main branch unchanged; changes remain on the existing Draft PR branch.

## Primary source URLs
- Forest Road Crack Dataset: https://data.mendeley.com/datasets/zz4d79g4dv/1
- Kled Consumer Dashcam Video: https://www.kled.ai/datasets/upload-your-dashcam
- CROWD dataset and licence scope: https://crowd-dataset.github.io/
- CaryaData paper and dataset DOI: https://www.nature.com/articles/s41597-026-07407-9
