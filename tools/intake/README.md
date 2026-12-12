# PUI89 Intake / Annotation / Training Gate Toolkit

This toolkit validates file/subset-level evidence and experiment manifests. It does not grant licenses, download datasets, annotate media, or claim real-data results.

## Per-asset / per-subset decisions
Statuses are independent and must be recorded per asset and subset:
- FREE-ACCESS-ONLY — accessible, but no reuse permission established.
- QUARANTINE — lawfully acquired/stored; rights pending; non-ML QA only.
- TEST-ONLY — explicitly permitted for evaluation/testing, not training.
- TRAIN-READY — explicit commercial AI training and intended-use permissions plus all gates pass.
- HOLD — evidence missing/conflicting.
- REJECT — unlawful, prohibited, incompatible or unmitigable.

Do not collapse these into a single dataset-level status. A collection can contain different licences and uses. Keep file-level and subset-level manifests. A video, extracted frames, audio, captions, annotations and sensor sidecars may have different rights.

## License handling
CC BY: verify exact asset scope, attribution and all other rights.
CC BY-SA: CONDITIONAL until adaptation/share-alike and model/output obligations are analysed and documented.
CC BY-NC: not eligible for PUI89 commercial training absent separate written commercial permission.
CC BY-ND: no derivatives; do not train or transform unless qualified review/written permission resolves whether the intended processing and outputs are allowed.
Custom/institutional terms: review field-of-use, term, transfer, sublicensing, retention, derivative/model use and product deployment.
A license identifier in a metadata record is not legal clearance.

## Commands
Run tests:
`python -m unittest discover -s tools/intake/tests -v`

Validate a proposed training manifest:
`python tools/intake/intake_pipeline.py path/to/training_manifest.json`

A PASS means only that required fields and declared approvals are present. Human rights/privacy review and Founder approval remain necessary. Do not treat this validator as legal advice or a substitute for evidence.

## Pipeline
DISCOVER → ACCESS CHECK → QUARANTINE → RIGHTS & PRIVACY GATE → ANNOTATE & PREPARE → TRAIN-READY APPROVAL → TRAIN → RUN → TEST → VALIDATE → Q1 EVIDENCE.

No real training can be claimed until real files, hashes, approvals, dataset/model versions, execution logs and metrics are recorded.
