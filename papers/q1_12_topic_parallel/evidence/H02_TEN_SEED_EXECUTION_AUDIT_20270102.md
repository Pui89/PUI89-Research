# H02 ten-seed priority execution evidence — 2027-01-02

## Execution provenance
- Workflow: PUI89 H02 Priority Ten-Seed Synthetic Evidence Pipeline
- GitHub Actions run ID: 53233780923
- Branch: gpt/q1-first-H02-N01-full-execution-20270102
- Branch head at execution: 0c260cad15733eca24100e7a28c407b46f3f3b88
- Artifact ID: 18439089095
- Artifact SHA-256: 6618f7ab7c98fa67b80759b0027c0d5713e634789ab3019c817e2a4eccd87c4e
- Evidence class: SYNTHETIC_ONLY
- Ten seeds; 3,600 records per seed; 36,000 records total.
- All ten seeds completed; downstream topics were not executed.

## Aggregate results
Values below are mean and sample standard deviation across the ten synthetic seeds. Percentage-point SD is shown for proportions.

| Measure | Mean | Sample SD |
|---|---:|---:|
| Deterministic rule known coverage | 27.4083% | 0.6587 pp |
| Conditional latent-hazard sensitivity | 99.6523% | 0.2681 pp |
| Conditional latent-hazard specificity | 98.4551% | 0.6208 pp |
| Conditional selective accuracy | 99.1507% | 0.3787 pp |
| Fault-diagnostic sensitivity | 88.9472% | 1.2983 pp |
| Fault-diagnostic specificity | 89.1237% | 0.2388 pp |
| Standardized nearest-centroid accuracy | 93.0909% | 3.3170 pp |
| Standardized nearest-centroid macro-F1 | 88.2341% | 4.7161 pp |
| Gaussian naive Bayes accuracy | 100.0000% | 0.0000 pp |
| Gaussian naive Bayes macro-F1 | 100.0000% | 0.0000 pp |
| Majority-class accuracy | 57.3872% | 36.9736 pp |

## Interpretation and unresolved gates
1. The approximately 27.41% known coverage means approximately 72.59% of generated records remain INSUFFICIENT_EVIDENCE. Conditional sensitivity/specificity must not be presented as overall system accuracy.
2. The perfect Gaussian-naive-Bayes result is a red flag. Feature/label dependency, generator coupling, leakage and split construction require an independent audit before this baseline can be interpreted as evidence of generalization.
3. The majority baseline is highly unstable across seeds; inspect seed-level class prevalence and label semantics before relying on the aggregate comparison.
4. The semantic audit PASS means only that the synthetic generator's declared label/input consistency checks found no errors. It does not establish independent ground truth, absence of all leakage, real-sensor validity or physical validity.
5. Deep-learning training was NOT PERFORMED. Real-world validation and physical validation were NOT PERFORMED. Journal readiness is NOT ESTABLISHED. Scientific gate remains HOLD.
6. The deterministic rule is a generator-consistent comparator, not independent scientific validation. Per-sensor threshold and naive OR/majority baselines are not yet implemented as independent comparators. Confirmatory cost threshold and multiple-comparison policy remain open.

## Immutable raw evidence
The associated artifact contains the execution report, ten seed-specific JSONL datasets, ten manifests and ten seed reports. SHA-256 checksums are recorded in the original artifact's SHA256SUMS.json. The artifact itself is preserved separately in the consolidated release archive as `H02_PRIORITY_TEN_SEED_RAW_ARTIFACT.zip`.

**Status:** TESTED synthetic priority lane; scientific validation HOLD; not a real-home or certified hazard detector result.
