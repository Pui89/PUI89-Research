# PUI89 Global Real-World Media Intake — Wave 67
**Date:** 2026-12-12  
**Scope:** Six products × 12 Q1 research topics; source discovery and rights-gated intake.

## Objective
Expand the global candidate queue with source-level evidence for real-world images, videos and sensor recordings. This wave applies the current policy distinction:
- Real-world media originating in China may be considered as data, subject to exact-file rights, provenance, privacy and zero-cost checks.
- China-origin or China-controlled AI technology, models/weights, software/tools, cloud/compute, hardware, sensors, robots and required dependencies remain excluded.
- Commercial AI/ML training rights must be explicit and compatible. A public download or open-access paper is not sufficient.
- No paid purchases, subscriptions, samples, APIs, cloud/GPU, sales outreach or Kaggle.
- Discovery, metadata intake, lawful quarantine, annotation, training, evaluation and validation are separate gates.

## New queue entries

| ID | Candidate | Decision | Why / next action |
|---|---|---|---|
| INT-041 | Multi-Stage Apple Orchard Dataset (China) | CONDITIONAL | Official Mendeley v3 record states CC BY 4.0 and describes natural orchard maturity stages. Resolve 1,124 original vs 1,406 annotated-image count, inspect exact archive/files/size and provenance. China-origin media exception applies. Transfer-only for coconut; it is not coconut bunch ground truth. |
| INT-042 | DROID | CONDITIONAL | Original RSS 2024 paper states CC BY 4.0; official project page reports 76k trajectories / 350 hours / 564 scenes. Pin release, exact file scope and sample bytes; consider only a small 100-episode sample, never the multi-terabyte corpus wholesale. |
| INT-043 | Fruits-360 v7 | HOLD | Mendeley record conflicts: description says CC BY-SA 4.0, licence panel says CC BY 4.0. No copy until rights holder resolves which terms govern. Also 100×100 isolated-object images are transfer-only. |
| INT-044 | Oranges in the Field | REJECT | Official Mendeley record states CC BY-NC 3.0, incompatible with commercial-use-only policy. Do not download or train. |

## Source evidence
1. Apple orchard dataset, Mendeley v3, DOI 10.17632/gfcmdbvw65.3: https://data.mendeley.com/datasets/gfcmdbvw65/3
2. DROID official project page: https://droid-dataset.github.io/ ; RSS 2024 paper DOI 10.15607/RSS.2024.XX.120
3. Fruits-360 Mendeley v7: https://data.mendeley.com/datasets/rp73yg93n8/7
4. Oranges in the Field Mendeley v1: https://data.mendeley.com/datasets/93f32zgkxz/1

## Intake execution status
- Four candidate metadata records added to the global queue on this feature branch; no candidate was marked training-approved.
- Download authorization: NO for all four candidates in this wave.
- Training authorization: NO for all four candidates.
- No binary media downloaded, copied, extracted, hashed, decoded or inspected.
- No annotations, training, model tests, evaluation, external validation or product validation performed.
- Runtime outbound DNS is unavailable in this environment (the MDDRobots attempt is separately recorded in PR #81). Do not claim acquisition succeeded.
- Existing Mendeley ZIP downloader can be reused after exact file inventory/size and lawful sample route are verified; run outside Git and record a SHA-256 receipt.
- No GitHub Actions, paid services, cloud GPU, main-branch modification, merge or deployment.

## Next execution gates
1. Retrieve exact Mendeley v3 file inventory and archive size for INT-041; resolve count and rights scope.
2. Pin DROID's original CC BY 4.0 release and identify the smallest lawful sample with exact byte size.
3. Keep INT-043 blocked until licence conflict is resolved.
4. Keep INT-044 rejected unless a new commercial-use grant is issued by the rights holder.
5. Only after sample transfer: quarantine outside Git, SHA-256, archive safety scan, decode/quality/privacy audit, provenance receipt, duplicate/leakage checks, then separate human approval for annotation and training.
