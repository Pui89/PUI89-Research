# PUI89 Real-Data Acquisition — Wave 43
Date: 2026-12-09

## Scope and execution
Read-only expansion of the data register for the six active products and twelve research topics. A new feature branch was created from the Wave 42 intake branch. No main-branch changes, PR, merge, deployment, paid service, cloud GPU, purchase, or GitHub Actions run.

## New source records
- 4 candidate source records added.
- 1 candidate has a licence-level basis for binary intake (Baby Broccoli RGB-D v3); it is not yet downloaded or training-approved.
- 1 coconut-specific candidate (Coconut tree crown) is on hold for asset-level inspection and task-fit review.
- 1 real legged-robot dataset is on hold because CC BY-SA 4.0 obligations require review.
- 1 real construction-site RGB/LiDAR dataset is on hold pending confirmation of uploader authority and underlying asset rights.

## Key findings
1. **Coconut tree crown** — official Mendeley record describes 400 real RGB images of coconut crowns from a commercial plantation and states CC BY 4.0. It is directly coconut-related, but does not provide the four bunch-maturity classes or the exact boom-arm viewpoint required by Coconut Harvest AI.
2. **Baby Broccoli RGB-D v3** — official Mendeley v3 record and associated article state CC BY 4.0. It contains 1,759 paired RGB/depth images (924 daytime, 835 nighttime). Suitable as transferable agricultural RGB-D perception data, not as coconut maturity training data. The 94 dimension annotations are validation/test only.
3. **GrandTour** — official project page reports 150k images, 40k LiDAR point clouds and multimodal legged-robot sensing across 49+ environments. Dataset licence is CC BY-SA 4.0; commercial use is allowed but ShareAlike compatibility must be resolved before proprietary derivative training.
4. **CMAD** — dataset card reports 16,401 real synchronized RGB/LiDAR/pose frames from a live construction site and states CC BY 4.0. Uploader authority and underlying asset rights still need primary verification.

## Binary acquisition result
No binary dataset was downloaded in this execution. A direct HTTPS attempt to the official Mendeley dataset host failed because the execution environment could not resolve the host (DNS failure). Therefore:
- 0 archives downloaded;
- 0 files extracted;
- 0 image/video assets visually inspected;
- 0 hashes or file-integrity checks completed;
- 0 training runs and 0 inference runs.

This is an environment limitation, not a source-side denial. The Baby Broccoli page exposes a Download All control: https://data.mendeley.com/datasets/px5p6zdk6k/3

## Intake decisions
- W43-001 Coconut tree crown: HOLD_ASSET_LEVEL_REVIEW.
- W43-002 Baby Broccoli RGB-D v3: READY_FOR_BINARY_INTAKE_NOT_TRAINING.
- W43-003 GrandTour: HOLD_SHAREALIKE_REVIEW.
- W43-004 CMAD: HOLD_PROVENANCE_AUTHORITY_REVIEW.

No record is marked training-approved. China-origin raw data remains permissible under the user's updated rule; the separate prohibition on China-origin/controlled models, cloud, and hardware remains in force.

## Next hard gate
Obtain the actual archives from their primary source pages (or user upload), then perform archive safety checks, file inventory, SHA-256 manifest, RGB/depth/video pairing, metadata review, corruption checks, duplicate detection, privacy review and sample visual inspection. Only after item-level rights and quality clearance can a specific training subset be approved. Training is not started without the data bytes and a local training environment.
