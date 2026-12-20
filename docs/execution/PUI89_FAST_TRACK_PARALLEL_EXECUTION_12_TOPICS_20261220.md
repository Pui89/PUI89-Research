# PUI89 Fast-Track Parallel Execution — 12 Topics × 6 Products

**Status:** IMPLEMENTED IN BRANCH; tests and full execution NOT YET VERIFIED.  
**Scope:** 12 canonical topic generators; 6 product portfolios; 72 independently tracked product-topic cells.  
**Compute:** local CPU only; process parallelism bounded by 12 workers and available machine resources.

## One-command execution

From the repository root:

```bash
python research_tools/run_q1_fasttrack_parallel.py --output-dir runs/pui89_fasttrack_6x12 --count 1200 --workers 12 --seed 8901
```

This produces 14,400 structured synthetic records across the 12 canonical topics, runs structural/semantic/hash/group-split audits, and writes the 6×12 evidence matrix. The 72 cells are **not** 72 independent training jobs:

- **12 PRIMARY cells:** one canonical topic artifact per topic, assigned only to its canonical owner product.
- **60 CROSS_PRODUCT_TRANSFER_SCREEN cells:** metadata-only transfer review lanes. They do not receive dataset assignment, inherit labels/ground truth, or start training.

The 6×12 matrix checks that every product has exactly two canonical primary topics. It records transfer-review requirements for feature/task compatibility, domain/sensor gaps, new deterministic ground truth, and rights/privacy/provenance.

## Optional synthetic classical baseline

Only if explicitly intended, append:

```bash
python research_tools/run_q1_fasttrack_parallel.py --output-dir runs/pui89_fasttrack_6x12_baseline --count 1200 --workers 12 --seed 8901 --authorize-synthetic-baseline
```

This fits a nearest-centroid classical baseline per topic on SYNTHETIC_ONLY data. It is not deep-learning training and creates no neural checkpoint. Use a separate, empty output directory for each run; existing evidence is never overwritten.

## Evidence outputs

- `C01.jsonl` through `M02.jsonl`: topic-specific synthetic records.
- `manifest.json`: per-topic record counts, deterministic seeds, split metadata, SHA-256 and label policy.
- `audit_report.json`: structural, semantic, file-hash and scenario-group split audit.
- `portfolio_6x12_evidence_matrix.json`: all 72 product-topic cells, 12 primary artifact assignments and 60 unassigned transfer screens.
- `parallel_execution_report.json`: stages, runtime, worker count, artifact SHA-256 inventory, 6×12 coverage and limitations.
- Optional `integrated_baseline_report.json`: synthetic-only classical baseline results.

## Evidence and safety boundaries

- No human annotation, manual label correction or AI pseudo-labels; unsupported ground truth remains UNKNOWN.
- No network dataset downloads, paid APIs, cloud/GPU, package installation, Kaggle, GitHub Actions or deployment.
- Training remains unauthorized by default. The optional classical baseline flag only acknowledges synthetic fitting; it does not authorize real-data/model training.
- Cross-product cells are transfer-review records only. No automatic reuse of labels, ground truth, sensor assumptions or validation.
- Structured procedural records are not rendered RGB/video, CAD/mesh, physical sensor captures or simulator-fidelity evidence.
- Synthetic metrics are not real-world accuracy, physical validation, product safety evidence, novelty clearance or Q1 readiness.
- Tests are added but must be executed and logged before marking TESTED.

## N02 synthetic input/ground-truth separation

N02 generator version 0.3.0 keeps simulator-only degradation parameters and true
simulator temperature out of model inputs. The model-facing inputs contain only
operational observations and declared healthy-reference calibration values.
The hidden injected degradation state remains available only as synthetic ground
truth. The thermal residual is a target/evaluation value, not an input feature.
Faulty or stale temperature telemetry produces `UNKNOWN` ground truth.

The invariant suite includes a 1,000-record N02 regression check for forbidden
oracle fields, residual consistency, and fault/staleness abstention. This test is
implemented but remains **NOT YET RUN** until an actual local test log is recorded.

## Fast-track invariant test suite

A focused unittest suite is provided at `tests/test_fasttrack_12x6.py`. It checks:
- Exactly 12 topic IDs across six canonical product owners, with two primary topics per product.
- Deterministic synthetic generation and the prohibition on human labels, manual correction and AI pseudo-labels.
- Topic-level structural and semantic consistency, including the `UNKNOWN`/null-value contract.
- SHA-256 integrity metadata and scenario-group train/validation/test split coverage.
- Exactly 72 portfolio cells: 12 primary owner assignments and 60 transfer-review-only cells. Transfer cells must remain unassigned, must not inherit ground truth, and must not authorize training.

Run from the repository root:

```bash
python -m unittest discover -s tests -p "test_fasttrack_12x6.py" -v
```

**Evidence status:** test source is implemented; execution status remains **NOT YET RUN** until an actual test log is recorded. Passing tests only verify the listed software invariants; they do not establish physical fidelity, novelty, real-world performance, product safety, or Q1 readiness.
