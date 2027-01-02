# H02 — Ten-Seed 3,600-Record Priority Evidence Re-audit

**Audit date:** 2027-01-03  
**Repository:** `Pui89/PUI89-Research`  
**Workflow:** [#53334243366](https://github.com/Pui89/PUI89-Research/actions/runs/53334243366)  
**Workflow HEAD SHA:** `30262028b6f91812952d12c7cea2aa0cd0f75d68`  
**Workflow conclusion:** SUCCESS  
**Artifact:** `pui89-h02-ten-seed-priority-evidence`, ID `18479554130`  
**Artifact ZIP SHA-256:** `019b9fecdb28257b0005f22f5a774949856d6227b519da6dd8cb0f8e09bf04d5`  
**Execution status:** PASS_SYNTHETIC_EXECUTION_ONLY  
**Scientific gate:** HOLD  
**Journal readiness:** NOT ESTABLISHED

## 1. Scope and execution

This was an H02-only priority lane, not a fresh All-12 experiment. It executed ten deterministic seeds at 3,600 records per seed, for 36,000 synthetic H02 records. All ten seed reports recorded structural and semantic audit PASS. The workflow completed the canonical configuration check, governance guard, Python compilation, topic generator/semantic contract tests, dossier validation, portfolio governance checks, statistical utilities, orchestration and scenario-split tests, the H02 priority runner, and immutable artifact upload.

The report declares `PASS_SYNTHETIC_EXECUTION_ONLY` and `scientific_gate=HOLD`. No physical validation, real-world validation or deep-learning training was performed.

## 2. Independent artifact integrity

The downloaded artifact ZIP SHA-256 was recomputed locally and matched the GitHub artifact digest. All 31 paths in `SHA256SUMS.json` were independently re-hashed after extraction: 31 verified, zero missing, zero mismatches.

## 3. Aggregate results

Values are mean ± sample SD across ten deterministic seeds.

| Metric | Mean | Sample SD |
|---|---:|---:|
| KNOWN evidence coverage | 27.4083% | 0.6587 pp |
| UNKNOWN evidence rate | 72.5917% | 0.6587 pp |
| Nearest-centroid accuracy on latent-hazard target | 85.9558% | 1.3762 pp |
| Nearest-centroid macro-F1 | 85.3457% | 1.4578 pp |
| Gaussian Naive Bayes accuracy | 82.6006% | 1.1331 pp |
| Majority-class accuracy | 61.8658% | 1.6340 pp |
| Simulated fault-diagnostic sensitivity | 88.9472% | 1.2983 pp |
| Simulated fault-diagnostic specificity | 89.1237% | 0.2388 pp |

The 20-permutation negative-control gate passed in all ten seed reports. The per-seed held-out scenario-group counts were 86–96; group-bootstrap intervals based on 5,000 resamples were estimable in all ten seeds. These are conditional synthetic-simulator intervals, not physical-world uncertainty intervals.

## 4. Material scientific limitations

1. KNOWN coverage is only 27.41%; 72.59% of records are UNKNOWN. This abstention burden is a primary result and may limit practical utility.
2. The learned nearest-centroid and Gaussian NB baselines predict the binary simulator latent-hazard target, not the three-state KNOWN/UNKNOWN decision. They are not end-to-end hazard decision systems.
3. The deterministic evidence rule is a generator-consistent comparator, not an independent learned predictor or independent scientific validation.
4. Matched per-sensor thresholds, naive OR/majority fusion and late-fusion comparators remain NOT RUN.
5. A complete risk–coverage/selective-risk analysis and learned end-to-end three-state predictor remain NOT RUN.
6. The sensor-response and latent-target assumptions need an independently implemented synthetic generator/simulator to test generator dependence.
7. Practical false-safe cost thresholds and multiple-comparison policy are not yet frozen for confirmatory interpretation.
8. Novelty, data-rights and claim-level prior-art reviews remain open.

Physical sensor trials, real-home data and physical hazard-source experiments were not performed. They are optional external-validity extensions for the declared synthetic-only claim, not universal prerequisites for completing it.

## 5. Provenance discrepancy requiring reconciliation

The workflow run metadata reports HEAD SHA `30262028b6f91812952d12c7cea2aa0cd0f75d68`, while the embedded `h02_priority_execution_report.json` declares `repository_commit=95366ef55632b3d6dbfdd75a5bbb2880cc9fdf58`. These values differ. The artifact's integrity is verified, but the embedded commit identifier must not be represented as the workflow checkout SHA until the discrepancy is reconciled.

## 6. Disposition

- Synthetic execution and artifact integrity: PASS.
- Per-seed structural and semantic audits: PASS (10/10).
- Scientific gate: HOLD.
- Evidence-complete: NO.
- G6-qualified: NO.
- Professor-review ready: NO.
- Submission-ready: NO.

This run is exploratory synthetic evidence. It is not an independent confirmatory replication because it uses the same deterministic seed list after earlier sample-size adjustments. Preserve prior runs and negative results; do not pool overlapping sample-size runs as independent replications.
