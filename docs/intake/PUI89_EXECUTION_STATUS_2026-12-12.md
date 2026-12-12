# PUI89 Intake / Quarantine / Test / Train / Evaluate — Execution Status
**Date:** 2026-12-12  
**Scope:** Six products × P01–P12 (72 workstreams)

## Implementation in this branch
- Offline single-file quarantine utility: extension allowlist, explicit copy/retention evidence reference, size cap, no-overwrite, SHA-256 during copy, private file modes where supported, JSON receipt; no archive extraction.
- Synthetic unit tests for quarantine validation and integrity controls.
- Offline CPU image-classification baseline with no pretrained weights or network downloads; strict D7/training authorisation, rights, provenance, privacy, annotation, split, size and hash preflight.
- Operational instructions and expanded global dataset discovery batch INT-058–070.

## Execution record
- Quarantine unit-test harness: **6 tests passed** using synthetic fixture bytes in an isolated local test environment.
- Real media files in repository: **0**.
- Real PUI89 files quarantined by this change: **0**.
- Real-data SHA-256 records created by this change: **0**.
- Actual training/evaluation on PUI89 real data: **NOT RUN — BLOCKED** until at least one asset has asset-level D2/D3/D4/D5/D6 approvals and D7 training authorisation.
- Image-classification training script: **IMPLEMENTED, NOT RUN** (no approved manifest/media and PyTorch/Pillow availability not verified).
- Quarantine utility: **IMPLEMENTED AS AN OFFLINE LOCAL CLI, NOT DEPLOYED AS A NETWORK SERVICE**. No secure upload endpoint or persistent server has been deployed.
- GitHub Actions: not added or run.
- Merge/deploy: not performed; this is a Draft PR.

## Important scope limitation
The training runner is a deliberately narrow, from-scratch image-classification baseline. It is not a universal training engine for all 72 workstreams. Detection, segmentation, video tracking, 3D geometry, LiDAR, thermal, sensor fusion, robotics state estimation and vehicle telemetry need task-specific data adapters, labels and metrics. The runner refuses to start without D7-approved asset rows and real file hashes.

## Current acquisition blockers
- Some large datasets require careful sample-size selection; no bulk downloads.
- CC BY-SA requires a legal/downstream obligations review.
- CC BY-ND and CC BY-NC are not promoted to commercial training.
- Some discovery leads have incomplete file-level rights or no verified free access.
- Previously observed runtime DNS failures to Zenodo may still prevent download. If egress fails, continue metadata screening and record the exact error; do not mark a dataset acquired.
- Public availability, open access, repository scripts or a dataset catalogue listing do not by themselves establish commercial AI-training rights.

## Next executable sequence
1. Merge only after Founder review.
2. Run the checked-in unit tests in the approved local environment.
3. Select the smallest D1-approved sample from a candidate with confirmed no-cost access and file-level commercial rights.
4. Receive it through an approved private channel; hash and quarantine.
5. Complete D2–D6 and freeze asset-level splits.
6. Run the image baseline only if the selected task is genuinely image classification and D7 is approved; otherwise build the task-specific runner.
7. Publish a reproducible report separating real-data metrics, synthetic test results, transfer results and product validation.
