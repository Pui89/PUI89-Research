# PUI89 Wave 49 — Annotation Structure and Label-Schema Validator

Date: 2026-12-09  
Status: IMPLEMENTED IN DRAFT BRANCH; TESTS ADDED, NOT EXECUTED HERE.

## Changes
- `tools/data_intake/validate_annotations.py`: validates JSONL records against a project-owned task/label schema.
- `data/annotations/PUI89_LABEL_SCHEMA_TEMPLATE.json`: template requiring explicit labels before use.
- `tests/test_annotation_validation.py`: six tests for valid boxes, unknown tasks/labels, invalid geometry, duplicate asset-task entries, malformed JSON, and fail-closed approval.

## Record format
Each JSONL row has `asset_id`, `task`, `label`, and optional normalized `bbox` in `[x1,y1,x2,y2]` format. Boxes must satisfy 0 <= x1 < x2 <= 1 and 0 <= y1 < y2 <= 1. Tasks and allowed labels are controlled by the schema file.

## Run
```bash
python tools/data_intake/validate_annotations.py --annotations labels.jsonl --schema data/annotations/PUI89_LABEL_SCHEMA_TEMPLATE.json --out annotation_report.json
python -m unittest tests.test_annotation_validation -v
```

## Limitations and gates
- The schema file is a TEMPLATE; placeholder labels must be replaced with approved labels.
- Structural checks do not establish that a human annotation matches the image/video.
- No class balance, inter-annotator agreement, rights, provenance, privacy, or task suitability is assessed.
- Both annotation-quality and training approval remain false.
- No real media or annotations were provided or processed; no training/evaluation, download/upload, Actions, merge, or deployment occurred.
