# PUI89 — All-12 Ten-Seed Synthetic Evidence Audit

**Audit date:** 2027-01-02  
**Repository:** `Pui89/PUI89-Research`  
**Experiment source commit:** `adfd3bffb35166e81a0a020f443222622f009276`  
**Workflow:** [Run #53200873905](https://github.com/Pui89/PUI89-Research/actions/runs/53200873905)  
**Artifact:** `pui89-ten-seed-all-12-synthetic-evidence`, ID `18426905374`  
**Artifact ZIP SHA-256:** `0bc4ce660fb78fc259ca37fc1043eff4661861289b2cd726c28e986982208464`  
**Portfolio disposition:** HOLD — synthetic execution completed, scientific gates not passed.

## 1. Execution and independent integrity audit

The workflow executed ten deterministic seeds (`8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901, 98901`) at 1,200 records per topic per seed. It produced 120 topic datasets and 144,000 synthetic records.

Independent checks after artifact download:
- All 173 files listed in the portfolio artifact manifest were present with declared byte sizes and SHA-256 hashes: **173/173 verified**.
- All 120 topic JSONL files contained exactly 1,200 records.
- No duplicate `record_id` values were found within any topic/seed dataset.
- No `scenario_group_id` appeared in more than one split in any of the 120 datasets.
- Structural, semantic, hash and split-audit stages passed for all ten seeds.
- All 12 topic negative-control statuses were PASS in all ten seed reports.

The workflow nevertheless returned HOLD. Each seed generated all 12 datasets and computed topic metrics, but the integrated scientific-metrics gate reported 11/12 topics with complete metrics because H02 had fewer than the required 20 known held-out scenario groups in every seed. Consequently, the multiseed orchestrator reported `completed_seed_count=0`: this is the fail-closed portfolio-gate result, not a claim that no datasets or metrics were generated.

The run is **SYNTHETIC_ONLY**. Deep-learning training, real-world validation and physical validation were not performed. The 60 cross-product workstream entries are screening records, not executed transfer experiments.

## 2. Ten-seed results — record-level classification baselines

![Figure 1. Mean nearest-centroid accuracy and majority-class reference across eligible portfolio topics. N02 is excluded by canonical scope; N01's majority field is omitted because it failed baseline audit.](../figures/all12_baseline_vs_majority.svg)

Values are mean ± sample SD across ten deterministic seeds. The 95% intervals are Student-t intervals across the ten seed-level metrics; they describe variation across generator seeds and are not physical-world confidence intervals. Group-bootstrap intervals were computed within each seed.

| Topic | Accuracy % (mean ± SD) | 95% seed-level t interval | Macro-F1 % (mean ± SD) | 95% seed-level t interval | KNOWN/test coverage % | Mean held-out groups | Group-bootstrap CI estimable |
|---|---:|---:|---:|---:|---:|---:|---:|
| C01 | 75.61 ± 3.74 | 72.94–78.28 | 61.70 ± 4.07 | 58.79–64.62 | 91.38 ± 1.71 | 81.6 | 10/10 |
| H01 | 93.95 ± 1.22 | 93.08–94.83 | 93.80 ± 1.25 | 92.90–94.69 | 100.00 ± 0.00 | 133.2 | 10/10 |
| H02 | 96.34 ± 1.77 | 95.07–97.60 | 93.39 ± 3.32 | 91.01–95.77 | 18.10 ± 1.30 | 14.6 | **0/10** |
| M01 | 82.02 ± 3.32 | 79.65–84.40 | 64.43 ± 3.68 | 61.80–67.06 | 71.99 ± 2.35 | 54.8 | 10/10 |
| M02 | 66.27 ± 4.62 | 62.96–69.57 | 65.92 ± 4.56 | 62.65–69.18 | 73.73 ± 3.17 | 57.2 | 10/10 |
| N01 | 74.57 ± 2.65 | 72.67–76.46 | 67.44 ± 5.00 | 63.86–71.01 | 95.45 ± 1.75 | 124.1 | 10/10 |
| S01 | 81.88 ± 3.70 | 79.23–84.52 | 61.77 ± 3.62 | 59.18–64.36 | 96.25 ± 1.33 | 65.0 | 10/10 |
| S02 | 63.89 ± 2.50 | 62.10–65.68 | 62.71 ± 2.49 | 60.93–64.49 | 67.06 ± 2.86 | 205.6 | 10/10 |
| V01 | 84.00 ± 3.11 | 81.78–86.22 | 72.46 ± 3.33 | 70.08–74.84 | 68.60 ± 2.11 | 65.0 | 10/10 |
| V02 | 96.83 ± 1.46 | 95.79–97.88 | 96.80 ± 1.47 | 95.75–97.86 | 28.06 ± 2.30 | 31.6 | 10/10 |

**N02 is deliberately excluded from accepted research claims.** The Canonical Registry v1.3 and Scope Lock Policy still mark N02 PROPOSED / DOCUMENTED ONLY with Novelty HOLD and do not claim implementation, training or testing. Although this artifact contains an N02 dataset and baseline output, accepting those metrics as N02 research evidence would conflict with the current canonical scope. Preserve the output for provenance and audit history; do not use it as a paper result unless the Founder approves the required scope change and synchronized registry update.

## 3. C02 — geometric localization

C02 used calibrated four-view pinhole projections with known correspondences and synthetic pixel noise. Across ten seeds, mean 3D position error was 0.06933 ± 0.00395 m; P95 error 0.21954 ± 0.02405 m; range MAE 0.06911 ± 0.00395 m; reprojection RMSE 0.19666 ± 0.00646 px; nominal 95% position coverage 96.98 ± 1.08%; and range coverage 97.12 ± 1.31%. Mean held-out groups were 35.8.

Although all ten seed-level group-bootstrap intervals were estimable, the lower bound of the 95% position-coverage interval reached or exceeded 95% in only **3/10** seeds. This does not establish robust nominal group-level calibration. The mean single-view median-range comparator error was 4.50187 ± 0.11605 m; this is a weak sanity-check comparator, not a state-of-the-art method. No RGB detector, correspondence discovery, physical camera calibration, orchard imagery or field measurement was tested.

## 4. Baseline interpretation and negative findings

The majority-class reference exposes important limitations:
- M01 nearest-centroid accuracy was below the majority-class reference in **10/10** seeds.
- S01 was below the majority reference in **10/10** seeds.
- V01 was below the majority reference in **10/10** seeds.
- S02 was below the majority reference in **7/10** seeds; its mean accuracy (63.89%) was below the mean majority reference (65.68%).
- M02 was below the majority reference in 2/10 seeds, although its across-seed mean accuracy exceeded the mean majority reference.
- C01, H01, H02 and V02 exceeded their corresponding majority references in the reported seeds.
- The N01 majority-reference field is not interpreted because its reported value is not a credible majority-class reference for this task and requires a separate baseline implementation audit.

A negative-control PASS means the specified permutation/control gate passed; it does not establish causal identification, physical validity, novelty or operational readiness.

## 5. Topic-specific evidence boundaries

- **C01:** This all-12 run evaluates structured synthetic appearance features. It is not the separate procedural RGB-image benchmark and not evidence of biological maturity, cultivar or harvest readiness.
- **C02:** Structured geometric triangulation with known camera calibration and correspondences; not image-based perception or physical orchard validation.
- **H01:** Synthetic identity-free occupancy scenarios; no real-home privacy attack, non-linkability study or privacy-utility validation.
- **H02:** Low KNOWN coverage and fewer than 20 held-out groups in this all-12 run. A later dedicated H02 priority-lane run is separate and must not be conflated with this artifact.
- **M01:** Simplified synthetic flood-depth/hazard features; no rider-view RGB/depth imagery or physical scooter/flood trial.
- **M02:** Synthetic yaw/stability features; no validated two-wheel/rider/tire/contact dynamics or physical riding test.
- **N01:** Generated records remain event-conditioned feature examples; this artifact does not establish continuous time-series episode reconstruction, clock-drift handling or temporal boundary metrics.
- **S01:** Synthetic terrain measurements and rule-derived robot-conditioned labels; no physical quadruped, gait or terrain trial.
- **S02:** Synthetic source decomposition; classifier below majority in most seeds. Generator/estimator similarity creates inverse-crime risk despite passing the specified negative control.
- **V01:** Synthetic scenario-state evidence; no continuous synchronized vehicle trajectory, road test or wading safety validation.
- **V02:** High KNOWN-only scores coexist with low coverage; the artifact does not establish a deployable learned abstention system or vehicle safety.

## 6. Portfolio disposition

| Gate | Result |
|---|---|
| Canonical structural governance | PASS in workflow preflight |
| Dataset hashes, record counts and split isolation | PASS in independent artifact audit |
| Ten-seed generation | Executed for all 12 IDs; portfolio gate HOLD |
| Topic negative controls | PASS 10/10 for all 12 generated outputs |
| Complete synthetic metrics | 11/12 per seed; H02 group-CI gate missing |
| N02 evidence admissibility | HOLD — current registry prohibits accepting its run as research evidence |
| Real-world / physical validation | NOT PERFORMED |
| Novelty clearance | NOT ESTABLISHED |
| G6 / Professor Review Ready | NOT PASSED |

**Decision:** This artifact supports additional synthetic results sections for eligible topics, with the stated limitations. It does not make any paper evidence-complete or G6-qualified. Continue topic workstreams independently; do not let H02 or N02 block other topics, and do not promote N02 output against the current registry.

## 7. Reproducibility

The immutable artifact is available from workflow run #53200873905, artifact ID 18426905374. Its ZIP SHA-256 is recorded above. The run used ten seeds, 1,200 records per topic per seed, two total CPU workers and no deep-learning training. The artifact contains per-seed JSONL datasets, manifests, integrated baseline reports, per-seed audit reports, workstream plan and workstream evidence-screen report.