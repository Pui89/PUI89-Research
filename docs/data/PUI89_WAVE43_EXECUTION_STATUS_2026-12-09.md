# Wave 43 — Intake/Training Execution Status

Date: 2026-12-09

## Implementation
Added a local ZIP intake utility and a fail-closed training gate:
- `tools/data_intake/intake_rgbd_zip.py`
- `tools/training/training_gate.py`
- `docs/data/LOCAL_DATA_INTAKE_AND_TRAINING_GATE.md`

The intake utility inventories files, computes SHA-256 hashes, rejects ZIP path traversal and symlink entries, and applies an uncompressed-size limit. The gate refuses to pass unless rights, commercial ML permission, provenance, privacy, and training approval are explicitly marked true.

## Execution evidence
- Python syntax compilation: passed.
- CLI help smoke tests: passed.
- Synthetic two-file ZIP inventory smoke test: passed.
- Fail-closed behavior with unapproved manifest: passed (blocked as expected).
- Actual third-party dataset archive: not available in the execution environment.
- Actual image inspection, RGB/depth pair validation, and model training: not run.

## Blocker
No dataset archive was attached in the current conversation. Direct HTTPS access to the official Mendeley host failed with DNS resolution error. The official Mendeley v3 page advertises Download All and CC BY 4.0, but no binary bytes have been acquired. See https://data.mendeley.com/datasets/px5p6zdk6k/3.

## Training decision
No model was trained. Baby Broccoli is not coconut maturity data; its 94 dimension annotations are validation/test only and insufficient for training a deep-learning regression model. It may be evaluated for transferable RGB-D perception only after actual files are obtained and asset-level checks are completed.

No paid services, cloud GPU, purchases, GitHub Actions, main-branch writes, PRs, merges, or deployments were used.
