# H02 Five-Seed Synthetic Baseline Evidence — 2027-01-01

## Provenance

- Repository: Pui89/PUI89-Research
- Integrated workflow: [53134031750](https://github.com/Pui89/PUI89-Research/actions/runs/53134031750), run 448.
- Workflow commit: 2a29ec0f015f4ca65a8f6bb6731b08682012c02a.
- Artifact: pui89-five-seed-all-12-synthetic-evidence, ID 18398989260.
- Downloaded ZIP SHA-256 independently recomputed: 9cc31f763591d5f39519141bc143901a49b6232c529da93a4fb97c5d207b456a.
- H02 generated 1,200 records per seed × five seeds = 6,000 synthetic records.
- Model: standardized nearest-centroid, 22 encoded input features, fit on training split only.
- Evidence class: synthetic only; no physical validation.

The overall portfolio workflow concluded failure/HOLD. The H02-specific baseline completed and its label-permutation negative control passed in all five seeds; this is not a portfolio PASS or a G2 pass for the full canonical H02 question.

## Per-seed held-out results

| Seed | Known test records | Test-label coverage | Accuracy | Macro-F1 | Independent test groups | Group-level accuracy (95% bootstrap CI) |
|---:|---:|---:|---:|---:|---:|---:|
| 18901 | 140 | 39.11% | 80.71% | 78.26% | 31 | 78.53% (66.56–89.40%) |
| 28901 | 140 | 42.30% | 78.57% | 76.67% | 26 | 70.73% (56.69–83.50%) |
| 38901 | 142 | 42.14% | 82.39% | 80.01% | 27 | 73.04% (57.81–86.39%) |
| 48901 | 127 | 39.81% | 83.46% | 81.43% | 26 | 79.66% (65.85–91.05%) |
| 8901 | 122 | 36.09% | 84.43% | 81.13% | 25 | 75.30% (58.91–89.65%) |

Across seeds: row-level accuracy 81.91% (SD 2.32 pp); macro-F1 79.50% (SD 2.01 pp); test-label coverage 39.89% (SD 2.54 pp). There were 671 KNOWN and 1,012 UNKNOWN test records across 1,683 test records, and 135 independent test scenario groups in total. Group bootstrap intervals use 5,000 resamples per seed and are conditional on the synthetic scenario groups.

Mean multiclass Brier score: 0.2629 (SD 0.0125). Mean top-label ECE: 0.0927 (SD 0.0206). Mean accuracy under Gaussian feature noise sigma 0.25/0.5/1.0: 80.75% / 79.70% / 70.98%. Mean accuracy under a global +1 training-SD feature shift: 75.14%.

The label-permutation negative control passed 5/5 seeds (20 permutations per seed). Mean permutation accuracy: 53.55%; mean seed-level p95 permutation accuracy: 63.72%.

## Critical audit findings — canonical H02 experiment not complete

1. In src/pui89_core/topic_generators.py, H02 sets cross_sensor_conflict=False for every record. Contradictory observations of the same physical hazard are not generated. The canonical contradiction condition is untested.
2. The model is trained/evaluated only on KNOWN binary labels (hazard_supported and no_hazard_supported). UNKNOWN is assigned by the rule requiring at least three fresh, non-faulty modalities; the model does not predict UNKNOWN. Test-label coverage is not a risk–coverage evaluation.
3. Ground truth is directly determined by the observable observed_hazard_flags and usable_sensor_count. No explicit deterministic rule-fusion or per-sensor threshold baseline is included, so superiority over the rule is untested.
4. The thresholds are synthetic assumptions, not calibrated sensor limits or certified alarm settings.
5. No real sensor recordings, physical fault injection, controlled hazard trials, external-domain tests, detection lead-time analysis or safety validation are present.

**Decision:** H02 has a verified five-seed synthetic baseline, but G2 for the full canonical research question remains HOLD. G1 novelty remains HOLD. It is not G6 and must not enter the Professor Review Queue.

## Required follow-up experiment (do not treat as completed)

Implement same-hazard cross-sensor contradiction cases, correlated faults, stale/dropout patterns and an explicit three-state predictor. Compare against (a) per-sensor thresholds and (b) the exact deterministic evidence rule. Predeclare false-safe cost, risk–coverage, selective accuracy and minimum coverage; split by independent home-event/fault groups; preserve UNKNOWN and negative cases. No test-set tuning. Do not claim G2 until the complete experiment and independent audit pass.
