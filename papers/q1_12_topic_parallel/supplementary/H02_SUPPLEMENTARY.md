# H02 Supplementary Materials

This file contains material moved from the Main Paper to preserve the eight-page main-article limit without deleting the underlying technical record. It is supplementary, not additional empirical evidence.

## Extended figure set

![Figure 2. Shared 12-topic experimental design](../figures/PUI89_Fig2_Experimental_Design.svg)

![Figure 3. Simulator, sensor model and independent ground-truth separation](../figures/PUI89_Fig3_Simulator_GroundTruth_Separation.svg)

---

## Appendix A — Separation of hazard state, sensor health and evidence sufficiency

Let (h_t) denote the latent physical hazard state, (q_{j,t}) the health/freshness state of sensor (j), and (x_{j,t}) its observation. A useful generative decomposition is
[
x_{j,t}=g_j(h_t,eta_t)+b_{j,t}+epsilon_{j,t},
]
where (g_j) is the sensor response to physical state and nuisance conditions (eta_t), (b_{j,t}) is a fault-dependent bias or stuck component, and (epsilon_{j,t}) is stochastic measurement error. Sensor health (q_{j,t}) must be estimated separately from hazard state (h_t); otherwise a failed sensor may be misinterpreted as evidence of no hazard.

The decision output is (d_tin{	ext{HAZARD},	ext{NO_HAZARD},	ext{UNKNOWN}}). A false-safe error occurs when (h_t) indicates a hazard but (d_t=	ext{NO_HAZARD}). Report this error separately from false alarms. For each threshold policy, report hazard sensitivity, specificity, false-safe rate, evidence-state accuracy, calibration, detection delay and coverage (C=Pr(d_t
e	ext{UNKNOWN})). Risk–coverage curves should compare policies at matched coverage rather than hiding abstention burden.

The present 36,000-record priority run reports 27.41% mean KNOWN coverage and 72.59% UNKNOWN. Conditional latent-outcome sensitivity/specificity cannot be interpreted as unconditional hazard performance. The deterministic simulator's shared construction of inputs and labels also creates a target-reconstructibility risk; the 100% Gaussian NB score requires independent rule perturbation and feature-removal controls. Required baselines include per-sensor thresholds, rule-based fusion, naive/late fusion and an explicit sensor-health estimator. Physical validation requires independently calibrated reference instruments and safe controlled fault injection. These definitions do not upgrade the synthetic experiment to a real-home safety system.

---

## Reviewer-round refinement — evidence sufficiency and sensor-fault logic
Separate latent hazard H, sensor-health state F and evidence sufficiency E. The decision must distinguish hazard, supported no-hazard and insufficient evidence; a failed or unavailable sensor is not evidence that a hazard is absent. Audit whether simulator hazard labels are independently generated from model inputs to exclude target/input coupling. Report sensitivity/specificity conditional on known cases together with known-case coverage, UNKNOWN rate, false reassurance and false alarm rates. The existing high UNKNOWN share means conditional sensitivity/specificity cannot be presented without the coverage burden. Build a fault matrix for dropout, stuck-at, drift, saturation, delay, bias, contradiction and common-mode failure; report results by fault class. Include negative controls with nuisance conditions but no hazard, and contradictory-modality tests where one source is faulty. Calibration must use held-out data and be stratified by fault/hazard class. User-facing output must not imply “safe” when evidence is insufficient. This remains an evidence-assessment aid, not a certified alarm or substitute for smoke/gas detectors. Physical testing should use safe bench stimuli and calibrated sensors, not dangerous hazards in occupied homes.

**Reviewer decision:** Major revision. The dedicated synthetic run is useful but exposes abstention burden and unresolved target/input coupling; complete fusion baselines and bench validation before safety claims.


---

### 7.7 Latest ten-seed priority run — 3,600 records per seed

After the 1,200- and 2,400-record runs left some seeds below the predeclared minimum of 20 KNOWN-label-bearing held-out groups, a 3,600-record-per-seed run was executed. It generated 36,000 synthetic records across the same ten deterministic seeds. All ten seeds had 20–29 KNOWN test groups and the runner marked group-bootstrap intervals estimable in every seed. The per-seed summary is:

| Seed | KNOWN | UNKNOWN | KNOWN coverage | Conflicts | KNOWN test records | Test groups | Nearest-centroid accuracy | Macro-F1 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8901 | 962 | 2,638 | 26.72% | 765 | 136 | 25 | 92.65% | 86.92% |
| 18901 | 1,015 | 2,585 | 28.19% | 761 | 144 | 29 | 86.81% | 79.75% |
| 28901 | 964 | 2,636 | 26.78% | 811 | 149 | 28 | 97.32% | 95.34% |
| 38901 | 974 | 2,626 | 27.06% | 770 | 159 | 26 | 89.31% | 84.59% |
| 48901 | 1,032 | 2,568 | 28.67% | 740 | 171 | 26 | 94.74% | 87.53% |
| 58901 | 1,003 | 2,597 | 27.86% | 749 | 161 | 28 | 93.17% | 87.19% |
| 68901 | 984 | 2,616 | 27.33% | 776 | 162 | 25 | 90.74% | 85.22% |
| 78901 | 965 | 2,635 | 26.81% | 782 | 155 | 27 | 96.77% | 94.63% |
| 88901 | 993 | 2,607 | 27.58% | 773 | 162 | 20 | 94.44% | 90.67% |
| 98901 | 975 | 2,625 | 27.08% | 737 | 159 | 22 | 94.97% | 90.51% |
| **Mean (SD)** | **986.7** | **2,613.3** | **27.41% (0.66 pp)** | **766.4** | **155.8** | **25.6** | **93.09% (3.32 pp)** | **88.23% (4.72 pp)** |

Across all 36,000 records, 9,867 were KNOWN (27.41%), 26,133 were UNKNOWN (72.59%), and 7,664 contained same-family conflicts (21.29%). Among KNOWN records only, the pooled latent-outcome confusion counts were TP=5,691, FP=64, FN=20 and TN=4,092, corresponding to sensitivity 99.65%, specificity 98.46%, false-safe rate 0.35%, false-alarm rate 1.54% and selective accuracy 99.15%. The UNKNOWN records contained 8,012 latent hazard-present cases and 18,121 latent no-hazard cases. Only 41.62% of latent hazard-present records and 18.66% of latent no-hazard records were KNOWN. The low coverage and conditional nature of these rates are central results, not secondary caveats.

Across 180,000 channel instances, the simulated health diagnostic yielded TP=7,959, FP=18,604, FN=988 and TN=152,449: sensitivity 88.96%, specificity 89.12% and accuracy 89.12%. These values describe the generator's overlapping synthetic health-score distributions, not real sensor diagnostics. Nearest-centroid mean accuracy was 93.09% (SD 3.32 pp), macro-F1 88.23% (SD 4.72 pp); Gaussian NB achieved 100% accuracy and macro-F1 in every seed, which is a warning that the generated KNOWN target remains highly reconstructible. The 20-permutation label-control negative-control gate passed in all ten seeds.

The group-count requirement is now met for this run, but the sample-size increase was chosen after inspecting earlier runs and reused the same deterministic seed list. The 3,600-record results must therefore be treated as an exploratory sample-size adjustment, not an independent confirmatory replication. A future confirmatory run needs a frozen protocol, fresh seeds or independently specified scenario groups, sealed test data, justified practical-significance threshold and multiplicity policy. Per-sensor threshold, naive OR/majority fusion and other independent comparators remain unimplemented; the learned baseline still predicts only within KNOWN records, not the complete three-state decision. The complete audit and hashes are in [the 3,600-record evidence report](../evidence/H02_TEN_SEED_3600_RECORD_EVIDENCE_20270102.md).

![Figure H02. KNOWN versus UNKNOWN coverage and conditional hazard/fault diagnostic metrics in the ten-seed synthetic priority run.](../figures/H02_evidence_coverage.svg)
