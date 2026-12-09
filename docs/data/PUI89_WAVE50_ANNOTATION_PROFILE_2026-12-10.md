# PUI89 Wave 50 — Annotation Coverage and Class-Balance Profiler

Date: 2026-12-10  
Status: IMPLEMENTED IN DRAFT BRANCH; TESTS ADDED, NOT EXECUTED.

## Purpose
Profile annotation counts per task and declared class before dataset splitting or model training. The report highlights absent classes and classes below a configurable support threshold.

## Files
- `tools/data_intake/profile_annotation_coverage.py`: dependency-free JSONL profiler.
- `tests/test_annotation_profile.py`: six tests for counts, unique assets, missing classes, low support, malformed records and fail-closed approval.

## Run
```bash
python tools/data_intake/profile_annotation_coverage.py --annotations labels.jsonl --schema data/annotations/PUI89_LABEL_SCHEMA_TEMPLATE.json --out annotation_profile.json --min-class-count 2
python -m unittest tests.test_annotation_profile -v
```

## Interpretation
- `class_counts` counts valid annotation rows, not necessarily independent physical samples.
- `unique_asset_count` counts distinct asset IDs for each task.
- `missing_classes` identifies declared labels with zero valid rows.
- `low_support_classes` identifies labels with positive counts below the configured threshold.
- These statistics do not establish class balance, sample independence, field/site diversity, visual correctness, or representativeness.

## Governance
The tool never sets annotation coverage or training approval to true. Rights, provenance, privacy, task-fit, human visual review, grouped split integrity and Founder approval remain separate gates. No real media or annotation files were processed for this change. No training, evaluation, Actions, paid services, cloud compute, merge or deployment was performed.
