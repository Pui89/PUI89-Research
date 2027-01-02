# H02 — Separate Latent-Hazard Prediction from Deterministic Evidence-State Rule

**Date:** 2027-01-02  
**Branch:** `gpt/q1-first-H02-N01-full-execution-20270102`  
**Disposition:** SYNTHETIC-ONLY EXPERIMENTAL REPAIR; SCIENTIFIC GATE HOLD.

## Defect

The previous generic baseline used `ground_truth.value` as the H02 supervised target. That field is the deterministic `KNOWN/UNKNOWN` evidence state derived from the same observed hazard flags and sensor-quality/fault inputs supplied to the classifier. A Gaussian Naive Bayes score of 100% therefore reflected recoverability of the deterministic evidence rule, not independent hazard detection.

## Repair

For H02 only, the supervised classification target is now:

`ground_truth.evaluation_reference.latent_hazard_present`

This simulator-only latent outcome is retained as training/evaluation ground truth and is not included in the input feature vector. H02 rows are no longer excluded from supervised hazard prediction merely because the evidence-assessment rule abstains (UNKNOWN). The deterministic evidence state remains a separate rule-based output and its known/unknown coverage is reported independently.

The result report explicitly labels the target as simulator-only latent hazard presence and separately reports:
- latent-target test coverage;
- evidence-state known coverage across all splits;
- evidence-state known coverage on the test split;
- group-level statistics and baseline comparisons.

Two regression tests verify that latent hazard truth is used even when the evidence state is UNKNOWN, and that latent/evaluation-reference fields do not enter model features.

## Local ten-seed execution

**Protocol:** 10 deterministic seeds; 1,200 records per seed; 12,000 total H02 synthetic records; original group-disjoint train/validation/test splits; nearest-centroid, Gaussian Naive Bayes and majority-class baselines; scenario-group bootstrap.

| Metric | Mean | SD across seeds | 95% t interval across seeds |
|---|---:|---:|---:|
| Nearest-centroid accuracy | 83.37% | 2.73 pp | 81.41–85.32% |
| Nearest-centroid macro-F1 | 82.40% | 2.98 pp | 80.26–84.53% |
| Gaussian NB accuracy | 82.09% | 1.95 pp | 80.69–83.48% |
| Majority accuracy | 62.70% | 1.77 pp | 61.43–63.97% |
| Evidence-state KNOWN coverage on test split | 18.49% | 2.32 pp | 16.83–20.15% |

Paired nearest-centroid minus majority accuracy difference: **20.67 percentage points**, 95% seed-level t interval **18.20–23.14 pp**, paired t-test `p = 1.48e-8`.

Paired nearest-centroid minus Gaussian NB accuracy difference: **1.28 percentage points**, 95% seed-level t interval **−0.96 to 3.52 pp**, paired t-test `p = 0.228`. This does not establish superiority over Gaussian NB.

Held-out scenario-group counts per seed were 43–60, above the current minimum of 20 for within-seed group bootstrap estimation.

## Interpretation boundary

These metrics characterize recovery of simulator latent hazard state from synthetic sensor evidence under the current generator. They do not validate physical sensor characteristics, real-home hazard prevalence, independent hardware ground truth, real-world generalization, calibrated fail-safe behavior or a certified alarm.

The evidence-state rule still has low KNOWN coverage: the mean test-split KNOWN coverage is 18.49%. A high-accuracy classifier must not be presented as solving the evidence-availability/abstention problem. The deterministic evidence-state rule and the latent-hazard predictor are different estimands and must be reported separately.

The generator itself remains a single-family synthetic model. Independent simulator implementation, parameter uncertainty, cross-generator validation, fault-mixture stress tests, per-hazard-family evaluation, calibrated risk–coverage and physical sensor testing remain required.

## Commands and verification

The local extracted release source tree was used for the reproducible run. Per-seed command logic:
- `build_topic_artifacts("H02", 1200, seed)`
- `_score_topic(rows, "H02")`

Updated local tests:
- Focused H02 + N02 + governance tests: **23 passed**.
- Full local suite after both repairs: `PYTHONPATH=src:. pytest -q` — **149 passed**, 14 multiprocessing deprecation warnings, 3 subtests passed.
- `python -m compileall -q src research_tools tests`: **PASS**.
- These are local execution results against the extracted release source tree; branch CI was not triggered after the branch updates.

GitHub CI was not triggered after the branch updates, to conserve Actions usage. No merge, main-branch update, release publication or journal submission was performed.

## Repository changes

- `research_tools/integrated_synthetic_baseline.py`
- `tests/test_h02_evidence_outcomes.py`

**Status:** H02 synthetic target definition repaired for a separate latent-hazard prediction experiment. H02 scientific validity, independent ground truth, risk/abstention performance and Q1 readiness remain **HOLD**.
