# PUI89 Dataset Intake Manifests — Scope and ID Rules

**Updated:** 17 December 2026

## Canonical research identity

All active research dataset intake must use the 12 canonical topic IDs and product ownership in:

- [Canonical 12-Topic Registry](../../docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md)
- [Research Alignment Matrix](../../docs/q1-publication/PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md)
- [Topic Migration and Archive Index](../../docs/q1-publication/PUI89_TOPIC_MIGRATION_AND_ARCHIVE_INDEX_20261217.md)

Active IDs: C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01 and M02.

## Legacy files and identifier semantics

| File | Status | Meaning |
|---|---|---|
| `PUI89_6_PRODUCT_12_TOPIC_DATA_NEEDS_MATRIX_V1.0.csv` | ARCHIVED | Old P01–P12 product-topic map. Every row is marked archived and points to the canonical registry. Do not use for new intake. |
| `PUI89_72_WORKSTREAM_INTAKE_MATRIX_v1.0.csv` | LEGACY GENERIC CAPABILITY MATRIX | Its P01–P12 values mean generic pipeline capability dimensions (detection, segmentation, geometry, temporal, etc.), not the current research-topic IDs. Extra columns explicitly mark this distinction. |
| `PUI89_72_WORKSTREAM_INTAKE_MATRIX_v1.0.csv` workstream IDs | LEGACY | WS-xx-Pxx rows describe generic product/capability intake slots; they are not canonical 72 research workstreams. Use `tools/shared_ai_core/portfolio_12x6.json` for the current 72 product-topic workstreams. |
| `schemas/PUI89_ASSET_INTAKE_v1.0.schema.json` and `tools/intake/validate_asset_manifest.py` | ARCHIVED LEGACY | Accept P01–P12 only. Do not use for active intake; use `schemas/dataset_manifest.schema.json` and `tools/training/validate_dataset_manifest.py`, which enforce canonical topic IDs and product ownership. |

Never infer a one-to-one mapping between legacy P01–P12 values and the active C/S/H/N/V/M IDs. A valid mapping must be derived from each canonical topic's input/output contract, GT source, dataset needs and evaluation protocol.

## Current intake rules

- Use exact file-level commercial-use and AI-training rights, provenance, privacy and SHA-256 evidence.
- Media/dataset origin is assessed separately from restricted technology/model/compute dependencies under the current PUI89 policy.
- No Kaggle, paid resources, unapproved cloud/GPU/API or GitHub Actions.
- No human annotation, manual label correction, expert-created labels or pseudo-labels.
- Permitted GT: deterministic geometry, physics, simulator state, direct sensor measurements and traceable metadata.
- Unsupported targets are UNKNOWN; AI predictions are never ground truth.
- Synthetic, third-party real data and future PUI89 physical sensor data must remain separate evidence classes.
- Dataset discovery, file download, rights approval, GT approval, training approval and model validation are separate gates.

## Canonical topic-level dataset requirements

Use `PUI89_CANONICAL_12_TOPIC_DATA_NEEDS_20261217.csv` for active topic-level modality, calibration, deterministic-GT, grouping/split and rights-gate requirements. It contains one row per canonical topic. The older P01–P12 matrix remains archived and must not be used for new intake.

All 12 current synthetic visual prototypes are schematic fixtures only, not training-ready data. Real-data intake remains NOT DISCOVERED OR RIGHTS APPROVED until individual assets pass the file-level rights, provenance, privacy and SHA-256 gates.


## Canonical task-adapter boundary

`tools/training/task_registry.py` now defines the 12 active topic-specific task contracts, required modalities, primary metrics, deterministic-GT sources and candidate baseline families. All adapters remain `NOT_IMPLEMENTED`; every contract keeps training authorization, human annotation and pseudo-labels disabled.

Run the metadata-only contract smoke check with:

```bash
python -m tools.training.run_canonical_task_contract_smoke
```

This check verifies contract presence only. It does not generate training data, train a model, compute accuracy or validate research performance. The old P01–P12 numeric smoke-trainer is retired and its compatibility entry point now delegates to this contract-only check.

## Current machine-readable source

`tools/shared_ai_core/portfolio_12x6.json` is the current 12-topic / 72-workstream portfolio index. Validate its identity consistency with:

```bash
python tools/shared_ai_core/validate_canonical_topic_registry.py
```

This is a metadata consistency check only. It does not approve data rights, validate GT physics, run training or establish research novelty.


The intake helper now accepts canonical topic IDs only (`C01`, `C02`, `S01`, `S02`, `H01`, `H02`, `N01`, `N02`, `V01`, `V02`, `M01`, `M02`). Its output writes canonical `topic_id` and a matching deprecated `workstream_id` compatibility alias; the validator rejects mismatches. `--workstream-id` is a deprecated CLI alias. P01–P12 are rejected by the active helper and validator.

## Approval and legacy schema migration

- Historical founder D7 approvals using IDs such as `PR01-P01` do not automatically authorize a migrated canonical topic workstream. A new approval must explicitly identify the current canonical workstream after D2–D6 and model-readiness checks.
- Legacy manifest fields `d5_annotation` and `annotation_version` are retained for compatibility. They may only represent deterministic Ground Truth provenance/generator validation under current policy; they do not authorize human annotation, manual label correction or pseudo-labels.
