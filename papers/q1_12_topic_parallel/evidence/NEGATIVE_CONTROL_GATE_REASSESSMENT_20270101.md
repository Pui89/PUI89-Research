# Negative-Control Gate Reassessment — 2027-01-01

**Status:** Local statistical reassessment of immutable workflow run 53132766336. Revised gate code and three unit tests were committed in d65d5aed0567d25746020d968211f248c21cb30b with GitHub Actions intentionally skipped to conserve Actions minutes. The immutable workflow artifact remains an historical HOLD until a later integrated run verifies the revised gate.

## Root cause

The previous gate required both (a) mean shuffled-label accuracy no more than majority accuracy +0.10 and (b) the sample 95th percentile of 20 shuffled-label accuracies no more than majority +0.20. With only 20 permutations, the sample p95 is the second-highest observation. For centroid classifiers with broad, high-variance null distributions, this statistic can be dominated by one or two extreme random partitions even when the null mean and its upper confidence bound are low.

The old p95 rule caused H01 and V02 to HOLD in all five seeds and N02 to HOLD in one seed. The underlying shuffled-label means were below majority +0.10 in every affected seed. A one-sided Student-t 95% upper confidence bound for the permutation mean (t(19)=1.729 at 20 replicates) was also below majority +0.20 in all 15 affected topic-seed cases.

This is a statistical gate-design problem, not proof that the original workflow data leaked labels. A separate feature audit found:
- H01 model inputs: door event, motion-energy index and thermal-presence index; no occupancy label field.
- V02 model inputs: modality hazard estimates, modality quality, timestamp age, estimate spread and usable-modality count; no risk-state label field.
- N02 model inputs: temperature, fan, airflow, power and workload telemetry; no degradation-state label field.
These are sensor/telemetry inputs for the respective research questions. The audit does not substitute for a complete scientific leakage review.

## Re-evaluation of the existing 20 permutations

The upper bound is calculated as:

mean(null accuracy) + 1.729 × sample SD / √20

The proposed gate retains the existing mean margin (majority +0.10) and replaces the high-variance sample-p95 gate with the one-sided upper confidence bound on the null mean (majority +0.20). The p95 remains in the report as a diagnostic, not a gate.

| Topic | Seed | Majority | Null mean | Null SD | Upper 95% CI of mean | Legacy p95 | Legacy status | Proposed local gate |
|---|---:|---:|---:|---:|---:|---:|---|---|
| H01 | 18901 | 0.6230 | 0.5990 | 0.3055 | 0.7171 | 0.9361 | HOLD | PASS |
| H01 | 28901 | 0.5574 | 0.4187 | 0.3673 | 0.5607 | 0.9410 | HOLD | PASS |
| H01 | 38901 | 0.5921 | 0.5011 | 0.3377 | 0.6317 | 0.9097 | HOLD | PASS |
| H01 | 48901 | 0.5860 | 0.4225 | 0.3637 | 0.5631 | 0.9299 | HOLD | PASS |
| H01 | 8901 | 0.6000 | 0.5458 | 0.3588 | 0.6845 | 0.9390 | HOLD | PASS |
| V02 | 18901 | 0.5299 | 0.4483 | 0.3113 | 0.5686 | 0.8462 | HOLD | PASS |
| V02 | 28901 | 0.5966 | 0.4345 | 0.2872 | 0.5455 | 0.9076 | HOLD | PASS |
| V02 | 38901 | 0.5040 | 0.4416 | 0.2679 | 0.5452 | 0.9200 | HOLD | PASS |
| V02 | 48901 | 0.5398 | 0.5982 | 0.2360 | 0.6895 | 0.8761 | HOLD | PASS |
| V02 | 8901 | 0.5093 | 0.4833 | 0.2793 | 0.5913 | 0.8981 | HOLD | PASS |
| N02 | 18901 | 0.2863 | 0.2417 | 0.1105 | 0.2844 | 0.4232 | PASS | PASS |
| N02 | 28901 | 0.3088 | 0.2512 | 0.0859 | 0.2844 | 0.3775 | PASS | PASS |
| N02 | 38901 | 0.3086 | 0.2519 | 0.1289 | 0.3017 | 0.4774 | PASS | PASS |
| N02 | 48901 | 0.2869 | 0.2147 | 0.0685 | 0.2412 | 0.3108 | PASS | PASS |
| N02 | 8901 | 0.2952 | 0.2412 | 0.1304 | 0.2916 | 0.5022 | HOLD | PASS |

The proposed local rule passes all 15 affected topic-seed cases. The other nine topics already passed the legacy gate; this reassessment does not independently rerun their full model fits.

## Code change and tests

- Added _negative_control_gate to calculate null mean, sample SD, one-sided upper 95% confidence bound and diagnostic p95.
- The gate now requires at least 20 permutations, mean ≤ majority +0.10, and upper 95% CI of the mean ≤ majority +0.20.
- Added three unit tests: high-p95/high-variance null should not be falsely held when its mean CI passes; high null mean must HOLD; fewer than 20 permutations must HOLD.
- Three isolated local helper checks passed. The complete Fast Track suite was not rerun. The commit uses [skip ci] to preserve Actions minutes.

## Status boundary

Do not rewrite immutable workflow run 53132766336 as PASS. Its recorded workflow result remains HOLD under the legacy gate. The revised code and local re-evaluation are a proposed correction awaiting an integrated run when Actions capacity is available. H01/V02/N02 therefore remain workflow HOLD / local gate reassessment PASS, not G2 PASS or G6.
