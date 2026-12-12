# PUI89 Wave 68 — Intake review and 12-route synthetic training run
**Date:** 2026-12-12  
**Status:** Source-level intake refinement completed; synthetic-only trainer executed locally.

## Intake findings
- INT-041 Apple orchard: the official Mendeley V3 page states CC BY 4.0, describes 1,124 original images and 1,406 annotated-image records/instances in its detailed description, and explains the non-additive stage totals. This is not an unexplained arithmetic error. Keep CONDITIONAL pending exact downloadable-file inventory, revision pinning, attribution record, privacy/provenance review and sample integrity checks. China-origin media is permitted under the current media exception; China-origin AI technology and dependencies remain excluded.
- INT-042 DROID: official documentation describes a 100-episode RLDS debugging sample at about 2 GB; full RLDS is about 1.7 TB and raw stereo release is much larger. Do not download wholesale. Keep CONDITIONAL pending authoritative dataset-level rights scope, exact sample file list/bytes, privacy and component review. A paper's open-access licence alone is not enough to clear all media files.
- INT-043 Fruits-360 remains HOLD until conflicting CC BY vs CC BY-SA statements are resolved by the rights holder.
- INT-044 Oranges in the Field remains REJECT due to CC BY-NC 3.0.

## Implemented training runner repair
The prior `run_all_synthetic_smoke.py` imported two files that were absent from the repository (`multitask_baseline_trainer.py` and `pui89_task_baselines.json`). This wave adds both and corrects the runner's per-route error handling. The trainer is standard-library-only and fits deterministic logistic/linear baselines over generated numeric vectors. It uses train split only and reports validation/test metrics separately.

## Actual local run
Command: `python -m unittest -v` and `python run_all_synthetic_smoke.py`.

- Unit tests: **3 passed, 0 failed**.
- Workstream routes: **12 passed, 0 failed** (P01–P12).
- Samples per route: 20 synthetic train / 6 synthetic validation / 6 synthetic test.
- Classification routes: 8; test accuracy and macro-F1 1.0 on the deliberately separable synthetic fixture.
- Regression routes: 4; test MAE 0.015930 and RMSE 0.018249 on the generated linear fixture.
- Model types: synthetic logistic regression and synthetic linear regression.
- No model weights are represented as real perception models; no image/video/depth/LiDAR/IMU/vehicle media were used.

## Critical status boundary
- Real-world media downloaded/ingested: **0** in this run.
- Rights-cleared PUI89 training datasets: **0**.
- Real-data model training runs: **0**.
- Real-data tests/evaluation/product validation: **0**.
- Training authorization for INT-041–INT-044: **NO**.
- Synthetic smoke results validate only Python training-route wiring and metric generation; they do not validate any PUI89 product, safety capability or research claim.
- No paid compute, cloud GPU, GitHub Actions or external data transfer was used.

## Portfolio intake queue snapshot
The current main-branch global intake queue was rechecked after the Wave 67 merge: it contains **47 candidate rows**, with IDs through INT-051. INT-045–INT-051 were already present in main at this check and were not duplicated by this wave. Their own individual decisions and blockers remain as recorded in the queue; this report does not change their download or training authorization.
