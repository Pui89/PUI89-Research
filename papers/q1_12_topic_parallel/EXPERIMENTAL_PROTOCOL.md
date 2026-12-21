# PUI89 — Cross-Paper Experimental Protocol for the 12-Topic Q1 Programme

**Status:** Proposed protocol; not executed or validated. Applies to C01–M02 working manuscripts. It does not override topic-specific generator behaviour or Founder-approved scope.

## 1. Reproducible run definition

Record repository commit, Python version, OS/CPU, dependency lock, exact command, worker count, generator version, per-topic seed, record count, output paths, SHA-256 manifests, start/end timestamps and exit code. Preserve raw generator outputs. Never overwrite a prior run; use a new immutable run directory. A failed or partial run must be marked FAILED/PARTIAL and must not be consumed for training.

## 2. Dataset splits and leakage prevention

Split by independent scenario seed and episode/sequence, not by individual windows or projected views. Keep all derived windows from one source episode in a single split. Freeze split manifests before model selection. For generalization tests, hold out scenario-factor ranges or scene families. Keep synthetic and physical datasets separate; no synthetic record may be relabelled as physical.

## 3. Ground-truth audit

For each record verify schema, topic-product ownership, generator version, deterministic replay, target source, KNOWN/UNKNOWN consistency, no human annotation, no manual correction, no pseudo-label, no AI-prediction-as-GT, no forbidden oracle leakage, and no cross-topic label inheritance. UNKNOWN must have null target value. Preserve simulator-only state in a separately controlled audit artifact only where necessary; it must never enter model features.

## 4. Baseline and ablation policy

Every paper must include a transparent rule/statistical baseline before a learned model. Ablations remove one signal group or one quality-control mechanism at a time. Add fault/noise/occlusion/missingness stress tests appropriate to the topic. Deep models are not mandatory; they must justify complexity and be compared under identical splits and compute budgets.

## 5. Statistical reporting

Use at least 10 independent seeds for initial synthetic experiments, then increase based on observed variance and computational budget. Report mean, standard deviation and 95% confidence intervals across seeds; do not treat correlated samples as independent replicates. Include per-class results, confusion matrices, calibration, subgroup/factor breakdowns and UNKNOWN coverage. For comparisons use paired seeds and paired bootstrap or an appropriate paired statistical test. Report effect sizes and practical significance, not only p-values.

## 6. Required result artifacts

- dataset manifest and SHA-256 inventory;
- schema/GT audit report;
- frozen split manifest;
- model and hyperparameter configuration;
- training/evaluation logs and environment record;
- per-seed predictions and metrics;
- calibration and coverage-risk plots;
- ablation and stress-test tables;
- script to regenerate every table and figure.

## 7. Publication release gates

No paper is submission-ready until (a) topic scope is reconciled against the canonical registry, (b) all claims match implemented inputs/labels, (c) experiments have actually run and passed audit, (d) results are independently reproducible, (e) literature review is complete and novelty is positioned against direct prior work, (f) all references/DOIs are verified, (g) journal quartile/indexing/scope and every author charge are checked for the current year, and (h) all authors approve the final manuscript. Q1 status must be checked by journal category and year; never infer it from a journal's reputation alone.

## 8. Current evidence status

The present PR adds manuscript text only. The fast-track generator has not been executed in this operation; model training, baseline evaluation, physical calibration, field tests and submission have not occurred. A proposed protocol is not evidence that the protocol passed.
