# PUI89 Training Preflight and Execution Status — 2026-12-12

## Current decision

**No training run is authorized or evidenced at this time.** The current global intake queue contains discovery/conditional/hold/reject records, but no dataset manifest has been approved for commercial training. The previously attempted MDDRobots download transferred zero bytes because the runtime could not resolve the Zenodo host. Therefore there are no acquired training files or verified file hashes from that attempt.

The new `scripts/training_preflight.py` is a fail-closed admission check. It validates a signed-off training manifest, exact local files and SHA-256 hashes, asset-level rights/privacy/annotation approvals, group-separated train/validation/test splits, model licence and technology origin. It does **not** download files, install packages, launch training, use a GPU or make network requests.

## Required training manifest

Use a JSON file with:

- `policy: PUI89_TRAINING_APPROVED` and `manifest_status: APPROVED`.
- Product identifier from the six-product allow-list.
- A dated, timezone-aware `experiment_approval` with named reviewer, HTTPS evidence URL and scope `TRAINING_RUN`.
- `training_config`: task, framework, pinned 40-character code revision, primary metric, random seed, epochs and batch size.
- `model`: model name, commercial-compatible code/weight licence, technology-origin country and explicit `china_controlled: false`. Do not use China-origin/China-controlled model weights or technology.
- For each asset: HTTPS source URL, rights holder, exact licence, relative local path, SHA-256, split, independent group ID, rights/privacy/annotation status all `APPROVED`, explicit `training_permission: true`, and a dated asset approval with scope `ASSET_TRAINING`.

**Media origin is deliberately not restricted by country.** China-origin images/videos may be used if the exact media rights, privacy, provenance, annotation and training permissions are approved. This does not permit China-origin or China-controlled technology, models, weights, compute, sensors, robots or hardware.

## Run the preflight

From the repository root:

```bash
python scripts/training_preflight.py --manifest path/to/approved_training_manifest.json --report training_preflight_report.json
```

A successful report is labelled `PREFLIGHT_PASSED_TRAINING_NOT_EXECUTED`. It is not a training result. A failed gate exits with code 2 and lists blockers.

Run dependency-free tests:

```bash
python -m unittest discover -s scripts -p 'test_*.py'
python -m unittest discover -s research_tools -p 'test_*.py'
```

## Training execution remains separately gated

After preflight passes, a product-specific training implementation still needs to be selected and reviewed. Do not treat a preflight pass as permission to execute arbitrary code or to use unapproved compute. The first run should be a small CPU baseline with a fixed seed, frozen train/validation/test manifests, logged environment, training curves, checkpoint hash, evaluation metrics, confidence intervals and failure analysis. Keep the test set sealed until the model and analysis are frozen.

## Status snapshot

| Item | Status |
|---|---|
| Media-origin policy correction in intake code | IMPLEMENTED on feature branch |
| China-origin media test | IMPLEMENTED on feature branch |
| Training manifest preflight | IMPLEMENTED on feature branch |
| Preflight unit tests authored | IMPLEMENTED; execution not yet verified |
| Rights-cleared training assets | 0 verified |
| Approved training manifests | 0 |
| Training runs | 0 |
| Model checkpoints trained by this execution | 0 |
| Product validation | NOT YET VERIFIED |

No Actions workflow was started or re-run. No paid cloud/GPU/API/storage was used. No user laptop is required.
