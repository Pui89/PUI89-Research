# PUI89 Wave 48 — Leakage-Resistant Grouped Split Planner

Date: 2026-12-09  
Status: IMPLEMENTED IN DRAFT BRANCH; TESTS ADDED, NOT EXECUTED HERE.

## Why this matters

Random frame-level splitting can put near-duplicate frames from the same
orchard/tree, robot mission, building/room, vehicle drive, or camera session
in both training and evaluation sets. That can inflate evaluation scores.
Wave 48 adds a deterministic group-level assignment tool.

## Files

- `tools/training/grouped_split.py`: pure-Python deterministic planner.
- `tests/test_grouped_split.py`: six unit tests covering group isolation,
  determinism, seed behavior, missing group IDs, duplicate/unsafe paths, and
  fail-closed training approval.

## Input

A JSON manifest with a `files` array. Every entry must have a unique safe
relative `path` and a non-empty `group_id`. Choose group IDs that reflect
the true independent acquisition unit, not arbitrary filenames.

Examples:
- Coconut: orchard + tree or acquisition session.
- Sentinel: mission + route/terrain session.
- AI HOME: building + room + recording session.
- AI NOMAD: environment + route/session.
- SUV: vehicle + drive/test session.
- Scooter: vehicle + ride/test session.

## Run

```bash
python tools/training/grouped_split.py --manifest intake.json --out split_plan.json --seed pui89-v1
python -m unittest tests.test_grouped_split -v
```

Default thresholds are 70% train, 15% validation, 15% test. Assignment is
performed per group using SHA-256; all files with the same group ID remain in
one split. The result is deterministic for a fixed seed and manifest.

## Limitations and gates

- Ratios are thresholds, not guaranteed exact proportions; small group counts
  can yield imbalanced splits or empty splits.
- This planner does not verify that group IDs are truthful or independent.
- It does not balance classes, inspect images/videos, deduplicate perceptually,
  copy data, train models, or calculate metrics.
- It does not review license, commercial rights, provenance, privacy, or
  annotation quality.
- `training_approved` is always false. Existing rights and training gates remain
  mandatory.
- No real dataset was supplied or processed in this wave. No training,
  validation, evaluation, download, upload, merge, or deployment occurred.
