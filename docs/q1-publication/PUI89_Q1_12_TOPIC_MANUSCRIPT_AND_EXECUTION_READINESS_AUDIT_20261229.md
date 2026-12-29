# PUI89 — 12-Topic Q1 Manuscript and Execution Readiness Audit

**Audit date:** 29 December 2026  
**Branch:** `q1-12-topic-implementation-sprint-2026-12-29`  
**Scope:** 12 canonical research topics, their manuscript inventory, experiment specifications, portfolio runner and current evidence state.  
**Decision:** **NOT READY FOR JOURNAL SUBMISSION.** This audit records concrete source-level corrections and reproducible static checks. It does not claim that experiments, model training, independent validation, systematic review or physical validation have been completed.

## 1. Executive decision

The repository contains all 12 topic IDs and 12 topic-level experiment YAML specifications. All 12 YAML specifications were checked against the canonical registry using a text-equivalent reproduction of the repository validator's stated checks. The 12 topic dossier JSON records were also checked against the validator's required fields and canonical product/title mapping. Both source-level audits returned zero errors after the M01/M02 corrections recorded below.

This is **not the same as executing** `tools/validate_q1_experiment_configs.py`, `tools/validate_q1_submission_dossiers.py`, parsing YAML with a YAML parser, or running the full repository test suite. The repository could not be cloned into the available execution container because outbound DNS resolution for github.com failed. GitHub Actions were not dispatched because the available Actions quota is exhausted.

## 2. Manuscript inventory — all 12 topics

The repository contains **12 extended manuscript-draft files** in `docs/q1-publication/manuscripts/`, one per canonical topic. The three earlier extended drafts (C01, C02, S01) are 4.1–5.4 thousand words. The nine drafts added for H01, H02, S02, N01, N02, V01, V02, M01 and M02 are approximately 2.2 thousand words each. A second `papers/q1_12_topic_parallel/` directory contains 12 shorter working frameworks (approximately 1.7–1.9 thousand words each).

| Topic | Extended draft words | Draft state |
|---|---:|---|
| C01 | 4,108 | Extended methods-led draft; results unavailable; bibliography requires claim-level verification |
| C02 | 5,359 | Extended methods-led draft; results unavailable; bibliography requires claim-level verification |
| S01 | 5,437 | Extended methods-led draft; results unavailable; bibliography requires claim-level verification |
| S02 | 2,243 | Protocol-led full-paper structure; results pending; claim-level bibliography not frozen |
| H01 | 2,266 | Protocol-led full-paper structure; results pending; claim-level bibliography not frozen |
| H02 | 2,244 | Protocol-led full-paper structure; results pending; claim-level bibliography not frozen |
| N01 | 2,217 | Protocol-led full-paper structure; results pending; claim-level bibliography not frozen |
| N02 | 2,265 | Protocol-led full-paper structure; results pending; novelty HOLD; bibliography not frozen |
| V01 | 2,248 | Protocol-led full-paper structure; results pending; claim-level bibliography not frozen |
| V02 | 2,241 | Protocol-led full-paper structure; results pending; claim-level bibliography not frozen |
| M01 | 2,248 | Protocol-led full-paper structure; results pending; claim-level bibliography not frozen |
| M02 | 2,250 | Protocol-led full-paper structure; results pending; claim-level bibliography not frozen |

All 12 extended drafts contain structured abstract, introduction, related-work/novelty position, mathematical formulation, sensor model, synthetic-data/automatic-GT plan, baselines, experimental design, metrics/statistics, results, discussion, reproducibility/governance, declarations and references sections. The nine newer drafts explicitly state that results are pending and that their claim-level bibliography is not frozen. A references heading is not a verified bibliography.

**Manuscript decision:** 12/12 full-paper structures exist, but none is a submission-ready empirical paper. No experimental results are claimed. The nine newer drafts require substantial scientific expansion and verified references; all twelve require evidence-backed results, final technical editing, journal-specific formatting and independent review. Word counts are repository text counts, not journal word-limit assessments.

## 3. Experiment specification audit

### 3.1 Canonical alignment

- 12/12 experiment configuration files are present.
- 12/12 topic IDs match their filenames.
- 12/12 product names and canonical titles match the canonical registry.
- 12/12 specify group-disjoint splits and sealed test-set declarations.
- 12/12 preserve the synthetic-only evidence class and state that synthetic results are not physical evidence.
- 12/12 now contain the four required false flags: no human annotation, no manual label correction, no pseudo-labels, and no AI predictions as ground truth.
- 12/12 contain asset-level commercial-use/AI-training rights and provenance/SHA-256 gate declarations.

These are text-level declarations. They do not establish that datasets, rights, hashes, group assignments, sealed test files or GT are present or valid.

### 3.2 M01 and M02 corrections

The scooter topic configurations used inconsistent field names and omitted required rights/evidence declarations. Corrected on this branch:

- `manual_correction` → `manual_label_correction`
- `ai_prediction_as_ground_truth` → `ai_predictions_as_ground_truth`
- `frame_random_split_as_primary` → `random_frame_split_as_primary`
- Added the standard rights block with asset-level commercial-use/AI-training and provenance/SHA-256 requirements.
- Added `synthetic_results_are_physical_evidence: false`.

The text-equivalent audit then returned zero errors for M01 and M02 and all other ten topic configs. The actual Python validator remains NOT RUN.

## 4. Portfolio orchestrator correction

A blocking naming defect was found in `research_tools/run_q1_portfolio.py`: the runner scheduled the stage as `TEN_SEED_12_TOPIC_SYNTHETIC_EXECUTION`, but the report collector searched for `FIVE_SEED_12_TOPIC_SYNTHETIC_EXECUTION`. Consequently, a completed ten-seed child process could be omitted from the portfolio's collected result and the final report would incorrectly remain on HOLD.

Corrected:

- Added `find_stage()`, which returns a stage only when exactly one matching stage exists; duplicates fail closed.
- Changed the collector to request the exact ten-seed stage name.
- Renamed the report field to `ten_seed_execution_pass`.
- Added regression tests for correct selection and duplicate-stage rejection.

The isolated stage-selection regression was executed in a separate Python process: **3 assertions passed** (correct stage found, obsolete five-seed name not found, duplicate stage rejected). This is not a full repository test run and does not execute the portfolio pipeline.

## 5. Research design blockers by topic

| Topic | Required next scientific work before a defensible results section |
|---|---|
| C01 | Freeze the four external-appearance group ontology and measurable boundary rules; validate renderer/material/lighting shifts; independent appearance reference; compare HSV/texture/SVM/RF baselines; do not infer biological maturity. |
| C02 | Verify calibrated camera intrinsics/extrinsics and depth; independent 3D GT; compare triangulation/RGB-D geometry and occlusion strata; uncertainty coverage; do not equate localization with reachability. |
| S01 | Freeze robot morphology, gait, payload and contact envelope; validate terrain physics/GT; compare geometric support/clearance baselines; measure false-safe rate and calibration. |
| S02 | Resolve canonical vibration-source attribution and anomaly scope; freeze synchronized dynamics, injected fault taxonomy and source GT before generating results. |
| H01 | Define occupancy state and threat model; test re-identification and sensitive-attribute leakage; compare non-camera sensing under room/layout shifts; no persistent cross-session IDs. |
| H02 | Freeze supported-hazard / supported-no-hazard / insufficient-evidence states; sensor contradiction and fault matrix; no substitute-for-certified-alarm claim. |
| N01 | Freeze event ontology, rigid-body/contact model, sensor transforms and synchronization; evaluate event timing and impulse error; impact is not physical damage diagnosis. |
| N02 | Novelty HOLD; demonstrate identifiability of fan efficiency, airflow obstruction and thermal resistance under ambient/workload confounding; validate the thermal RC model against measured hardware before physical claims. |
| V01 | Build calibrated vehicle-view road/water geometry and adverse-weather scenarios; compare geometric depth/hazard baselines; no wading or safe-crossing claim. |
| V02 | Freeze asynchronous timestamp semantics, latency/jitter/fault model and risk/abstention endpoints; compare late fusion and alignment baselines; no vehicle control authority. |
| M01 | Establish camera/road-plane calibration and independent depth reference; quantify depth uncertainty and UNKNOWN cases; no dangerous floodwater riding test. |
| M02 | Use a declared two-wheel dynamics model and simulator; distinguish road disturbance, sensor fault and incipient instability; validate parameters independently before safety claims. |

The current experiment YAMLs still contain `TBD` values for generator revisions, primary endpoints, effect thresholds, train/validation/test fractions, uncertainty thresholds, sample-size rationale, run environment and hashes. These must be frozen before confirmatory evaluation.

## 6. Literature and novelty status

All 12 topics remain **G1 HOLD**. The preliminary prior-art screen is a lead list, not a systematic review. Initial search leads confirm that several proposed spaces are crowded:

- C01: coconut appearance/quality and maturity classification already appears in prior work, including DOI 10.1109/RIVF68649.2025.11365215 and DOI 10.1109/ICIC64337.2024.10956775.
- C02: multi-view RGB-D fruit localization under occlusion is directly addressed in *Computers and Electronics in Agriculture* (2026), DOI 10.1016/j.compag.2025.111221; orchard fruit 3D localization is also actively studied.
- S01: risk-aware quadruped traversability is already studied in TRIP (arXiv:2411.17134) and multi-cost quadruped traversability (DOI 10.1109/ACCESS.2024.3371579).
- S02: separating system-generated and terrain-induced mobile-robot vibration is already addressed in prior condition-monitoring research (DOI 10.3390/math11183804).
- H01: privacy leakage and privacy-preserving Wi-Fi sensing are active research areas, including DOI 10.1016/j.hcc.2024.100209 and DOI 10.1016/j.cose.2025.104594. Identity-free occupancy alone is not a novelty claim.
- H02: multimodal fire-image and sensor fusion has been experimentally studied (DOI 10.1016/j.engappai.2024.107939).
- V01/M01: camera-calibrated flood-depth estimation using LiDAR/DEM geometry already exists (DOI 10.1016/j.envsoft.2025.106572); a distinct vehicle/rider-view contribution must be demonstrated.
- M02: motorcycle state estimation using IMU and wheel encoders is established (DOI 10.1109/MetroAutomotive57488.2023.10219133).

These are search leads, not exhaustive reviews. For every topic, retrieve and assess lawful full text, verify publication/version and exact claims, inspect cited/citing work, and search relevant patent families/claims. Do not write “first”, “novel” or “state of the art” without this evidence. N02 remains an explicit HOLD.

## 7. Experimental execution and statistical requirements

The configured portfolio target is 10 independent seeds × 1,200 records/topic × 12 topics = **144,000 synthetic records**, before any optional additional analyses. This is a target, not an executed dataset.

Before opening any locked test set, freeze:

1. Generator code/version, parameter distributions, physical assumptions, seed list and deterministic GT rules.
2. Oracle/input separation and feature leakage exclusions.
3. Independent group keys and split manifests.
4. One primary endpoint and practically meaningful effect threshold per topic.
5. Baselines, ablations, negative controls, OOD/fault conditions and abstention policy.
6. Sample-size rationale and statistical analysis plan.

For each topic, retain per-seed records, group-level predictions, raw metrics, calibration and risk–coverage data, runtime/RAM, failure examples and SHA-256 hashes. Report mean, SD, 95% group/cluster-bootstrap CI, effect size and multiplicity-adjusted confirmatory comparisons. Synthetic-only results must be labelled synthetic-only and cannot establish sim-to-real transfer or physical safety.

## 8. Current execution state

| Activity | Status |
|---|---|
| 12 extended full-paper draft files (one per topic) | PRESENT; 3 extended 4.1–5.4k-word drafts and 9 protocol-led ~2.2k-word drafts |
| Results sections across all 12 manuscripts | PENDING; no experimental results claimed |
| Claim-level references in 9 newer manuscripts | NOT FROZEN; require verified primary sources |
| 12 experiment YAML text-equivalent contract checks | PASS, source-level only |
| 12 dossier JSON text-equivalent contract checks | PASS, source-level only |
| Actual Python dossier/config validators | NOT RUN |
| Full repository unit tests | BLOCKED — source checkout unavailable in execution container |
| Ten-seed synthetic generator | NOT RUN |
| 72-workstream plan and evidence screen | NOT RUN |
| Deep-learning training | NOT PERFORMED |
| Locked-test evaluation/statistics | NOT RUN |
| Independent GT verification | NOT RUN |
| Physical validation | NOT PERFORMED |
| Claim-level systematic novelty/patent review | NOT COMPLETE; G1 HOLD for all 12 |
| Q1 journal/year/category/fees verification | NOT COMPLETE |
| Journal submission | NOT READY |

## 9. Execution command when a real checkout is available

Run from the repository root using local CPU resources only:

```bash
python research_tools/pui89_governance_guard.py --root .
python tools/validate_q1_submission_dossiers.py
python tools/validate_q1_experiment_configs.py --root .
python research_tools/run_q1_portfolio.py --output-dir runs/pui89_q1_10seed --count 1200 --workers 12 --workstream-workers 12 --timeout 3600
```

The runner's 10-seed stage collection defect is now corrected on this branch. Use a new, empty output directory. Do not invoke GitHub Actions as the primary compute environment. If any preflight fails, fix and rerun the preflight before synthetic generation. Do not relax governance or rights gates to force a PASS.

## 10. Release decision

**Current decision: RESEARCH DEVELOPMENT / NOT SUBMISSION READY.** The next valid promotion requires actual local execution, retained synthetic experiment evidence, independent verification of generator/GT, complete claim-level literature and patent assessment, full manuscript expansion and technical editing, and journal fit/fee verification. Real-world and physical claims require separate lawful data and calibrated physical validation.

A Q1 quartile is a journal/category/year property, not a manuscript status. No manuscript is guaranteed acceptance, and none should be submitted with fabricated or placeholder results.


## 11. Additional code and manuscript audit — 29 December 2026

### 11.1 72-workstream planner product-name mismatch

A second blocking defect was found by tracing the actual build_execution_blueprint() call chain:

- tools/shared_ai_core/portfolio_12x6.json declares the sixth canonical product as AI Step-Through Scooter.
- tools/shared_ai_core/fast_track_coordinator.py previously required PUI89 AI Step-Through Scooter.
- validate_portfolio() compares the complete ordered product tuple, so the mismatch raises ValueError before a 72-workstream plan can be produced.

Corrected the coordinator's canonical tuple to match the repository's declared portfolio product name. Added a regression test that loads the checked-in 6×12 portfolio and asserts 6 products, 12 topics, 72 workstreams, 12 primary lanes and 60 adaptation gates.

The changed source and test were committed to this branch. A logic-level regression fixture was executed in the available Python runtime after the patch: PASS — 72 unique product-topic cells, 12 primary and 60 adaptation-review cells. This is not the repository's actual pytest execution; the full test remains pending a real checkout.

### 11.2 Direct manuscript content audit

A direct content scan of all 12 extended manuscript files confirms:

- All 12 files exist, but none contains completed, evidence-backed experimental results.
- The nine protocol-led drafts (S02, H01, H02, N01, N02, V01, V02, M01 and M02) explicitly mark Results as pending and state that the claim-level bibliography is not frozen. Their References sections are placeholders describing the sources that still need to be retrieved and verified; they are not populated reference lists.
- C01 has a short preliminary reference list and explicitly states it is incomplete.
- C02 has a preliminary screening set, including sources whose bibliographic metadata or claim-level relevance still require verification.
- C02 and S01 contain Results headings, but these are planned-result frameworks rather than completed empirical result sections; they must be populated only after valid experiments.
- Author declarations, data/code availability, ethics/privacy, journal selection and fee statements remain incomplete or conditional where applicable.

Therefore, the nine new drafts are structured protocols rather than completed empirical full papers. Their current word counts and section headings must not be mistaken for submission readiness.

### 11.3 Test execution boundary

The GitHub connector was used to inspect the branch source and commit the correction, but it does not execute the repository's Python test suite. The local Git clone attempt remains blocked by DNS/network access, and GitHub Actions were not dispatched because the Actions quota is exhausted. Accordingly:

- The new regression test is committed but NOT YET RUN under pytest.
- The repository's Python validators, YAML parser, complete pytest suite, generator, audit, baselines and 10-seed portfolio runner remain NOT RUN.
- No run artifacts, experimental metrics, confidence intervals, physical measurements or Q1 novelty clearance are claimed.

### 11.4 Updated code change record

- Portfolio orchestrator ten-seed stage-name fix and duplicate-safe collector: committed earlier on this branch.
- Scooter canonical product-name alignment in fast-track coordinator: committed in 6ad14d68d7849110148566b16ee177bbec9a14d0.
- Regression coverage for the canonical 6×12 portfolio: committed in be9d6e91fd2cf9587a854a224caee99873be53e4.

Updated release decision remains: NOT READY FOR Q1 SUBMISSION. The immediate engineering gate is to run the new test and the full repository preflight/test suite in an actual checkout, then execute the synthetic pipeline only if every fail-closed preflight passes. The scientific gates (verified references, novelty, rights, independent GT, frozen protocol, locked-test statistics and independent validation) remain separate and mandatory.


## 12. Second-pass source-level verification and updated prior-art leads

### 12.1 Reproduction of the current config-validator contract

Fetched the canonical registry and all twelve experiment YAML files from this exact branch revision, then reproduced the current `validate_q1_experiment_configs.py` text-level checks against the source text, including the validator's exact twelve required top-level sections, canonical identity, four disabled human/AI-labeling flags, group-disjoint split, sealed test, synthetic evidence boundary, rights/provenance declarations and N02 novelty HOLD.

Result: **12/12 topic configs, zero source-level contract errors**. This is an independent reproduction of the validator's regex/text contract, not execution of the Python validator and not YAML parsing. The validator itself explicitly reports `yaml_syntax_parser_used: false`; a real YAML parser and schema validation remain required.

Fetched the dossier JSON and reproduced its current structural contract: **12/12 unique topic records, canonical product/title alignment, required text/list fields, protocol-alignment declarations, shared no-human-label/no-pseudo-label/no-model-GT policy, minimum ten seeds, fail-closed Q1 gate and all five topic-collision controls; zero structural errors**. This does not verify the truth of the claims, references, protocols or evidence.

### 12.2 Additional prior-art collision leads discovered in the 2026 literature search

These are additional leads for claim-level screening, not novelty conclusions:

- **C01 — coconut appearance/maturity:** the 2026 IEEE conference paper *Coconut Bunch Intelligence System: Image-Based Maturity Classification and Nut Count Prediction* reports a 3,000-image, four-stage coconut maturity classification study. This is a direct overlap warning. C01 must distinguish its operational external-appearance grouping task from maturity classification, and cannot claim novelty from applying a new classifier alone.
- **C02 — coconut localization:** the 2026 *Computers and Electronics in Agriculture* paper *Multi-target recognition and picking point location for intelligent coconut picking* addresses coconut cluster/stalk/leaf recognition and picking-point localization. This directly overlaps the coconut perception and geometry domain; C02 needs a precise geometric/occlusion/uncertainty contribution and claim-level comparison.
- **S01 — traversability:** 2026 work on proprioceptive quadruped terrain recognition/slip estimation and a 2026 survey of legged-robot contact sensing show the field is advancing quickly. A generic terrain classifier or uncertainty head is not a sufficient contribution. S01 needs a frozen robot-conditioned physical feasibility definition and demonstrably better risk/false-safe calibration under held-out contact/terrain conditions.
- **H01 — identity-free occupancy/privacy:** 2025 Wi-Fi sensing work shows that device-level fingerprints can associate randomized MAC addresses and track behaviour; 2026 PCGM-Net addresses policy-conditioned semantic privacy for Wi-Fi CSI. H01 must evaluate adversarial re-identification, sensitive-attribute inference, cross-session linkage and privacy/utility trade-offs; merely omitting face images or names is not a privacy result.
- **H02 — hazard fusion:** 2024 work already fuses fire imagery and temperature sensors for backdraft forecasting, and later multi-sensor fire-detection systems use flame, temperature, smoke, gas, PIR and thermal sensing. Novelty must focus on explicit sensor-health/fault contradiction, evidence sufficiency and calibrated abstention, not generic multimodal fire detection.
- **V02 — asynchronous fusion:** 2025 work explicitly studies on-vehicle sensor staleness with timestamp-offset features and stale-data augmentation; 2025 probabilistic multimodal safety monitoring evaluates calibrated uncertainty; a 2026 in-press co-simulation paper links multimodal perception, verification and emergency intervention. V02 must make a distinct contribution beyond timestamp awareness and uncertainty fusion, such as a testable evidence-validity contract and risk-calibrated abstention under compound faults.
- **V01/M01 — flood depth:** 2025 calibrated camera + LiDAR/DEM street-level flood-depth estimation reports sub-centimetre average error above 5 cm in its evaluated conditions; 2025 work also evaluates multimodal language models on ground-level flood images. Vehicle/rider viewpoint alone is not enough novelty. A defensible distinction must include motion/ego-pose, wheel/rider geometry, near-field road profile, water-surface observability and a separate abstention/safety envelope.
- **N02 — thermal degradation:** 2026 thermal degradation diagnosis and energy-aware embedded cooling work demonstrate adjacent methods. N02 remains HOLD until fan degradation, airflow obstruction, ambient temperature and workload are separately identifiable from the proposed sensor set and the RC residual is validated against measured hardware.

The literature screen surfaced fewer directly relevant sources for N01 and M02 in this pass. Their prior-art reviews remain incomplete, not cleared. Search terms, databases, date ranges, inclusion/exclusion decisions, screened full texts and patent-family claim charts still need to be recorded for all 12 topics.

### 12.3 Updated evidence decision

The config/dossier source-level checks and 6×12 portfolio consistency checks are positive engineering signals. They do not change the overall decision: **NOT READY FOR Q1 SUBMISSION**. A structural PASS is not an empirical result, novelty clearance, data-rights approval, independent GT audit, real-world validation or a journal quartile designation.


### 12.4 Additional regression coverage committed

Added two further tests to `tests/test_portfolio_72_workstreams.py`:

1. Empty evidence manifest: asserts all 72 workstreams are screened, the 12 primary lanes remain blocked for missing evidence, 60 cross-product lanes remain adaptation-review-only, and neither training nor dataset download is authorized.
2. Fully populated manifest declarations: asserts that even when all five gate booleans and evidence references are present, primary lanes only reach `MANIFEST_COMPLETE_REQUIRES_INDEPENDENT_VERIFICATION`, adaptation lanes remain blocked for product-specific review, and training/download remain unauthorized.

The test module now contains seven test functions, including the original tests and the three new coordinator/screening regressions. The test source was fetched back from the branch and checked for all three new test definitions. These tests are **committed but not executed under pytest**.

### 12.5 Branch/CI state at latest audit

Latest branch head after the additional tests: `b8b0492ab3a215ce9f328d2d19284b8325e8a21c`. The branch currently compares as 35 commits ahead and 1 behind `main` (diverged). The single main-side change touches M01/M02 YAML; the branch versions intentionally remove obsolete duplicate field names while retaining the required canonical keys. No merge or PR was performed. The latest commit has no associated push workflow runs and no commit status checks; this is not a CI PASS.
