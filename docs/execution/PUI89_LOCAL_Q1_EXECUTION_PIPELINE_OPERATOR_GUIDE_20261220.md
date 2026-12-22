# PUI89 Local Q1 Execution Pipeline — Operator Guide

**Status:** IMPLEMENTED IN SOURCE / TESTS NOT YET EXECUTED.

## Maximum-speed local CPU path

From the repository root:

```bash
python research_tools/run_q1_fasttrack_parallel.py --output-dir runs/pui89_fasttrack_6x12 --count 1200 --seed 8901 --workers 12
```

The pipeline schedules the 12 canonical topics concurrently (one process per topic) and audits all 12 artifacts concurrently. At 1,200 records per topic this is 14,400 deterministic synthetic records, not 72 separately trained models.

- 12 PRIMARY workstreams: one canonical topic artifact for its owner product.
- 60 CROSS_PRODUCT_TRANSFER_SCREEN workstreams: review-only metadata; no dataset assignment, label inheritance or training.
- 72 total evidence-matrix cells across six products.

Use `--workers 1` for serial reference or 2–11 to match local CPU/RAM limits. Twelve processes is the maximum requested parallelism, not a guarantee of maximum throughput on every machine. Generation and audit results remain in canonical topic order.

## Evidence outputs

- `C01.jsonl` through `M02.jsonl`: topic-specific synthetic records.
- `manifest.json`: per-topic record counts, independent seeds, splits, label policy and SHA-256.
- `audit_report.json`: structural, semantic, file-integrity and group-split checks.
- `portfolio_6x12_evidence_matrix.json`: 12 primary assignments and 60 transfer-review-only cells.
- `parallel_execution_report.json`: stages, worker count, runtime, artifact hashes and limitations.

Use a new empty output directory for each run. Existing evidence is never overwritten.

## Guardrails

- No human annotation, manual label correction or AI pseudo-labels. Unsupported ground truth remains UNKNOWN.
- Training remains unauthorized by default. No neural model training, real-data training, cloud/GPU, paid API, Kaggle, GitHub Actions or deployment is initiated by this pipeline.
- A structural/semantic/hash/split PASS verifies only the implemented synthetic invariants. It does not establish simulator fidelity, real-world accuracy, physical validation, novelty, safety or Q1 readiness.
- S02 uses a deterministic analytic signal pilot, not a calibrated quadruped dynamics simulator. All latent source components remain audit-only, outside model inputs.
- Tests must be executed and actual logs recorded before marking TESTED.
