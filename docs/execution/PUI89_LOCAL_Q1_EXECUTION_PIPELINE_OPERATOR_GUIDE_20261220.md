# PUI89 Local Q1 Execution Pipeline — Operator Guide

**Status:** IMPLEMENTED IN CODE / TESTS NOT YET EXECUTED.

## Fast path

Generate 1,200 structured synthetic records per topic (14,400 total), then run
the built-in structural, semantic, hash and group-split audit:

```bash
python research_tools/run_q1_local_pipeline.py --output-dir runs/pui89_12topic_local --count 1200 --seed 8901 --workers 12
```

This does not fit a model. It generates the 12 datasets, audits all 12 topic files in parallel,
and records the execution evidence. Generation and audit each use twelve independent CPU
worker processes by default, one per topic;
use `--workers 1` for a serial reference run or `--workers 2` through `11` to
adjust parallelism to the available machine. Each topic has a fixed independent
seed, and outputs are written in canonical topic order. Parallel and serial generation runs with the same count and seed must be byte-identical.
The audit stage also supports `--workers 1` through `12`; its report records the worker
count and topic scheduling plan. Audit findings are collected in manifest order for
reproducible reports.

## Optional classical baseline

Only with explicit acknowledgement to fit a classical model on SYNTHETIC_ONLY
data:

```bash
python research_tools/run_q1_local_pipeline.py --output-dir runs/pui89_12topic_baseline --count 1200 --seed 8901 --authorize-synthetic-baseline
```

This runs the standardized nearest-centroid baseline. It is not deep-learning
training and creates no neural checkpoint. It does not authorize physical
deployment or product use.

## Outputs

- `C01.jsonl` ... `M02.jsonl`: topic-specific structured datasets.
- `manifest.json`: seed, generator version, splits, per-topic SHA-256 and
  explicit training/physical-validation restrictions.
- `audit_report.json`: structural, semantic, integrity and split audit.
- `integrated_baseline_report.json`: only when explicitly authorized.
- `pipeline_execution_report.json`: stage results, environment, artifact
  hashes/sizes, duration, evidence class and limitations.

The runner refuses a non-empty output directory; use a new directory per run.

## Evidence boundaries

A successful run is SYNTHETIC_ONLY. PASS means artifact integrity, deterministic
label/input consistency and scenario-group split isolation under implemented
checks. It does not establish simulator fidelity, physical sensor accuracy,
real-world generalization, novelty, Q1 readiness, safety or product validation.
No human annotation, manual correction or AI pseudo-labels are used. Tests must
be executed and recorded before marking this implementation TESTED.
