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

## Cross-topic synthetic oracle-leakage controls

Generator version 0.4.0 removes simulator-only answer fields from model-facing
inputs across C02, S02, H02, N01, N02, V02, and M02. These include hidden target
coordinates/range/residuals, separated simulator vibration components, latent
home-hazard state, injected handling-event labels, latent vehicle-risk score,
and true scooter dynamics/fault metadata. The observable sensor channels remain
in inputs; simulator-derived targets remain in ground truth only.

Both structural and semantic validators now reject the declared forbidden
simulator-oracle input fields. Regression tests generate 1,000 records for each
of the 12 topics and check structural and semantic consistency, alongside the
existing N02 residual and sensor-fault abstention checks.

This is an input/label separation control for the current synthetic generators.
It does not establish realistic sensor physics, model performance, or physical
validity. Tests remain **NOT YET RUN** until an actual execution log is recorded.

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

