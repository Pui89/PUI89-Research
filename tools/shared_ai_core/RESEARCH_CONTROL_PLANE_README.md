# PUI89 Shared AI Core — research control plane

This module integrates the existing synthetic vertical slice and shared runtime with
portfolio-specific research specifications, dataset admission checks and an append-only
evidence ledger. It uses only the Python standard library plus the existing
`tools.shared_ai_core.shared_runtime` module.

## Run from repository root

```bash
python -m tools.shared_ai_core.research_control_plane audit
python -m tools.shared_ai_core.research_control_plane admit-manifest --manifest path/to/manifest.json --dataset-root path/to/dataset
python -m tools.shared_ai_core.research_control_plane verify-ledger --ledger path/to/evidence.jsonl
python -m unittest tools.shared_ai_core.test_research_control_plane -v
```

## What is implemented

- Twelve topic-specific profiles: automatic ground-truth source, input modalities,
  leakage-resistant split unit, metrics and unknown-state policy.
- Six-product / 12-topic / 72-workstream portfolio audit.
- Dataset manifest admission: commercial-use rights, AI-training rights, licence
  identifier, privacy, provenance, origin/control review, file inventory, SHA-256
  syntax and optional local file hash verification.
- Hash-chained evidence ledger with sequential status progression:
  `PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED`.
- Evidence requirements at each stage; status skipping is rejected and tampering is
  detected.

## Dataset manifest example

```json
{
  "schema_version": 1,
  "dataset_id": "dataset-001",
  "source_name": "Publisher or owner",
  "source_url": "https://example.org/dataset",
  "data_origin": "Country or region",
  "asset_type": "dataset",
  "rights": {
    "commercial_use": true,
    "ai_training": true,
    "license_identifier": "Exact licence and version"
  },
  "privacy_review": "APPROVED",
  "provenance_review": "APPROVED",
  "origin_control_review": "APPROVED",
  "files": [
    {"path": "images/frame001.png", "sha256": "64 lowercase hex characters", "size_bytes": 12345}
  ]
}
```

The example is a schema illustration, not an approved real dataset. A China-origin
image/video/raw dataset is not automatically excluded: it may pass only after the
same file-level rights, privacy, provenance and origin/control review. China-origin
or China-controlled models/weights, hardware/sensors/robotics/compute, cloud and
platform dependencies remain excluded by PUI89 policy.

## Important boundaries

- A manifest PASS means supplied metadata and, when requested, local hashes passed
  software checks. It is not legal advice and does not itself authorize training.
- `training_authorized` is always false. The existing runtime training preflight
  remains a separate manual gate and does not launch training.
- The evidence ledger records claims and hashes; it does not independently verify
  that a paper, licence, test, checkpoint or validation report is truthful.
- Topic profiles specify research design; they do not prove novelty or results.
- No human annotation, pseudo-labels or model-prediction ground truth are allowed.
- Unsupported or unobservable targets remain `UNKNOWN`.
- No paid APIs, paid cloud/GPU, purchases, Kaggle or unapproved GitHub Actions.
- No physical actuator, vehicle, robot or product is controlled by this software.

## Status

Code and tests are committed. **Execution of these new tests is NOT YET VERIFIED.**
No dataset has been admitted, no training has been run, no model checkpoint has been
created, and no product has been physically validated by this control-plane change.
