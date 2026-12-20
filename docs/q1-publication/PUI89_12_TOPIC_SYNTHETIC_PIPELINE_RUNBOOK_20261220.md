# PUI89 12-Topic Structured Synthetic Dataset Pipeline

## Purpose
This local, dependency-free pipeline connects the existing topic-specific deterministic generators to both the structural validator and the topic-specific semantic audit. It writes one JSONL file per canonical topic plus a SHA-256 manifest.

## Run locally
From the repository root with Python 3.10+:

```bash
python research_tools/generate_audit_12topic_dataset.py generate --count 1200 --seed 8901 --output-dir datasets/synthetic/pui89_12topic_v1
python research_tools/generate_audit_12topic_dataset.py audit --output-dir datasets/synthetic/pui89_12topic_v1
```

Default output is 14,400 records (1,200 per topic). Use `--count 120` for a small smoke run. The generator requires at least 120 records so grouped train/validation/test splits can be populated.

## Outputs
- `C01.jsonl` through `M02.jsonl`: topic-specific records with explicit `SYNTHETIC` data class and group-isolated split.
- `manifest.json`: generator/pipeline versions, seed, counts, split counts, SHA-256, structural and semantic audit outcomes, and evidence limitations.

## Split integrity
All records sharing a `sequence_id` are assigned to the same split. Split assignment is deterministic from SHA-256 of topic and group identifier. The approximate target is 70/15/15; exact counts can vary by group hash.

## Fail-closed behavior
Generation stops if either validator fails or any split is missing. The audit command verifies manifest topic coverage, file hashes, structural and semantic consistency, and group split isolation. Do not edit generated files manually; regenerate from the recorded seed and version instead.

## Label and evidence policy
- No human annotation, manual label correction, or AI pseudo-labels.
- Ground truth comes only from generator state and declared deterministic rules.
- Unsupported ground truth remains `UNKNOWN`.
- Records are structured synthetic values and geometry. This pipeline does not render RGB/video, create CAD/mesh scenes, or capture physical sensor data.
- An audit PASS proves only artifact integrity, label/input consistency, and split isolation under the declared generator rules. It does not prove simulator fidelity, model accuracy, real-world generalization, physical safety, novelty, or Q1 readiness.
- `training_authorized` remains `false`. Model training and physical validation are separate future gates.

## Execution status
The script and tests are committed in the associated draft PR. Tests have not been executed in GitHub Actions. A local run is still required before generated datasets can be treated as verified artifacts.

## Baseline compatibility preflight (no training)
The legacy `synthetic_centroid_baseline.py` expects an older record schema and is not compatible with this pipeline's `topic_code / inputs / ground_truth` records or its `sha256_jsonl / record_count` manifest fields. Do not run that baseline against this dataset until a separately reviewed adapter is implemented.

Run the fail-closed schema and evidence preflight instead:

```bash
python research_tools/preflight_synthetic_baseline.py --dataset-dir datasets/synthetic/pui89_12topic_v1
```

A clean result is intentionally `HOLD_TRAINING_NOT_AUTHORIZED`, not training approval. The preflight checks canonical topic coverage, fixed per-topic filenames (rejecting path traversal and symlink escapes), file hashes/counts, topic-specific GT target identity, KNOWN/UNKNOWN semantics, all no-human-annotation/no-manual-correction/no-pseudo-label/no-AI-prediction-as-GT flags, the manifest label policy, and group-isolated train/validation/test splits. It never fits a model. The manifest must retain `training_authorized: false`; any future training requires a separate explicit approval gate.
