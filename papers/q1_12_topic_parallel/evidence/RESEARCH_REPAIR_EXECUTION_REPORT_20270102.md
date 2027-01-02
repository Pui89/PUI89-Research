# PUI89 — 12-Paper Scientific Validation & Research Repair
## Execution Report — 2027-01-02

**Scope:** Canonical 12 topics; evidence-first; synthetic-only local execution; no journal submission, merge, publication, paid service, or external manuscript upload.

**Overall status: DEVELOPMENT / Q1 HOLD.** This report records actual work completed and explicitly distinguishes code/test validation from scientific validity and external review.

## 1. Baseline inspected

Inspected the consolidated release archive and verified the presence of 12 Markdown manuscripts, 12 PDFs, 12 DOCX files, 12 supplementary folders, the evidence register, 12 topic experiment configurations, research tools, and automated tests. The original build report states that the 8-page count is generic A4 rendering rather than journal-template compliance; it also records N02 as proposed/documented only and literature verification as preliminary.

The canonical registry remains authoritative: `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`. No title or scope was changed.

## 2. Code and test repairs

### 2.1 S02 preflight target mismatch

The generator and semantic validator declared the S02 ground-truth target as `terrain_induced_vs_robot_originated_vibration_source_attribution`, while `research_tools/preflight_synthetic_baseline.py` expected the obsolete string `terrain_vibration_vs_robot_anomaly_attribution`. This caused the preflight to reject every S02 record even though generated records matched the canonical semantic target.

Correction: aligned the preflight mapping to the canonical semantic target and added a regression test asserting that the preflight target registry exactly matches `pui89_core.synthetic_semantics.EXPECTED_TARGETS`.

### 2.2 Test discovery and governance

- Added `tests/conftest.py` to make the project root and `src/` importable in clean local pytest runs.
- Strengthened the governance guard so a headerless compact topic row cannot silently substitute a non-canonical title when its product cell matches the canonical product.
- Added fallback lookup for the packaged canonical registry under `source_evidence/docs/`.

### 2.3 Actual test execution

Command: `PYTHONPATH=.:src pytest -q --disable-warnings --maxfail=10`

Result: **149 passed, 14 warnings, 3 subtests passed** (23.81 seconds) in the repaired local source tree.

Structural governance check with `--skip-links`: **PASS — 12 canonical topic IDs**. This is structural only, not scientific, novelty, legal, physical, or journal validation.

The full local-package link check reports 98 missing/escaping relative links in the extracted release archive. The archive has a flattened delivery layout and does not contain every linked repository-relative figure/evidence/document path. Treat this as a package/source-tree completeness HOLD; do not infer that the full GitHub repository has the same 98 defects.

## 3. Actual synthetic generation and audit

### 3.1 Main generation run

Command: `run_q1_local_pipeline.py --output-dir runs/repair_validation_seed8901 --count 1200 --seed 8901 --workers 4 --timeout 900 --authorize-synthetic-baseline`

The outer execution window expired during the combined pipeline. Generation and audit artifacts were completed and inspected:

- 12/12 topics generated.
- 1,200 records per topic; 14,400 total.
- `audit_report.json`: **PASS**, 14,400 records audited, zero problems.
- Manifest records generator version, split policy, scenario-group counts, per-topic SHA-256 and synthetic-only status.
- The subsequent model/baseline stage did not complete in this run: **NOT RUN / TIME-LIMITED**, not PASS.

After correcting the S02 mapping, direct preflight returned `HOLD_TRAINING_NOT_AUTHORIZED` with zero problems. This is the expected fail-closed result because preflight is not authorization to train.

### 3.2 Small exploratory end-to-end baseline

Command: `run_q1_local_pipeline.py --output-dir runs/repair_smoke_seed8902 --count 120 --seed 8902 --workers 2 --timeout 90 --authorize-synthetic-baseline`

Generation, audit and classical baseline all completed. This smoke run has only 120 records per topic and is not confirmatory or suitable for replacing manuscript results.

| Topic | Synthetic test accuracy | Macro-F1 | Test label coverage | Majority accuracy | Interpretation |
|---|---:|---:|---:|---:|---|
| C01 | 0.967 | 0.897 | 0.938 | 0.600 | Exploratory baseline; tiny test set |
| C02 | N/A | N/A | 1.000 | N/A | Geometric baseline; uncertainty calibration HOLD; only 16 test groups, too few for configured group CI |
| S01 | 0.667 | 0.400 | 0.900 | 1.000 | Below majority baseline; HOLD |
| S02 | 0.882 | 0.871 | 0.654 | 0.647 | Synthetic classification only; not source reconstruction |
| H01 | 0.958 | 0.952 | 1.000 | 0.333 | Synthetic occupancy utility only; no privacy-attack evidence |
| H02 | 1.000 | 1.000 | 0.160 | 0.250 | Very low known-label coverage; conditional accuracy is not overall hazard evidence |
| N01 | 0.739 | 0.805 | 0.958 | 0.000 | Exploratory event proxy; temporal reconstruction not established |
| N02 | 0.533 | 0.531 | 0.882 | 0.267 | Does not override proposed-only/novelty-HOLD status |
| V01 | 0.833 | 0.619 | 0.706 | 0.917 | Below majority baseline; HOLD |
| V02 | 1.000 | 1.000 | 0.326 | 0.467 | Low coverage; conditional accuracy does not establish calibrated abstention |
| M01 | 0.833 | 0.734 | 0.818 | 0.889 | Below majority baseline; HOLD |
| M02 | 0.769 | 0.768 | 0.684 | 0.500 | Simplified synthetic baseline only; no validated two-wheel dynamics |

These values are from one small smoke dataset, not ten-seed estimates, and must not be inserted into the main manuscripts as final results.

### 3.3 Ten-seed smoke orchestration

A ten-seed run was started at 120 records per topic per seed with a four-worker global cap. The execution window expired after two seeds completed. Both completed seeds produced `PASS_SYNTHETIC_6X12_PARALLEL_AUDIT`; remaining seeds were not completed. This is **2/10 completed**, not a ten-seed PASS. Earlier ten-seed evidence in the existing register remains separate and was not overwritten.

## 4. Preliminary literature and novelty signals

A preliminary web search surfaced direct prior art that narrows several novelty claims. This is not a systematic review, complete citation verification, or patent/FTO clearance.

| Topic | Directly relevant prior art surfaced | Immediate consequence |
|---|---|---|
| C01 | Coconut maturity/appearance and occlusion-aware cluster detection: DOI 10.1016/j.biosystemseng.2020.12.002; 10.3390/foods11233903; 10.1016/j.compag.2025.109979; 10.17485/IJST/v19i38.1293 | Cannot claim first coconut image classification, visual-variation handling or occlusion-aware coconut vision. Narrow to non-maturity operational taxonomy and benchmark only if utility is justified. |
| C02 | Occlusion-aware coconut-cluster detection and harvesting perception: DOI 10.3390/foods11233903; 10.1016/j.compag.2025.109979 | Must compare task boundary and 3D localization carefully; novelty HOLD pending full-text comparison. |
| S01 | Robot-centric/policy-dependent quadruped traversability: DOI 10.1109/TRO.2025.3645885; 10.1016/j.robot.2023.104494 | Robot-conditioned traversability is established prior art. Generic terrain classification is not novel; require a precise uncertainty contribution and independent validation. |
| S02 | Mobile-robot vibration source attribution using IMU/current and condition monitoring: DOI 10.3390/math11183804; 10.3390/math11163594; 10.3390/math11173682 | Terrain/system vibration distinction is already addressed. Classification alone cannot support a physics-guided source-separation claim; require signal decomposition/reconstruction and fair comparisons. |
| H01 | Privacy-preserving occupancy sensing: DOI 10.4218/etrij.2025-0022; 10.1007/s00521-023-09162-z; 10.1016/j.enbuild.2015.01.043 | Identity-free occupancy is not new by itself. Demonstrate privacy/utility trade-off, attack resistance, or a defensible new protocol. |
| H02 | Uncertainty/reliability-aware multimodal fire/smoke simulation with corruption/dropout: DOI 10.1016/j.array.2026.101124 | Strong adjacent prior art. Differentiate with a home-hazard evidence contract, fault model, calibrated abstention and leakage-free independent truth. |
| N01 | Targeted searches did not yet identify sufficiently close luggage-handling event reconstruction prior art. | No novelty conclusion possible. Broaden to baggage handling, package impact, inertial event segmentation and transport shock reconstruction. |
| N02 | Thermal fault diagnosis, RC/lumped thermal models, residual detection and fan degradation: DOI 10.1016/j.ijrefrig.2006.12.012; 10.1016/j.microrel.2016.01.020; 10.1016/j.ijheatmasstransfer.2021.121291; 10.1016/j.applthermaleng.2023.120277 | Thermal residual detection and cooling/fan degradation are established. N02 remains PROPOSED / NOVELTY HOLD pending distinct portable-luggage/edge-AI contribution. |
| V01 | Road-water depth estimation and vision-based flood depth: DOI 10.3390/s22228940; 10.3390/lubricants12010002; 10.1016/j.rsase.2025.101827; 10.1109/ACCESS.2026.3746267 | Road-water depth estimation is established. Vehicle-centric/adverse-condition combination needs a precise differentiated contribution and external validation. |
| V02 | Asynchronous multimodal fusion and sensor-fault resilient estimation: DOI 10.1109/JSYST.2026.3720665; 10.1016/j.ress.2026.113375; 10.1016/j.conengprac.2024.106192 | Asynchronous fusion and sensor-fault tolerance are established. Require a distinct risk formulation, calibrated abstention and coverage-risk contribution. |
| M01 | Road water-depth estimation from accelerometry and traffic images/vehicle geometry: DOI 10.3390/s22228940; 10.3390/lubricants12010002; 10.1016/j.rsase.2025.101827; 10.1109/ACCESS.2026.3746267 | Generic rider-view/flood-depth claims are high-overlap. Define what two-wheel-specific risk geometry adds beyond road-depth estimation and vehicle references. |
| M02 | Motorcycle roll-angle/state estimation and two-wheel dynamics: DOI 10.3390/s22228991; 10.1109/MetroAutomotive57488.2023.10219133; 10.4271/2023-01-1828 | Motorcycle dynamics/state estimation are established. A validated reduced-order model and distinct fault-detection question are required; simplified yaw thresholding is insufficient. |

## 5. Independent review

Internal topic-specific reviewer briefs exist. No Valency or third-party review session was launched; no external manuscript upload was performed. No external peer review has been received. External review remains **PENDING**.

## 6. Release gates

| Gate | Portfolio status | Evidence/limitation |
|---|---|---|
| G1 Literature/reference verification | HOLD | Preliminary search only; complete source-level DOI audit and systematic screening not done |
| G2 Novelty/contribution | HOLD | Direct prior-art overlaps identified; claim-level comparison and patent review incomplete |
| G3 Methodological validity | HOLD | Topic-specific design issues remain; S02 preflight defect repaired, but all construct/leakage issues not cleared |
| G4 Data/ground-truth integrity | PARTIAL PASS / HOLD | Generator consistency and split audit pass for seed 8901; independent physical/real-world GT absent |
| G5 Reproducible experiments | PARTIAL / HOLD | 149 tests pass; one exploratory 12-topic baseline completed; 1,200-record baseline time-limited; ten-seed smoke 2/10 |
| G6 Baseline/statistics | HOLD | Small exploratory test splits; C02 calibration not met; S01/V01/M01 below majority; H02/V02 low coverage |
| G7 Robustness/limitations | HOLD | Synthetic stress only; no sim-to-real robustness |
| G8 Independent review | PENDING | No external review received |
| G9 Journal scope/guidelines | NOT RUN | No target journal selected/verified |
| G10 Final files | HOLD | Generic PDFs within 8 pages; journal template and archive link completeness not established |

## 7. Priority repair queue

1. S01, V01, M01: investigate below-majority performance and improve task-specific estimands/baselines.
2. H02, V02: address low coverage and report risk-versus-coverage, not conditional accuracy alone.
3. C02: improve uncertainty calibration and obtain enough independent scene groups.
4. S02: implement actual signal decomposition/reconstruction metrics.
5. N02: implement thermal network and compare with RC/lumped observer/fan-fault prior art; retain novelty HOLD.
6. N01: broaden literature search and implement full temporal reconstruction.
7. M02: validate reduced-order two-wheel dynamics against an independent reference model.
8. C01/H01: complete taxonomy/privacy construct validation and external-domain tests.
9. Complete DOI/full-text audit, systematic search logs, patent-family screening and journal selection for all 12.

## 8. Final decision

No manuscript is Q1-READY. No real-world or physical validation is claimed. Synthetic visual panels are schematics, not data. Small smoke-run metrics must not replace manuscript results. Code repairs are on this development branch only; the branch has not been merged to `main`, published as a release, or submitted to a journal.

**Final portfolio disposition: Q1 RELEASE HOLD.**

---

# Post-Report Execution Addendum — 2027-01-03

This addendum extends, and does not overwrite, the 2027-01-02 baseline report. It records additional local re-executions and manuscript corrections on the same development branch. It does not change the portfolio disposition from DEVELOPMENT / Q1 HOLD.

## A. N01 temporal 10-seed re-execution and evidence reconciliation

- Added the archived evaluator `research_tools/n01_temporal_10seed_eval.py` and machine-readable report writer `research_tools/n01_temporal_10seed_evidence_writer.py`.
- Verified the evaluator and writer Git blob SHAs against the local source copies.
- Re-executed ten seeds (600 trajectories per seed, 120 frames each): 6,000 trajectories and 720,000 frames total.
- All ten trajectory split-leakage checks passed.
- Nearest-centroid accuracy: 0.97667 (SD 0.01772); macro-F1: 0.97505 (SD 0.02045).
- Gaussian Naive Bayes accuracy and macro-F1: 1.000 in all ten seeds; this is a synthetic target-separability warning.
- Deterministic group-level negative-control gate: 9/10 seeds passed; seed 18901 remains HOLD.
- Corrected pooled frame F1: 0.77990 (SD 0.02464); frame recall: 0.63981 (SD 0.03323); event-sequence detection recall: 0.82222 (SD 0.04506); onset/offset MAE: 0.04505/0.06548 s.
- The first JSON artifact's frame metrics did not reproduce and has been explicitly marked SUPERSEDED. Manuscript, supplementary materials and evidence report now use the reproduced evaluator output. The reconciliation is documented in `evidence/N01_TEMPORAL_10SEED_EVIDENCE_20270103.md`.
- N01 disposition remains **C — SCIENTIFIC HOLD** because of one failed negative-control seed, perfect Gaussian NB separability, uncalibrated threshold, single-generator dependence and no physical validation.

## B. H02 current-branch 10-seed re-execution

- Re-executed `research_tools/run_h02_priority.py` with 3,600 records per seed and ten unique seeds (36,000 synthetic records).
- Verified the local source copies of the H02 runner, dataset generator, semantic registry, outcome auditor and baseline code against current-branch Git blob SHAs.
- All 10/10 seeds completed with structural and semantic execution checks.
- Recomputed all 31 artifact SHA-256 entries: 31/31 matched, zero mismatches.
- KNOWN coverage: 27.4083% (SD 0.6587 pp); UNKNOWN: 72.5917%.
- Nearest-centroid accuracy on KNOWN records: 0.930909 (SD 0.033170); macro-F1: 0.882341 (SD 0.047161); Gaussian NB accuracy/macro-F1: 1.000.
- Simulated fault-diagnostic sensitivity/specificity: 0.889472/0.891237.
- Local H02 tests: 7 passed. These are local source-snapshot tests, not a GitHub Actions run.
- The separate H02 repair ZIP associated with commit `2a8c572...` belongs to a branch that is diverged from the current development branch and reports different model scores. It is not mixed into current-branch manuscript evidence.
- H02 disposition remains **C — SCIENTIFIC HOLD** because of high UNKNOWN burden, generator-defined labels, perfect NB target reconstructibility, missing per-sensor/naive fusion comparators, incomplete risk–coverage analysis and no physical validation.

## C. Test execution and remaining portfolio status

- N01 temporal evaluation + temporal sequence tests on the local source snapshot: **27 passed**.
- H02 evidence outcome + priority runner tests: **7 passed**.
- Current core source files were checked against the development branch by Git blob SHA. These local tests are not GitHub Actions results.
- N01 and H02 manuscripts and supplementary/evidence documents were updated. No external peer review was received, no target journal guidelines were verified, no patent/FTO clearance was completed, and no physical validation was performed.
- No merge to `main`, release publication, journal submission, external manuscript upload or paid service was performed.

**Portfolio disposition remains Q1 RELEASE HOLD.** This addendum records reproducible synthetic software execution and corrected evidence only; it does not certify novelty, external validity, physical safety or Q1 submission readiness.

## D. S01 / V01 / M01 generator-aligned physics-rule diagnostic

- Added `research_tools/physics_rule_baselines.py` and five unit tests; local test result: **5 passed**.
- Executed ten seeds × 3,600 records for each of S01, V01 and M01: **108,000 synthetic records total**. Structural/semantic audits passed and scenario-group-disjoint splits passed; held-out group counts were 66, 68 and 57 per seed respectively.
- S01 conservative interval rule: 99.973% conditional accuracy at 83.659% coverage; direct rule 97.59% accuracy. V01: 99.936% conservative accuracy at 95.710% coverage; direct rule 99.13%. M01: 99.980% conservative accuracy at 85.927% coverage; direct rule 98.38%.
- The same run's nearest-centroid baselines remained weak (S01 81.26%, V01 84.74%, M01 82.94%) and majority references were 94.80%, 89.92% and 94.47% respectively.
- These are **generator-aligned reference heuristics** that deliberately reuse the exact thresholds defining simulator ground truth. Their high conditional scores expose target reconstructibility; they are not independent novel methods, image-perception results, calibrated physical uncertainty or evidence of real robot/vehicle/scooter performance.
- The run used structured scalar/geometry measurements, not RGB imagery. The existing schematic 2D visual renderer is not a calibrated perspective scene renderer and was not represented as an image-based benchmark.
- Evidence and limitations are recorded in `evidence/S01_V01_M01_PHYSICS_RULE_DIAGNOSTIC_20270103.md`. S01, V01 and M01 remain **C — SCIENTIFIC HOLD** until independent ground-truth mechanisms, actual perspective image benchmarks, robustness, calibration and physical reference validation are implemented.

## E. Expanded local test run

The full pytest suite in the local packaged source snapshot completed with **157 passed, 14 warnings, and 3 subtests passed in 21.60 seconds**. This was a local run, not GitHub Actions. The N01/H02/S01/V01/M01 source modules used for the new experiments were individually checked against current-branch Git blob SHAs; this does not assert that every file in the packaged snapshot is byte-identical to the branch.

## F. V02 freshness-aware asynchronous fusion diagnostic

- Added `research_tools/v02_async_fusion_baselines.py` and four unit tests; local test result: **4 passed**.
- Executed ten seeds × 3,600 records: **36,000 synthetic V02 records**. All structural/semantic audits and scenario-group split checks passed; held-out group counts were 68–76 per seed.
- Freshness-aware scalar fusion achieved 96.87% conditional accuracy and 96.86% macro-F1 at 28.32% coverage of all test records; selective risk 3.13%, false-safe 3.14%, false-alarm 3.12%.
- Synchronous mean scored 97.45% and quality-weighted fusion 97.31% at the same coverage; the proposed freshness-weighted rule did not improve accuracy on this static synthetic task.
- Under single-sensor dropout or stale timestamp, coverage fell to 9.03%; under a +0.25 sensor bias, coverage was 9.78%. This shows fail-closed abstention with a large coverage cost.
- The generator has one static latent risk state per record; the KNOWN gate shares the same quality/age/spread thresholds as the fusion gate. No time-varying state, event-time alignment, out-of-order packet processing, dynamic state prediction, real sensor streams or physical vehicle validation were tested.
- V02 remains **C — SCIENTIFIC HOLD**. The experiment is a freshness-aware scalar fusion diagnostic, not completed asynchronous temporal vehicle-risk estimation. Full evidence is in `evidence/V02_ASYNC_FUSION_DIAGNOSTIC_20270103.md`.

### Expanded suite after V02 additions

After adding the V02 diagnostic and its tests, the full local packaged-source pytest suite completed with **161 passed, 14 warnings and 3 subtests passed in 23.20 seconds**. This supersedes the earlier 157-test count above. It remains a local test run, not GitHub Actions.

## G. H01 synthetic cross-session linkability and privacy–utility diagnostic

- Added `research_tools/h01_privacy_linkability_attack.py` and three unit tests; local tests: **3 passed**.
- Executed ten seeds, 100 synthetic households per seed, five sessions per household and 24 hourly bins per session: 5,000 sessions and 120,000 household-hour observations.
- With no added noise, occupancy accuracy/F1 were 97.94%/96.86%, but cross-session linkability reached 14.43% top-1 and 38.85% top-5 against random baselines of 1% and 5%.
- At synthetic noise sigma 0.50, top-1 linkability fell to 1.93% but occupancy accuracy fell to 71.28%; this is a synthetic utility/privacy trade-off, not a calibrated privacy mechanism.
- Household IDs were used only as attack-evaluation labels, not as estimator or attacker features. The attack used one nearest-distance linkage method and one synthetic routine family.
- No real-home data, formal differential privacy, demographic inference, stronger side-information attack or external validation was performed. H01 remains **C — SCIENTIFIC HOLD**. Evidence is in `evidence/H01_PRIVACY_LINKABILITY_DIAGNOSTIC_20270103.md`.

## H. Expanded full-suite verification after H01 additions

The full local packaged-source pytest suite now completes with **164 passed, 14 warnings and 3 subtests passed in 23.08 seconds**. This supersedes the previous 161-test count above. It is a local test run, not GitHub Actions; only source modules used in the current experiments were individually checked against current-branch Git blob SHAs.

## I. N02 engineering-only RC prototype (not canonical research evidence)

- Under the explicit implementation instruction, created a separate one-node RC thermal prototype under `prototypes/n02_rc_thermal_prototype_20270103/`; it is deliberately outside the canonical research evidence track.
- Ten seeds × 60 episodes = 600 synthetic 600-second episodes. RC residual observer sensitivity 72.53%, specificity 100%, mean detection delay 407.27 s; a fixed 70°C threshold baseline had 0% sensitivity.
- Energy-control simulation: fixed-high fan 2.000 Wh and mean peak 53.98°C; thermostat 0.1475 Wh and 57.35°C; PI control 0.0266 Wh and 59.40°C. No episode exceeded the synthetic 75°C limit.
- The observer misses 27.47% of degraded episodes and detects late; sensor-fault episodes are excluded as UNKNOWN and fault diagnosis is not implemented.
- The model is a synthetic one-node RC prototype, not a validated thermal network, battery/enclosure model, instrumented hardware result or novelty demonstration.
- **N02 Canonical Registry status remains PROPOSED / DOCUMENTED ONLY; Novelty HOLD.** Prototype metrics are not accepted as manuscript results and no scope promotion was made. The manuscript was updated only to disclose this separate non-admissible prototype.
