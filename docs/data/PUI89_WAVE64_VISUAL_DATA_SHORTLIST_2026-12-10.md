# PUI89 Wave 64 — Commercial-use visual data shortlist
**Date:** 2026-12-10  
**Status:** IMPLEMENTED IN FEATURE BRANCH; NO DATA DOWNLOADED

## Objective
Prioritize real visual data for the six-product portfolio and explicitly separate commercial-use candidates from non-commercial or gated sources. This is a source-screening shortlist, not a dataset acquisition or training report.

## Shortlist
| Candidate | Relevant products | Preliminary status | Key issue |
|---|---|---|---|
| GrandTour / ANYmal-D | Sentinel; NOMAD transfer | CONDITIONAL-HOLD | CC BY-SA 4.0: legal review of ShareAlike and exact release terms |
| MDDRobots | AI HOME; NOMAD transfer | CONDITIONAL-HOLD | Confirm exact Zenodo record/package licence; privacy inspection |
| Realsee3D | AI HOME; NOMAD transfer | HOLD | Commercial use requires separate licensing; gated agreement |
| ZipF scooter footage | Scooter; SUV transfer | REJECT for commercial training | CC BY-NC 4.0; separate commercial licence required |
| Coconut visual corpus | Coconut | GAP | No newly verified commercial image/video archive |
| Indi2Go | SUV; Scooter | HOLD | Exact dataset rights remain unverified |

## Sources and evidence
- GrandTour official site reports 150k images, 40k LiDAR point clouds, 49+ environments and CC BY-SA 4.0, with commercial use permitted subject to the licence terms. ShareAlike implications and the exact release must be reviewed before use: https://grandtour.leggedrobotics.com/
- MDDRobots paper reports 89,550 RGB images, 20 ZIP folders, 34.3 GB and CC BY 4.0; it reports manual face blurring where people appear. The exact Zenodo record and archive-level terms still need to be confirmed: https://www.nature.com/articles/s41597-025-05124-3
- Realsee3D requires a Data Usage Agreement and states commercial use requires separate licensing: https://dataset.realsee.ai/
- ZipF sample is labelled CC BY-NC 4.0; excluded from PUI89 commercial training absent a separate written commercial grant: https://huggingface.co/datasets/1sankalp/zipf
- Indi2Go rights remain unverified: https://arxiv.org/abs/2611.35802

## Portfolio implications
- Sentinel has a promising real quadruped multimodal candidate in GrandTour, but its ShareAlike terms need review.
- AI HOME/NOMAD have a promising indoor RGB candidate in MDDRobots, pending exact archive and privacy checks.
- Coconut remains a critical visual-data gap: target labels must match PUI89's four maturity stages and bunch-level localization, not generic fruit classes.
- SUV/Scooter still lack a rights-cleared real-road video corpus in this shortlist. ZipF is not commercially usable under the stated NC licence.

## Run shortlist validator
```bash
python tools/data_intake/validate_visual_data_shortlist.py \
  --input datasets/intake-manifests/PUI89_WAVE64_VISUAL_DATA_SHORTLIST.csv \
  --out visual_data_screening_report.json
```

The validator checks manifest completeness and dispositions. It does not download files, infer rights, authorize data acquisition or approve training.

## Evidence boundary
Three tests are authored but not run. No images, videos, depth files or point clouds were downloaded or inspected. No commercial rights were granted or independently confirmed beyond the cited publisher statements. No training, testing, validation or evaluation was performed. No paid service, cloud GPU, GitHub Actions, merge or deployment.
