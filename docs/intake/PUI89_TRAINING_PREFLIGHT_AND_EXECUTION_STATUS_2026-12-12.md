# PUI89 Training Preflight and Execution Status — 2026-12-12

## Current decision

**No real-data training run is authorized or evidenced at this time.** The current global intake queue contains discovery/conditional/hold/reject records, but no dataset manifest has been approved for commercial training. The previously attempted MDDRobots download transferred zero bytes because the runtime could not resolve the Zenodo host. Therefore there are no acquired training files or verified file hashes from that attempt.

The fail-closed preflight validates signed-off manifests, exact local files and SHA-256 hashes, asset-level rights/privacy/annotation approvals, group-separated train/validation/test splits, model licence and technology origin. It does not itself download files, install packages, launch training, use a GPU or make network requests.

## Required training manifest

Use a JSON file with:
- policy: PUI89_TRAINING_APPROVED and manifest_status: APPROVED.
- Product identifier from the six-product allow-list.
- Dated, timezone-aware experiment approval with named reviewer, HTTPS evidence URL and scope TRAINING_RUN.
- Training config: task, framework, pinned 40-character code revision, primary metric, random seed, epochs and batch size.
- Model: model name, commercial-compatible code/weight licence, technology-origin country and explicit china_controlled=false.
- For each asset: HTTPS source URL, rights holder, exact licence, relative local path, SHA-256, split, independent group ID, rights/privacy/annotation statuses all APPROVED, explicit training_permission=true, and dated asset approval with scope ASSET_TRAINING.
- Capture origin and beneficial-owner/control country must be known and non-China. Unknown or China-linked media/rights holders are excluded.

## Run the preflight

python scripts/training_preflight.py --manifest path/to/approved_training_manifest.json --report training_preflight_report.json

A successful report is labelled PREFLIGHT_PASSED_TRAINING_NOT_EXECUTED. It is not a training result. A failed gate exits with code 2 and lists blockers.

## Run dependency-free tests

python -m unittest discover -s scripts -p 'test_*.py'
python -m unittest discover -s research_tools -p 'test_*.py'

## Training execution remains separately gated

After preflight passes, a product-specific training implementation still needs to be selected and reviewed. Do not treat a preflight pass as permission to execute arbitrary code or use unapproved compute. The first run should be a small CPU baseline with a fixed seed, frozen train/validation/test manifests, logged environment, training curves, checkpoint hash, evaluation metrics, confidence intervals and failure analysis. Keep the test set sealed until the model and analysis are frozen.

## Status snapshot

| Item | Status |
|---|---|
| Per-file rights validator | IMPLEMENTED on feature branch |
| China-origin media exclusion | IMPLEMENTED on Wave 73 feature branch; rights-gate suite NOT YET RUN |
| Beneficial-owner country gate for reuse | IMPLEMENTED on Wave 73 feature branch; rights-gate suite NOT YET RUN |
| Training manifest preflight | IMPLEMENTED on feature branch |
| Offline binary quarantine utility | IMPLEMENTED in related Draft PR #90; NOT DEPLOYED |
| Quarantine focused tests in PR #90 | 11/11 PASS in isolated cloud run |
| P01–P12 synthetic numeric smoke | 12/12 routes PASS; 4 test methods PASS |
| Full repository / six-product test suites | NOT YET RUN |
| Rights-cleared training assets | 0 verified |
| Approved training manifests | 0 |
| Training runs | 0 |
| Model checkpoints trained by this execution | 0 |
| Real-data evaluation runs | 0 |
| Product validation | NOT YET VERIFIED |

No GitHub Actions workflow was started or re-run. No paid cloud/GPU/API/storage was used. No user laptop is required. The quarantine and synthetic smoke checks are isolated software tests, not real-data training or deployment.
