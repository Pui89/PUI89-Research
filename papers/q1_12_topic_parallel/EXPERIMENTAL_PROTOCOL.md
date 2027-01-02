# Cross-Paper Experimental Protocol — PUI89 12-Topic Q1 Programme

**Status:** Proposed; not executed. Does not override topic-specific generator behaviour or Founder-approved scope.

## Synthetic-Rule authority

All 12 canonical topics use deterministic synthetic-rule GT. GT is derived from explicit rules, simulator state or physics and independently recomputed; AI predictions and unverified pseudo-labels are prohibited as GT. Human annotation, expert taxonomy certification, real imagery/video, field trials and physical experiments are not universal prerequisites. Keep claims inside the tested synthetic envelope and do not imply real-world or physical validation. This protocol does not change topic scope or novelty gates.

## Reproducible execution
Record repository commit, Python/OS/CPU, dependency versions, exact command, worker count, generator version, seeds, record counts, output paths, SHA-256 manifests, timestamps and exit codes. Preserve raw outputs; never overwrite runs. Failed/partial runs must not enter training.

## Leakage-safe splits
Split by independent scenario seed and episode/sequence, not by individual windows, frames or camera projections. Keep all derived windows from one episode in one split. Freeze split manifests before model selection. Hold out scenario-factor ranges/families for generalization. Keep synthetic and physical data separate.

## Ground-truth audit
Check schema, topic/product mapping, generator version, deterministic replay, target source, KNOWN/UNKNOWN consistency, forbidden oracle leakage, no human annotation, no manual correction, no pseudo-labels, no AI-prediction-as-GT and no cross-topic label inheritance. UNKNOWN must have null target value.

## Baselines and ablations
Each study starts with a transparent deterministic/statistical baseline. Add suitable classical models only after it. Ablate signal groups, quality gates and uncertainty rules one at a time. Include fault/noise/occlusion/missingness stress tests. Deep models are optional and must justify complexity.

## Statistical reporting
Use at least 10 independent seeds for initial synthetic studies, increasing if variance requires. Report mean, SD and 95% confidence intervals across seeds; avoid treating correlated windows as independent samples. Include per-class metrics, confusion matrices, calibration, factor breakdowns and UNKNOWN coverage. Compare paired seeds with paired bootstrap or a suitable paired test; report effect sizes.

## Required artifacts
Dataset manifests/SHA-256; schema/GT audit; frozen splits; model/configuration hashes; environment record; logs; per-seed predictions/metrics; calibration and coverage-risk plots; ablation/stress-test tables; scripts to reproduce every table and figure.

## Submission gates
Do not submit until canonical topic scope is reconciled, generator/labels match claims, experiments actually run and pass audits, results are independently reproducible, direct literature review is complete, DOI metadata is checked, current-year Q1 category/indexing/scope and every author charge are verified, and all authors approve. Proposed protocol is not evidence of execution.
