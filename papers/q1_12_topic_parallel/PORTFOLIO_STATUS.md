# 12-Topic Manuscript Portfolio — Current Evidence Status

**Last evidence run:** GitHub Actions Run #169 (31 December 2026)  
**Evidence commit:** 1b0df9b0ce89d189d3bd48a30695192d24db1107  
**Current manuscript branch:** gpt/parallel-12topic-runner-20261230  
**Portfolio status:** RESULTS INSERTED; SCIENTIFIC REVIEW AND SUBMISSION GATES STILL OPEN

## 1. Verified execution evidence

Run #169 completed the five-seed synthetic pipeline on the evidence commit. It generated 60 JSONL datasets (12 topics × 5 seeds) × 1,200 records = 72,000 synthetic records. The five seeds were 8901, 18901, 28901, 38901 and 48901. An independent local audit verified all 60 manifest SHA-256 values and found zero duplicate record IDs. The uploaded artifact SHA-256 is:

`2576499d496e3e69a9a34300fa7ed51d084e7330235aedf8f606ce057a97bd45`

Run: https://github.com/Pui89/PUI89-Research/actions/runs/53003330553

This is execution and artifact-integrity evidence, not proof that every scientific hypothesis is supported.

## 2. Five-seed baseline results

Mean and sample standard deviation across five generator seeds. Metrics are agreement with synthetic ground truth under the declared generator and split only.

| Topic | Accuracy mean ± SD | Macro-F1 mean ± SD | Evidence status |
|---|---:|---:|---|
| C01 | 0.8218 ± 0.0300 | 0.6822 ± 0.0572 | Configured synthetic holdout baseline |
| C02 | 0.9328 ± 0.0168 | 0.9153 ± 0.0229 | Configured synthetic holdout baseline |
| H01 | 0.8725 ± 0.0206 | 0.8693 ± 0.0191 | Diagnostic only; research gate BLOCKED |
| H02 | 0.7940 ± 0.0468 | 0.6788 ± 0.0585 | Configured synthetic holdout baseline |
| M01 | 0.8286 ± 0.0654 | 0.6792 ± 0.1048 | Configured synthetic holdout baseline |
| M02 | 0.9602 ± 0.0056 | 0.9438 ± 0.0082 | Diagnostic only; research gate BLOCKED |
| N01 | 0.7943 ± 0.0340 | 0.7923 ± 0.0332 | Configured synthetic holdout baseline |
| N02 | 0.7043 ± 0.0338 | 0.7074 ± 0.0343 | Diagnostic only; research gate BLOCKED |
| S01 | 0.8414 ± 0.0276 | 0.6964 ± 0.0487 | Configured synthetic holdout baseline |
| S02 | 0.6672 ± 0.0584 | 0.6655 ± 0.0511 | Configured synthetic holdout baseline |
| V01 | 0.7982 ± 0.0254 | 0.7126 ± 0.0152 | Configured synthetic holdout baseline |
| V02 | 0.9896 ± 0.0148 | 0.9893 ± 0.0151 | Configured synthetic holdout baseline; sparse known-label coverage |

The workflow portfolio state is PARTIAL, not PASS: nine configured baseline topics passed their current synthetic holdout gate; H01, N02 and M02 were deliberately held out from formal training/scoring and have diagnostic metrics only.

## 3. Blocking issues and corrective work

### H01 — identity-free occupancy
- Current diagnostic accuracy 0.8725 / macro-F1 0.8693 is not a research-gate pass.
- ToF range grid and room/site-device group proxies exist, but independent room/layout/device generalization and confounder controls are not yet demonstrated.
- Required: class-overlap audit; pet/heater/curtain/thermal-occlusion/motionless-occupant negative controls; room/layout/device-group OOD; occupancy-count error and coverage; privacy/non-linkability evaluation.

### N02 — thermal degradation and fan/load policy
- Current diagnostic accuracy 0.7043 / macro-F1 0.7074 is not a research-gate pass.
- Constrained policy's held-out synthetic proxies: fan-energy +39.37%, delivered-work −1.56%, thermal-violation episode ratio 0.709. This is a visible energy/workload/thermal-protection trade-off, not a validated controller.
- Required: thermal fault identifiability; fan/airflow observability; parameter and workload/ambient sensitivity; multi-objective Pareto comparison; negative controls; uncertainty and confidence intervals. Do not claim safe or optimal control.

### M02 — two-wheel stability
- Current diagnostic accuracy 0.9602 / macro-F1 0.9438 is not a research-gate pass.
- A five-mode synthetic roll model exists, but it remains simplified and uncalibrated.
- Required: independent equation/dimensional review; sensitivity across mass, COM, inertia, tire friction, wheelbase/track and speed; target-vs-observation leakage audit; stable-road disturbance and sensor-only fault controls; abstention analysis. No vehicle safety claim.

### Other nine topics
- C01, C02, H02, M01, N01, S01, S02, V01 and V02 have configured synthetic holdout baseline metrics.
- These remain exploratory: each still needs topic-specific leakage/shortcut audit, per-class error analysis, ablation, robustness/OOD, calibration/UNKNOWN coverage, uncertainty/effect-size reporting, independent reproduction, literature/novelty review and references.
- H02 and V02 have low KNOWN-label proportions in the generated datasets (approximately 39.0% and 30.9% respectively); their reported scores must be interpreted alongside abstention/coverage and class balance.
- V02's high score is not sufficient evidence by itself.

## 4. Manuscript alignment completed

All 12 files under `papers/q1_12_topic_parallel/` now include Run #169 results and explicit evidence labels:
- Nine topics: configured synthetic holdout baseline.
- H01/N02/M02: diagnostic only; gate remains BLOCKED.
- Each manuscript states that synthetic metrics do not establish physical validation or real-world generalization.

This update corrects stale “not yet run” statements. It does not complete the remaining scientific analyses, verified bibliography, novelty review, journal-fit/fee check, or submission formatting.

## 5. Execution policy from 1 January 2027

- Do not resume broad real-data hunting or make external datasets a prerequisite for research execution.
- Continue the 12 fixed topics using synthetic-only computational experiments, with explicit simulator assumptions and validity boundaries.
- Do not invent empirical evidence or convert synthetic findings into real-world claims.
- Use existing verified evidence first; add tests and experiments that directly resolve the stated scientific blockers.
- Keep the PR draft/open/unmerged; do not change `main` or merge without explicit user authorization.

## 6. Submission boundary

**Current state: not submission-ready.** A passing workflow, artifact integrity, or a configured synthetic baseline is not equivalent to scientific validity or journal acceptance. The remaining work is to complete the topic-specific scientific gates, write full results/discussion from verified experiments, verify primary references and novelty claims, reproduce the analysis, and check current journal scope and submission requirements.
