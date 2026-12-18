# Prototype Verification Report — 2026-12-19

**Scope:** synthetic prototype only  
**Branch:** `feat/master-gap-execution-control-20261216`  
**Status:** LOCAL MIRROR SMOKE CHECK; direct branch checkout execution NOT VERIFIED  
**Novelty gate:** HIGH COLLISION RISK / HOLD

## 1. Execution provenance and limitation

A direct Git clone could not be completed because the execution environment could not resolve `github.com`. GitHub Actions were not enabled or triggered.

The checks below were run in an isolated local verification mirror reconstructed from the branch files retrieved through the GitHub connector. The mirror reproduced the current generator, evaluator, baselines, split, temporal generator and adaptive-sampling logic. The unit-test assertions were mirrored and executed locally. This is useful smoke-test evidence, but it is **not equivalent to executing the exact checked-out branch bytes**. Re-run the documented commands on a local checkout before marking the branch TESTED.

## 2. Local mirror unit-test result

- Tests executed: 19
- Passed: 19
- Failed: 0
- Runtime: approximately 6.39 seconds
- Result: PASS for the local verification mirror only

## 3. Static synthetic benchmark

Configuration:
- 4,000 generated rows
- Seed: 89
- 200 scenario episodes
- Episode-level split: train 144, validation 29, test 27
- Test partition: 540 rows

| Baseline | Test macro recall | False environment attribution on motion artifacts | Missed supported environment events |
|---|---:|---:|---:|
| B0 raw threshold | 0.5278 | 0.5463 | 0.3611 |
| B1 paired channel | 0.6704 | 0.0000 | 0.3611 |
| B2 motion conditioned | 0.5981 | 0.0000 | 0.3611 |
| B3 fault-aware | 0.6926 | 0.0000 | 0.3611 |

Interpretation:
- B3 has the highest macro recall among these hand-authored rules in this synthetic test partition.
- B0 incorrectly attributes 54.63% of motion-artifact rows as environmental events in this toy test.
- All four baselines miss 36.11% of supported environmental-event rows under the current synthetic assumptions.
- These results are not trained-model results, physical sensor results, or evidence of novelty. Thresholds and toy response equations are hand-authored.


### Episode-cluster bootstrap 95% CIs (test split)

500 deterministic bootstrap replicates resampled complete scenario episodes, not individual rows.

| Baseline | Macro-recall 95% CI | False environment attribution 95% CI | Missed event rate 95% CI |
|---|---:|---:|---:|
| B0 | 0.5111–0.5463 | 0.4630–0.6296 | 0.2685–0.4444 |
| B1 | 0.6481–0.6907 | 0.0000–0.0000 | 0.2685–0.4444 |
| B2 | 0.5778–0.6241 | 0.0000–0.0000 | 0.2685–0.4444 |
| B3 | 0.6685–0.7167 | 0.0000–0.0000 | 0.2685–0.4444 |

These intervals are conditional on the current toy generator and 27-episode synthetic test partition. They do not represent population uncertainty or real-world performance.

## 4. Temporal B4 adaptive-sampling smoke result

Configuration:
- 200 synthetic episodes
- 120 time steps per episode
- Seed: 89
- Maximum sample cap: 35% per episode
- Total possible time steps: 24,000

| Metric | Fixed-rate | Adaptive |
|---|---:|---:|
| Event-episode recall | 1.0000 | 0.9379 |
| False-positive episode rate | 0.0000 | 0.0000 |
| Pre-event false-alarm rate | 0.0000 | 0.0000 |
| Mean detection delay (steps) | 0.9517 | 1.3971 |
| Samples used | 8,400 | 8,139 |
| Actual sample fraction | 35.00% | 33.91% |

Interpretation:
- Adaptive sampling used 261 fewer samples (3.11% fewer than fixed-rate) in this simulation.
- It also reduced event-episode recall by 6.21 percentage points and increased mean detection delay by approximately 0.45 steps.
- Therefore B4 **does not demonstrate performance parity** with fixed-rate sampling in this run. It is not a PASS.
- This diagnostic result was produced before the temporal frozen-split integration and is aggregate-only, not a held-out test result. A SHA-256-bound temporal episode split and train/validation/test reporting path have since been committed, but that new path has NOT YET BEEN EXECUTED. Treat the numbers above as diagnostic smoke-test results, not independent validation.
- Sample count is only a proxy for sampling/compute load. No electrical energy, battery-life or real sensor power measurement was made.


## 4A. Temporal split-aware mirror result

The newly added temporal episode manifest was also exercised in the local mirror using 200 episodes (train 144 / validation 29 / test 27), seed 89, and the same 35% per-episode sample cap.

| Test split metric | Fixed-rate | Adaptive |
|---|---:|---:|
| Event-episode recall | 1.0000 | 0.9000 |
| False-positive episode rate | 0.0000 | 0.0000 |
| Pre-event false-alarm rate | 0.0000 | 0.0000 |
| Mean detection delay (steps) | 1.1000 | 1.7222 |
| Samples used | 1,134 | 1,100 |
| Actual sample fraction | 35.00% | 33.95% |

Train and validation show the same direction: adaptive sampling uses slightly fewer samples but has lower event recall and slower detection. This reinforces the decision that B4 is **NOT PASS** under the current toy assumptions. The split-aware test was performed in the local mirror, not an exact branch checkout.

## 5. Evidence status

| Gate | Status |
|---|---|
| Code committed and fetched back from GitHub | VERIFIED |
| Local mirror unit tests | PASS: 19/19 (mirror only) |\n| Episode-cluster bootstrap CI code | PASS in local mirror; exact branch execution NOT VERIFIED |
| Exact branch checkout test run | NOT YET VERIFIED |
| Static synthetic comparison | DIAGNOSTIC RESULT (mirror only) |
| Temporal B4 comparison | DIAGNOSTIC RESULT; performance parity NOT DEMONSTRATED |
| Physical sensor calibration | NOT IMPLEMENTED |
| Measured energy | NOT IMPLEMENTED |
| Training | NOT IMPLEMENTED |
| Independent validation | NOT IMPLEMENTED |
| Novelty / patent clearance | HOLD — HIGH COLLISION RISK |
| Canonical AI NOMAD N02 approval | NOT APPROVED |

## 6. Required next steps

1. Run the README commands from an exact local checkout and retain terminal output.
2. Re-run the split-aware temporal evaluation from an exact local branch checkout and compare with the mirror result above.
3. Investigate why adaptive sampling misses event windows; use validation episodes for redesign and keep test episodes untouched.
4. Re-run all baselines on the frozen held-out temporal test set.
5. Continue claim-level prior-art review before making any novelty or topic-approval decision.
