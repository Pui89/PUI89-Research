# PUI89 Shared AI Core — Eight-Stage Model Training Path

**Scope:** 6 products × 12 perception topics = 72 workstreams.  
**Controller:** `tools/shared_ai_core/eight_stage_pipeline.py`

This is the portfolio's common workflow contract. It is deliberately fail-closed and offline-first. It records evidence and prevents a stage from being marked complete without required evidence. It does not imply that data was downloaded, experts reviewed labels, models were trained, inference ran, or evaluation passed.

## Eight stages

| Stage | Required evidence | Exit condition |
|---|---|---|
| 1. Discover | Official source URL/title/owner and capture country | Candidate recorded; no data copied |
| 2. Preview | Preview reference, metadata reference, machine-readable source-quality report | Technical preview checks PASS; no manual per-image labeling |
| 3. Rights Gate | License, separate commercial-use and AI-training evidence, adaptation rights, reviewer | Explicit human PASS for commercial AI training |
| 4. Intake | Quarantine manifest/path, SHA-256, intake receipt | Copy allowed by source terms; actual bytes hashed in private quarantine |
| 5. Automatic Labels | Versioned label manifest, approved source type, provenance, validation report, UNKNOWN/ABSTAIN policy, independent evaluation reference | Only the five approved automatic evidence sources; zero human annotation and zero pseudo-labels |
| 6. Train | Successful D2–D6 preflight, approved weights, registered trainer, run ID, compute profile | CPU or approved local accelerator; no paid compute or prohibited technology dependencies |
| 7. Inference | Verified checkpoint, held-out TEST/EXTERNAL_TEST data, run ID | Predictions recorded on data not used for training |
| 8. Evaluation | Topic-specific metrics, evaluator, decision and limitations | Reported per workstream; PASS/CONDITIONAL/HOLD/FAIL retained |

### Rights and data rules

- A free download is not evidence of commercial or AI-training permission.
- A license label alone is not legal review. Rights evidence must cover the actual files/subsets, commercial use, AI training, processing/adaptation, and redistribution obligations.
- Previewing a source is not permission to retain it. Intake requires explicit quarantine-copy permission.
- All real media stays outside Git in private quarantine. Git stores code, schemas, manifests without raw media, and evidence references.
- Media origin (including China-origin imagery/video) is recorded for provenance and is not automatically rejected. China-origin or China-controlled technology, model weights, hardware, sensors, SDKs, and compute dependencies remain prohibited under PUI89 policy.
- No paid APIs, cloud GPUs, subscriptions, purchases, Kaggle, or unapproved GitHub Actions.

### CPU-first execution

The workflow can prepare and validate metadata, local files, automatic-label manifests, and CPU smoke runs. Full model training may require substantial RAM, storage, or accelerators. Do not silently fall back to paid cloud compute. If CPU resources are insufficient, record the run as BLOCKED and request an approved local-resource plan.

### Commands

Create the 72-workstream stage matrix:

```bash
python tools/shared_ai_core/eight_stage_pipeline.py plan --out reports/shared_ai_core/PUI89_72_WORKSTREAM_8_STAGE_MATRIX.csv
```

Initialize a private state file for one workstream:

```bash
python tools/shared_ai_core/eight_stage_pipeline.py init --workstream PR01-P01 --state ~/pui89-quarantine/workflows/PR01-P01.json
```

Record one stage only after the evidence JSON is complete:

```bash
python tools/shared_ai_core/eight_stage_pipeline.py advance --state ~/pui89-quarantine/workflows/PR01-P01.json --stage Discover --evidence discover.json
python tools/shared_ai_core/eight_stage_pipeline.py status --state ~/pui89-quarantine/workflows/PR01-P01.json
```

Repeat in strict order for Preview, Rights Gate, Intake, Automatic Labels, Train, Inference, and Evaluation. Each evidence JSON is a record of reviewed evidence, not a substitute for the underlying source documents. The controller refuses to skip stages.

### Integration boundaries

- **Discover / Preview:** use official-source candidate registers and metadata-only source probes; do not scrape or download before rights screening.
- **Rights Gate:** retain file/subset-specific rights evidence and human decision.
- **Intake:** use the existing `intake_pipeline.py` / official-source acquisition scripts only after quarantine-copy permission is recorded; hash actual bytes and keep files outside Git.
- **Automatic Labels:** use only sensor-derived direct measurements, calibrated geometry, deterministic versioned rules, physics-based equations/constraints, or traceable metadata-based reference records. Reject human-created labels and pseudo-labels. Preserve provenance, generator/version, configuration, uncertainty, and UNKNOWN/ABSTAIN. Keep evaluation references independent from label generation.
- **Train:** run the exact D2–D7 training preflight with the private quarantine root and Founder D7 approval record; approved model weights and registered adapter/trainer are mandatory.
- **Inference:** use the verified checkpoint against held-out TEST or EXTERNAL_TEST assets.
- **Evaluation:** use topic-specific evaluators and publish limitations, split, sample counts, metrics, and reproducibility metadata per workstream.

## Current execution status

The workflow controller is source-implemented in this branch. It has **not** been runtime-tested in this environment. No new data was downloaded, no labels were generated, no training/inference/evaluation was executed, and no weights were approved by this change. PR review and local runtime verification are still required.
