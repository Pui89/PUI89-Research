# Section 1 — Integrity-Gated Experiment Plan Compiler

**Status:** IMPLEMENTED ON FEATURE BRANCH; runtime tests NOT YET VERIFIED.  
**Scope:** all 12 Section 1 topics / 6 products; local, deterministic and zero-cost.

## Implementation

`src/pui89_core/section1_experiment_plan.py` adds two operations:

1. `audit_synthetic_portfolio()` verifies all 12 topic folders, manifest and JSONL SHA-256 digests, record IDs/counts, canonical topic identity, frozen split coverage and pairwise record/group isolation.
2. `compile_section1_experiment_plan()` refuses to proceed if the integrity audit fails, then compiles deterministic run IDs for every protocol baseline and ablation factor.

## Run

```bash
python -m pui89_core.section1_portfolio --output-dir artifacts/section1_portfolio --records-per-topic 300 --seed 89
python -m pui89_core.section1_experiment_plan --portfolio-dir artifacts/section1_portfolio --output artifacts/section1_experiment_plan.json
```

## What is and is not produced

The plan contains each topic's unit, estimand, ground-truth source, baseline names, ablation factors, required metrics and prohibited claims. It includes stable experiment IDs derived from the frozen dataset fingerprint and protocol. Every run is marked `NOT_RUN`; results remain null.

This is an executable planning and integrity gate, not a baseline evaluator. It does not fit models, tune hyperparameters, calculate performance, authorize training, establish novelty, or validate physical systems. Runtime tests and generated artifacts remain NOT YET VERIFIED until actually run.
