# H02 v1.0.1 — Ten-Seed 3,600-Record Priority Execution Evidence

**Audit date:** 2027-01-02  
**Repository:** `Pui89/PUI89-Research`  
**Workflow run:** [#53201938955](https://github.com/Pui89/PUI89-Research/actions/runs/53201938955)  
**PR source HEAD:** `efd495429a1e9665b31d5bdb38be13d29fe8d570`  
**Workflow checkout commit:** `df9ad50884e4247fcc7c9ef7128f77d80cb8e029`  
**Artifact:** `pui89-h02-ten-seed-priority-evidence`, ID `18426795696`  
**Artifact ZIP SHA-256:** `6e061b5ba98a6416be5b38933c9b39386c24b465555e30260fc4909554118946`  
**Execution status:** PASS_SYNTHETIC_EXECUTION_ONLY  
**Scientific gate:** HOLD  
**Journal readiness:** NOT ESTABLISHED

## 1. Execution and integrity

The dedicated H02 priority runner executed ten deterministic seeds, 3,600 records per seed, for **36,000 H02 synthetic records**. All ten seed executions completed with structural and semantic validation passing. The workflow also passed the mandatory repository governance guard, configuration validation, compilation, pytest and the executed unittest suites.

The artifact contains 31 files listed in `SHA256SUMS.json`. After extraction, every one of the 31 file hashes was independently recomputed and matched; no missing files or hash mismatches were found. The ZIP digest is recorded above.

The sample count was increased because the earlier 1,200- and 2,400-record runs did not provide at least 20 KNOWN-label-bearing held-out groups in every seed. The 3,600-record run reached the minimum in all ten seeds. This is an exploratory sample-size adjustment made after inspection of earlier runs and uses the same deterministic seed list. It is not an independent confirmatory replication; the deterministic records may overlap across sample-size runs.

## 2. Per-seed results

![Figure H02. KNOWN and UNKNOWN evidence coverage, conditional hazard metrics and simulated sensor-fault diagnostics.](../figures/H02_evidence_coverage.svg)

| Seed | Records | KNOWN | UNKNOWN | KNOWN coverage | Conflicts | KNOWN test records | KNOWN test groups | Nearest-centroid accuracy | Macro-F1 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8901 | 3,600 | 962 | 2,638 | 26.72% | 765 | 136 | 25 | 92.65% | 86.92% |
| 18901 | 3,600 | 1,015 | 2,585 | 28.19% | 761 | 144 | 29 | 86.81% | 79.75% |
| 28901 | 3,600 | 964 | 2,636 | 26.78% | 811 | 149 | 28 | 97.32% | 95.34% |
| 38901 | 3,600 | 974 | 2,626 | 27.06% | 770 | 159 | 26 | 89.31% | 84.59% |
| 48901 | 3,600 | 1,032 | 2,568 | 28.67% | 740 | 171 | 26 | 94.74% | 87.53% |
| 58901 | 3,600 | 1,003 | 2,597 | 27.86% | 749 | 161 | 28 | 93.17% | 87.19% |
| 68901 | 3,600 | 984 | 2,616 | 27.33% | 776 | 162 | 25 | 90.74% | 85.22% |
| 78901 | 3,600 | 965 | 2,635 | 26.81% | 782 | 155 | 27 | 96.77% | 94.63% |
| 88901 | 3,600 | 993 | 2,607 | 27.58% | 773 | 162 | 20 | 94.44% | 90.67% |
| 98901 | 3,600 | 975 | 2,625 | 27.08% | 737 | 159 | 22 | 94.97% | 90.51% |
| **Total / mean** | **36,000** | **9,867** | **26,133** | **27.41% (SD 0.66 pp)** | **7,664** | **155.8 mean** | **25.6 mean** | **93.09% (SD 3.32 pp)** | **88.23% (SD 4.72 pp)** |

All ten seeds had 20–29 KNOWN-label-bearing held-out scenario groups. Group-bootstrap intervals were estimable in all ten seeds. These intervals are based on scenario groups within the synthetic test data; they do not quantify real-home or physical-sensor uncertainty.

## 3. Latent-outcome and abstention audit

Across all 36,000 records:
- KNOWN: 9,867 (27.41%).
- UNKNOWN: 26,133 (72.59%).
- Same-family conflicts: 7,664 (21.29%).

For KNOWN records only, comparison with simulator-only latent hazard state yielded:

| | Latent hazard present | Latent no-hazard |
|---|---:|---:|
| Hazard supported | TP = 5,691 | FP = 64 |
| No-hazard supported | FN = 20 | TN = 4,092 |

Conditional sensitivity was **99.65%**, specificity **98.46%**, false-safe rate **0.35%**, false-alarm rate **1.54%**, and selective accuracy **99.15%**. These are conditional on the KNOWN subset. The UNKNOWN records contained 8,012 latent hazard-present cases and 18,121 latent no-hazard cases. Only 41.62% of latent hazard-present cases and 18.66% of latent no-hazard cases were KNOWN. The high conditional scores must be interpreted together with the 72.59% abstention burden.

The deterministic rule's agreement with its own generated evidence labels is an implementation-consistency audit, not an independent prediction or independent ground-truth validation.

## 4. Fault-diagnostic audit

Across 180,000 channel instances (five channels per record), the simulated health-score threshold compared with injected fault truth yielded TP=7,959, FP=18,604, FN=988 and TN=152,449. Sensitivity was **88.96%**, specificity **89.12%**, and accuracy **89.12%**. These metrics characterize the synthetic overlapping health-score distributions only; they do not validate real sensor-health diagnostics.

## 5. Baselines and negative control

Across ten seeds:
- Nearest-centroid accuracy: **93.09% ± 3.32 pp**.
- Nearest-centroid macro-F1: **88.23% ± 4.72 pp**.
- Gaussian Naive Bayes accuracy and macro-F1: **100.00% in every seed**.
- Mean majority-class accuracy: **57.39% ± 36.97 pp**, with substantial class/split instability.
- The 20-replicate cryptographic record-ID-ordered training-label permutation negative-control gate passed in all ten seeds.

The perfect Gaussian NB score is a warning that the generator-defined KNOWN target is highly reconstructible from observable inputs. It is not evidence of deployable AI performance. The majority-class baseline is not a substitute for the still-missing per-sensor threshold, naive OR and sensor-majority fusion comparators.

## 6. What this run establishes and what remains open

**Established:** reproducible ten-seed synthetic generation; structural and semantic checks; SHA-256 provenance; latent-outcome and fault-diagnostic audits; KNOWN-only nearest-centroid, Gaussian NB and majority-class diagnostics; a passing label-permutation negative control; group-bootstrap computation with at least 20 known test groups in every seed.

**Not established / still missing:**
1. A frozen confirmatory protocol, practical-significance threshold and multiple-comparison policy.
2. Independent per-sensor threshold, naive OR and sensor-majority baselines on identical inputs and splits.
3. A complete end-to-end three-state predictor or a justified rule-only formulation with full risk–coverage/selective-risk analysis.
4. Independent physical-source ground truth and manufacturer/datasheet-based sensor coverage and response assumptions.
5. Physical sensor trials, fault injection, home deployment, real-world validation or safety certification.
6. Claim-level novelty and patent/literature clearance, rights/provenance audit and independent scientific review.

The 3,600-record run is an exploratory sample-size adjustment, not a preregistered confirmatory experiment. A new confirmatory run should use a frozen protocol, fresh deterministic seeds or independently specified scenario groups, and a sealed test set.

## 7. Gate disposition

| Gate | Status |
|---|---|
| Repository governance guard | PASS |
| Software and synthetic execution | PASS |
| Artifact integrity | PASS — 31/31 hashes |
| Ten-seed group-count minimum | PASS — 10/10 seeds, 20–29 groups |
| Negative control | PASS — 10/10 seeds |
| Independent baselines and full three-state risk–coverage | HOLD |
| Independent physical ground truth / physical validation | NOT PERFORMED |
| Novelty clearance | NOT ESTABLISHED |
| G6 / Professor Review Ready | NOT PASSED |

**Overall H02: HOLD.** The workflow success is a synthetic execution result, not a scientific acceptance gate. No home-safety, alarm-replacement, product-readiness or certification claim follows.

## 8. Reproducibility

Workflow run #53201938955, artifact ID 18426795696, ZIP SHA-256 `6e061b5ba98a6416be5b38933c9b39386c24b465555e30260fc4909554118946`. Ten seeds: `8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901, 98901`. Records per seed: 3,600. Total records: 36,000. Evidence class: SYNTHETIC_ONLY. Deep-learning training, real-world validation and physical validation were not performed.

## 9. Deterministic CI recheck after manuscript integration

A later PR update triggered workflow [#53203202383](https://github.com/Pui89/PUI89-Research/actions/runs/53203202383), which again passed the repository governance guard, configuration and dossier validators, compile/test suites, and the H02 3,600-record priority lane.

- Recheck artifact ID: `18425394938`
- Recheck ZIP SHA-256: `100372fdff6ff57480de68705043a54261701d2d8874145cc0c51bdaf82be3dd`
- Internal hashes: **31/31 verified**.
- Ten seeds, 3,600 records per seed, 36,000 total.
- KNOWN held-out test groups: 20–29 in all ten seeds.
- The ten per-seed H02 dataset hashes and ten per-seed report hashes were identical to the previous 3,600-record artifact from run #53201938955.

This is a deterministic reproducibility/CI recheck on the updated PR, not a new independent scientific replication. It does not change the exploratory status of the sample-size adjustment and does not clear the remaining H02 scientific gates.
