# PUI89 Integrated 12-Topic Synthetic Baseline — Operator Note

**Status:** IMPLEMENTED IN CODE / TESTS NOT EXECUTED. The 12 manuscript files and their documentation gate are present; this operator note defines a local CPU execution path, not evidence that it has run.

## Why this runner exists

The integrated C01–M02 generator uses a different schema from the earlier
parallel synthetic engine baseline. It stores inputs under `inputs`, ground
truth under `ground_truth.value`, status as `KNOWN|UNKNOWN`, and group IDs as
`sequence_id`. The earlier centroid runner expects `features`, `topic_id`,
and `scenario_group_id`; it must not be pointed at this dataset.

This runner is schema-aligned with
`research_tools/generate_audit_12topic_dataset.py` and the canonical topic
generator. It verifies manifest hashes, canonical topic coverage, record
counts, synthetic-only status and forbidden label provenance before fitting.

## Leakage controls and target mapping

- Uses `inputs` only; never reads the ground-truth object as a feature.
- Excludes feature names containing simulator, latent, true-state, target
  geometry, injected degradation, event-state and scene-state leakage tokens.
- Preserves UNKNOWN labels and excludes them from supervised scoring; reports
  unknown counts and test label coverage.
- Requires scenario/sequence groups to remain in one split.
- Fits a transparent standardized nearest-centroid classifier on train and
  scores on test. Validation split is not used for fitting or test scoring.

Topic targets:
- C01: scalar `ground_truth.value`
- C02: `localization_valid`
- S01: scalar `ground_truth.value`
- S02: `robot_anomaly`
- H01: scalar `ground_truth.value`
- H02: scalar `ground_truth.value`
- N01: `event_type`
- N02: `degradation_state`
- V01: `hazard_state`
- V02: `risk_state`
- M01: `hazard_state`
- M02: `anomaly`

## Explicit gate

Model fitting is disabled unless the operator passes
`--authorize-synthetic-baseline`. This acknowledges a classical ML fit on
SYNTHETIC_ONLY records. It does not authorize deep-learning training,
checkpoint creation, physical claims, safety claims or deployment.

## Commands

```bash
# 1) Read-only environment and policy checks
python research_tools/check_local_execution_environment.py --output-dir runs/pui89_jan2027_12topic --count 1200 --workers 12
python tools/validate_q1_experiment_configs.py
python research_tools/pui89_governance_guard.py --root .
python research_tools/check_12topic_manuscript_readiness.py --output reports/q1_publication/12topic_draft_foundation_gate.json

# 2) One CPU-only parallel run: generate -> audit -> 6x12 matrix -> synthetic classical baseline
python research_tools/run_q1_fasttrack_parallel.py --output-dir runs/pui89_jan2027_12topic --count 1200 --seed 8901 --workers 12 --timeout 3600 --authorize-synthetic-baseline
```

The parallel runner writes all 12 topic JSONL files, `manifest.json`, `audit_report.json`, `portfolio_6x12_evidence_matrix.json`, `integrated_baseline_report.json`, and `parallel_execution_report.json`. The execution report retains commands, stdout/stderr, stage status, timings, runtime metadata and SHA-256 hashes for produced artifacts. The output directory must be absent or empty; the runner refuses to overwrite existing evidence.

For a focused local regression pass before the data run:

```bash
python -m pytest tests/test_fasttrack_parallel_pipeline.py tests/test_integrated_12topic_pipeline.py tests/test_topic_generators.py tests/test_synthetic_semantics.py tests/test_integrated_synthetic_baseline.py tests/test_12topic_manuscript_readiness.py -q
```

Generation creates 12 JSONL topic files plus a manifest. The audit command
prints its JSON report to stdout; redirect it to a file if a persistent report
is required. At 1,200 records/topic the expected record count is 14,400. This
is an expected count, not a claim that a run has occurred.

Run the focused tests with:

```bash
python -m pytest tests/test_integrated_12topic_pipeline.py tests/test_synthetic_semantics.py tests/test_integrated_synthetic_baseline.py -q
```

The test suite is committed but has not yet been executed in this session.

## Evidence boundary

All scores are SYNTHETIC_ONLY. They measure agreement with synthetic generator
labels under the current procedural input model, not physical sensor accuracy,
simulator fidelity, real-world generalization, novelty, Q1 readiness or product
safety. No human annotation, manual correction or AI pseudo-labels are used.
