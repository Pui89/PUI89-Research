# PUI89 Intake Kit — Quick Start

## 1. Automated tests (synthetic fixtures only)
Run from repository root:
```bash
python -m unittest discover -s tools/intake/tests -v
```
These tests exercise the offline quarantine utility with synthetic files; they do not validate real-world rights, privacy, labels or product performance.

## 2. Single-file binary quarantine
```bash
python tools/intake/quarantine_binary.py --source /private/inbox/example.jpg --root /private/quarantine --asset-id ASSET-0001 --evidence-ref RIGHTS-REVIEW-001
```
The tool requires a copy/retention evidence reference, allowlists file types, enforces a size cap, refuses overwrite and symlinks, hashes while copying, writes a private JSON receipt, and never extracts archives. It is an offline local CLI, not a deployed network service. Configure OS-level access controls, encrypted storage, malware scanning and backups before production use.

## 3. Manifest validation
```bash
python tools/intake/validate_asset_manifest.py /private/intake.csv --root /private/quarantine
```
A structural PASS is not rights, privacy or training approval.

## 4. CPU image-classification baseline
```bash
python tools/training/train_eval_image_baseline.py --manifest /private/approved_manifest.csv --root /private/quarantine --output /private/runs/run-001 --epochs 5
```
Requires local `torch`, `Pillow`, and `numpy`. Uses random initialization and makes no model-weight downloads. Every row must have `class_label`, D7 PASS, explicit training authorization, commercial rights, verified provenance, privacy review, approved annotations, SHA-256 and TRAIN/VALIDATION/TEST split. This runner is for single-image classification only, not all 72 workstreams.

## 5. Global discovery
- Candidate expansion: `datasets/intake-manifests/PUI89_GLOBAL_DISCOVERY_BATCH_2026-12-12.csv` (INT-058–070).
- Execution status and blockers: `docs/intake/PUI89_EXECUTION_STATUS_2026-12-12.md`.

## Operating boundary
Do not commit raw media, personal data, signatures, credentials or private permissions to Git. No real data is accepted until the Founder approves a private transfer channel. No candidate is training-ready merely because it is listed or downloadable.
