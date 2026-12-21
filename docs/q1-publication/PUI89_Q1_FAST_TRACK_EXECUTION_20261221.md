# PUI89 Q1 Fast-Track Execution — 21 December 2026

**Status:** IMPLEMENTED IN REVIEW BRANCH / NOT YET EXECUTED  
**Portfolio:** 6 products × 12 canonical topics × 72 product-topic workstreams  
**Evidence mode:** synthetic-first; physical evidence is separate  
**Cost policy:** local CPU / zero-cost resources only

## Purpose

Coordinate the existing governance preflight, dossier-structure validator, 72-workstream plan and evidence screen, and five independent synthetic replicates for all 12 canonical topics. The runner is designed to keep the total CPU worker budget bounded instead of multiplying 12 workers by five seeds.

## Run commands

From the repository root:

```bash
# 1. Governance, dossier, 72-workstream plan/screen only
python research_tools/run_q1_portfolio.py --plan-only

# 2. Full five-seed synthetic generation and audits; total CPU worker budget 12
python research_tools/run_q1_portfolio.py --workers 12

# 3. Optional: explicitly authorize classical baselines on SYNTHETIC_ONLY records
python research_tools/run_q1_portfolio.py --workers 12 --authorize-synthetic-baseline
```

Default seeds: 8901, 18901, 28901, 38901, 48901. Default generation target: 1,200 records per topic per seed, or 72,000 structured synthetic records across five seeds. This is a target, not a claim that generation has occurred.

## Parallelism model

- Two independent preflight checks run concurrently: governance and Q1 dossier structure.
- The 72-workstream plan and 72-workstream evidence screen run concurrently with five-seed generation.
- The five seed jobs share one total CPU worker budget. With 12 workers and five seeds, the allocation is 3, 3, 2, 2, 2; with fewer workers, seed jobs are queued so active CPU workers do not exceed the budget.
- Each seed runs the existing parallel 12-topic generator/auditor and emits its own 6×12 evidence matrix.
- Each seed produces 12 primary topic artifacts. The other 60 product-topic cells are transfer-screen records, not additional datasets or completed transfer experiments.

## Evidence and research safeguards

- No human annotation, manual label correction, or AI pseudo-labels.
- AI predictions are never ground truth. Unsupported cases remain UNKNOWN.
- Synthetic and physical ground truth are reported separately.
- Dataset hashes, structural/semantic checks, and scenario-group split isolation are retained.
- Classical baselines are optional and require the explicit flag; any such scores measure agreement with synthetic generator labels only.
- Deep-learning training, real-world evaluation, and physical validation are not performed by this orchestrator.
- A successful synthetic run is not evidence of novelty, simulator fidelity, sim-to-real transfer, product safety, or Q1 readiness.

## Q1 evidence gates

Each topic remains blocked from submission until the following are supported by reviewable artifacts:

1. Reproducible systematic literature search and inclusion/exclusion log.
2. Claim-level closest-work novelty comparison and patent/literature screening.
3. Pre-registered research question, hypotheses, and primary endpoint.
4. Rights, provenance, privacy, origin, and SHA-256 clearance for every external asset.
5. Versioned deterministic ground truth plus an independent reference method.
6. Grouped train/validation/locked-test split with leakage audit.
7. Transparent classical and strongest feasible eligible baselines.
8. At least five independent seeds, confidence intervals, effect sizes, and corrected confirmatory comparisons.
9. Ablations, counterfactual shifts, OOD/fault tests, failure analysis, and limitations.
10. Independent validation and reproducibility package.
11. Current-year journal scope, JCR/Scopus category quartile, indexing, and all mandatory author charges checked before submission.

N02 remains subject to its separate novelty HOLD. No topic is automatically promoted to novelty PASS or submission-ready by the portfolio runner.

## Outputs

- `runs/pui89_q1_portfolio/q1_portfolio_execution_report.json`
- `runs/pui89_q1_portfolio/workstream_plan/workstream_plan.json`
- `runs/pui89_q1_portfolio/workstream_screen/evidence_readiness_report.json`
- `runs/pui89_q1_portfolio/multiseed/q1_multiseed_execution_report.json`
- Per-seed manifests, audit reports, 6×12 matrices, and SHA-256 records.

## Current evidence state

The code and tests are committed in a review branch. No full repository execution, dataset generation, model training, physical validation, journal submission, or journal acceptance is claimed until a real run produces inspectable artifacts.
