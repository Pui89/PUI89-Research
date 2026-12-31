# PUI89 — Scientific Gate Remediation and Independent Negative-Control Audit

**Date:** 2026-12-31  
**Repository:** `Pui89/PUI89-Research`  
**Branch:** `gpt/parallel-12topic-runner-20261230`  
**Input evidence:** Run #29, commit `406f2938d0c937c5088672b4b1e021d0fdaf22c6`  
**Run:** https://github.com/Pui89/PUI89-Research/actions/runs/52816817242  
**Artifact ID:** `18268256844`  
**Artifact ZIP SHA-256:** `e5eb4be144ce6328eed3165a5f42c9ff54a6e4b777d523c5cc8565992f85fc88`

## 1. Purpose and scope

This is an independent post-run diagnostic of the downloaded synthetic evidence bundle. It is not a physical validation, independent real-world replication, or publication acceptance. The audit reimplemented the declared nearest-centroid baseline and deterministic split rule from the inspected runner and compared it with a negative control in which training labels were shuffled while input features and the test set were kept unchanged.

All calculations use the five existing synthetic seeds. No new labels, human annotations, pseudo-labels, or external datasets were introduced.

## 2. Negative-control results

Mean across five seeds (accuracy / macro-F1):

| Topic | Original labels | Shuffled training labels | Diagnostic |
|---|---:|---:|---|
| C01 | 0.8218 / 0.6822 | 0.1282 / 0.1162 | Original labels outperform control |
| C02 | 0.9328 / 0.9153 | 0.6215 / 0.5937 | Original labels outperform control; audit derivability and geometry shortcuts |
| H01 | 1.0000 / 1.0000 | 0.6831 / 0.6805 | Perfect result is a shortcut warning; block pending scenario redesign |
| H02 | 0.7940 / 0.6788 | 0.5481 / 0.4087 | Original labels outperform control |
| M01 | 0.8286 / 0.6792 | 0.5298 / 0.3910 | Original labels outperform control |
| N01 | 0.7943 / 0.7923 | 0.1843 / 0.1668 | Original labels outperform control |
| N02 | 0.2487 / 0.2341 | 0.2706 / 0.2438 | **Original labels underperform control; block** |
| S01 | 0.8414 / 0.6964 | 0.5837 / 0.4592 | Original labels outperform control |
| S02 | 0.6672 / 0.6655 | 0.3441 / 0.3400 | Original labels outperform control |
| V01 | 0.7982 / 0.7126 | 0.5913 / 0.5071 | Original labels outperform control |
| V02 | 0.9896 / 0.9893 | 0.5473 / 0.5452 | Original labels outperform control; high score still requires OOD/shortcut checks |
| M02 | NOT RUN | NOT RUN | Existing direct target derivability gate remains BLOCKED |

The shuffled-label control is a diagnostic, not a formal statistical test. It does not replace paired confidence intervals, repeated independent scenario groups, or pre-registered confirmatory tests.

## 3. Mandatory fail-closed changes

### H01 — identity-free occupancy

Across 6,000 records, the observed input ranges are fully separated by class:

- Motion energy: occupied 0.60004–0.83996; unoccupied 0.00000–0.19985.
- Thermal presence: occupied 0.54008–0.81991; unoccupied 0.00000–0.23994.
- Door event is never true in the unoccupied class.

This creates a trivial synthetic decision boundary and explains why the nearest-centroid baseline reaches 1.00. It is not evidence of robustness to pets, heating sources, moving curtains, sensor placement, occlusion, multiple people, or benign nuisance activity.

**Change:** add H01 to `BLOCKED_TRAINING`. Require a redesigned scenario generator with overlapping sensor distributions, explicit nuisance/confounder episodes, layout/device holdouts, UNKNOWN cases and negative controls before training or scoring is reinstated. Preserve privacy constraints: no face, voice, biometric or persistent identity data.

### N02 — thermal degradation

The independent nearest-centroid reproduction gives mean accuracy 0.2487 and macro-F1 0.2341. Shuffling training labels gives 0.2706 and 0.2438, respectively. The current four-class generator has three degradation states, but the observed thermal response is effectively distinguishable mainly for heatsink resistance increase; fan-efficiency loss and airflow obstruction are not observably separated under the current parameters. Simulated fan energy is also frequently zero or rounded to zero.

**Change:** add N02 to `BLOCKED_TRAINING`. Redesign the thermal network and sensor-forward model before any classifier result is accepted. Require identifiable multi-node temperatures, calibrated fan RPM/current/power responses, controlled workload and ambient profiles, realistic fan/airflow coupling, class-conditional response checks, sensor-only faults and benign transient controls. Do not substitute a label directly computed from a visible residual as a new ML target.

### M02 — two-wheel stability

The current target anomaly is computed as `abs(imu_yaw_rate_rad_s - reference_yaw_rate_rad_s) > 0.25`, while both yaw-rate fields are exposed as model inputs. This is direct target derivability. The simplified formula is not a vehicle dynamics model.

**Decision:** retain M02 as BLOCKED. Redesign around a declared time-evolving two-wheel roll/yaw/contact dynamics simulator. Define instability from simulator latent state and physical constraints; expose only noisy, timestamped IMU, wheel-speed, steering and contact observations. Include stable-road disturbances, true instability, sensor-only faults, mixed faults, missing/stale channels and UNKNOWN abstention. Prove the target cannot be reconstructed directly from any exposed feature before unblocking.

## 4. Other topic interpretation

C01, C02, H02, M01, N01, S01, S02, V01 and V02 outperform this particular shuffled-label control. That is only a minimum sanity check. They still require feature leakage review, class-specific error analysis, group-disjoint OOD tests, ablations, calibration/selective-risk evaluation, confidence intervals, effect sizes, and independent reproduction. C02 and V02 high scores especially require shortcut/coverage review.

## 5. Physical / real-world validation gate

No physical test can be truthfully run from the synthetic artifact or GitHub-hosted source code alone. No physical scooter, home sensor setup, thermal luggage assembly, instrumented robot, calibrated reference equipment, safety test facility, or independent real-world dataset was supplied in this task.

Before any physical test:
1. Freeze a hazard analysis, test plan, measurable acceptance criteria, emergency stop and safe operating envelope.
2. Identify hardware revision, exact manufacturer/MPN datasheets, component origin/ownership evidence and calibration status.
3. Use calibrated independent reference instrumentation with traceable calibration records.
4. Pre-register test scenarios, repetitions, environmental bounds, failure/abort conditions and data-retention rules.
5. Run supervised low-risk bench tests before controlled field tests; do not expose people or property to unvalidated autonomous control.
6. Preserve raw observations, timestamps, calibration certificates, firmware/configuration hashes, incident logs and immutable dataset manifests.
7. Have an independent reviewer reproduce the analysis and sign the evidence record.

Until these are completed, physical validation remains **NOT DONE** and must not be converted to PASS by simulation.

## 6. Current gate decisions

| Gate | Decision |
|---|---|
| Existing Run #29 code/contract tests | PASS for the exact Run #29 head only |
| Existing 72,000-record artifact integrity | PASS |
| H01 experiment gate | BLOCKED pending simulator redesign |
| N02 experiment gate | BLOCKED pending thermal model redesign |
| M02 experiment gate | BLOCKED pending dynamics redesign |
| Other nine scored topics | Exploratory synthetic baselines only; additional scientific validation required |
| Physical / real-world validation | NOT DONE |
| Scientific portfolio | PARTIAL — three topic gates blocked |
| Q1 submission readiness | HOLD |

## 7. Reproducibility and change boundary

This report was generated from the Run #29 artifact and an independent diagnostic script executed locally in the analysis environment. The source changes to add H01/N02 fail-closed gates and the regression test are subsequent changes and are **not covered by Run #29**. A new Actions run on the resulting latest commit is required before claiming those changes pass.

No physical validation, legal novelty clearance, data-rights approval, product safety certification, or Q1 acceptance is claimed.


## 8. Run #34 verification of the fail-closed remediation

The H01/N02/M02 gate changes and regression tests were executed on the exact head `c80e2b5bc2622fde35fd74982d7c116d5d6c2340`.

- GitHub Actions Run #34: https://github.com/Pui89/PUI89-Research/actions/runs/52817988312
- Workflow conclusion: **SUCCESS**
- Config/dossier validators: PASS
- Test groups: 5 + 5 + 2 + 8 + 7 + 7 = **34/34 tests PASS**
- Five seeds completed and artifact uploaded: ID `18267194171`
- Artifact ZIP SHA-256: `920ab32efd926401468158fe213dccb0f6f0fd5ffdd0e807cf6355d55e6fe210`

The downloaded Run #34 artifact was independently audited after upload:
- 60/60 JSONL datasets contain exactly 1,200 records each.
- All 60 JSONL hashes match both per-topic manifests and seed summaries.
- All 60 datasets have 1,200 unique non-empty scene IDs.
- All 60 structural and semantic validations report PASS.
- H01, N02 and M02 are BLOCKED_BY_RESEARCH_GATE for all five seeds (15/15 expected blocked topic-seed combinations).
- The other nine topics are trained/scored as exploratory synthetic baselines for all five seeds.
- Total records: 72,000; audit errors: **0**.

Run #34 verifies the fail-closed code change and artifact generation. It does not mean the three blocked topics have been scientifically fixed. The portfolio remains **PARTIAL** by design, and physical validation remains **NOT DONE**.


## 9. M02 defect disposition and regression closure

**Disposition: BLOCKED / NOT TRAINABLE.** This is a deliberate fail-closed decision, not a scientific pass.

GPT code review of `src/pui89_core/topic_generators.py` found that the current M02 target `yaw_residual_rad_s` is calculated as `abs(imu_yaw_rate_rad_s - reference_yaw_rate_rad_s)`, while both values are exposed in model inputs. The target is therefore algebraically reconstructable from the inputs. The reference yaw is itself produced by a simplified expression `yaw_rate = speed * steering * friction / 0.32`, not an independently validated two-wheel dynamics model. Training or reporting predictive performance on this target would be invalid due to direct target leakage and insufficient physics fidelity.

### Corrective action applied
- M02 remains in `BLOCKED_TRAINING` and is absent from `TRAINABLE`.
- Added a regression test that verifies both the block reason and the exact algebraic leakage path from exposed inputs to target.
- The test prevents accidental training eligibility until the target is generated from independent latent vehicle-state dynamics and sensor observations are kept separate from simulator truth.

### Exit criteria before reopening M02
1. Implement and document an independently specified two-wheel lateral/yaw/roll dynamics model with declared parameter envelope and assumptions.
2. Generate instability ground truth from latent simulator state and physical constraints, never from observed residuals.
3. Inject road disturbances and sensor faults independently, including bias, drift, dropout, scale error and timestamp faults.
4. Remove simulator oracle/reference channels and any algebraically equivalent target fields from model inputs.
5. Add unit tests for equations, limiting cases, numerical stability, and deterministic replay.
6. Run group-disjoint episode holdouts, negative controls, label-shuffle controls, parameter/OOD shifts, and uncertainty/abstention evaluation.
7. Only then run baselines; physical validation remains a separate later gate.

### Run #35 evidence
- Exact commit: `1512df4472fc52a9879243252d7a73b471e6e87a`
- GitHub Actions Run #35: https://github.com/Pui89/PUI89-Research/actions/runs/52818294818
- Workflow conclusion: SUCCESS; all configured validators, regression suites, five-seed generator/integrity checks and artifact upload completed.
- Artifact ID: `18267224257`; SHA-256: `38244054ace33af964ab38be061cb94a9542281b26a4c3adb7d7830fcdc4e497`.

Run #35 verifies the repository state before this M02-specific regression test was added. A new Actions run on the corrective commit is required to verify the new test. No claim is made that M02 is scientifically repaired, trainable, physically validated, or Q1-ready.


## 10. Run #37 verification and training-allowlist hardening

Run #37 verified commit `2086147484d938dafdf0032ade6bd2894067583c`:
- Workflow: https://github.com/Pui89/PUI89-Research/actions/runs/52818433261
- Conclusion: **SUCCESS**
- Automated test groups: 5 + 5 + 2 + 9 + 7 + 7 = **35/35 PASS**
- Five seeds completed; 9 topics passed the exploratory synthetic experiment gate and H01/N02/M02 remained blocked.
- Artifact ID `18267998733`; SHA-256 `ba12ded0011a20fe835a770cf446f69366977c153ddab423447fac63531c6dfd`.

### Additional fail-closed hardening after Run #37

GPT source review found H01 and N02 were still listed in the `TRAINABLE` allowlist, even though an earlier `BLOCKED_TRAINING` check prevented training in the current control flow. This was a latent bypass risk if the execution order were later changed.

Corrective change:
- Removed H01 and N02 from `TRAINABLE`; M02 was already absent.
- Added assertions that all three blocked topics are absent from the allowlist.
- Preserved the individual scientific block reasons; no gate was weakened.

### Run #40 verification of the hardening

- Exact commit: `e27dfef6c1d15d01111090e3298d69d1f9a52dcb`
- Workflow: https://github.com/Pui89/PUI89-Research/actions/runs/52819253224
- Conclusion: **SUCCESS**
- Automated test groups: 5 + 5 + 2 + 9 + 7 + 7 = **35/35 PASS**
- Five seeds completed; artifact integrity **PASS**; experiment portfolio **PARTIAL**.
- Each seed reported 9 experiment-gated topics and 3 blocked topics.
- H01, N02 and M02 remained blocked for all five seeds.
- Artifact ID `18268847020`; SHA-256 `2d813dd13efbeea87ccce17422553ee719653855a8c078a3aaffffd17ee256a7`.

### Remaining scientific work — not closed by CI

- **H01:** redesign overlapping sensor distributions, nuisance variables and confounders; rerun negative controls and grouped holdouts.
- **N02:** redesign thermal observability and independent degradation/fault scenarios; rerun label-shuffle controls and demonstrate real-label signal exceeds the negative control.
- **M02:** replace the residual-derived target with latent-state ground truth from a documented two-wheel dynamics simulator; remove reconstructable reference channels from model inputs.

The 9/12 results are exploratory synthetic baselines only. None establish physical-world performance, legal novelty, product safety, or Q1 acceptance. Physical validation remains **NOT DONE**; Q1 readiness remains **HOLD**.


## 11. Run #41 verification of the latest documented HEAD

Run #41 executed the five-seed all-12 integrity and experiment-gate workflow for PR #446 after the Run #40 evidence update.

- PR head commit: `035b9b493df3c19659116dad9b6559f4caf76818`
- GitHub Actions Run #41: https://github.com/Pui89/PUI89-Research/actions/runs/52819496196
- Workflow conclusion: **SUCCESS**; all configured workflow steps completed, including configuration validation, dossier validation, canonical guards, runner tests, five-seed integrity/experiment gates, and evidence artifact upload.
- Artifact ID: `18269486688`; SHA-256: `0224c68b56babbfeb3036135a372e23165ae58992947e0d116da3d0f45079030`; size: 35,055,350 bytes; expiry: 2027-01-13.
- The run generated five seeds across all 12 topics (72,000 synthetic records total). Artifact integrity was PASS. H01, N02 and M02 remained BLOCKED for each seed; the other nine topics remained exploratory synthetic experiment passes.

### Independent source disposition after Run #41

A subsequent GPT source review re-read the generator and semantic validator at the verified PR head:
- **H01:** occupied and unoccupied motion/thermal channels are generated from disjoint numeric bands (with narrow noise), explaining the simulator shortcut. H01 remains excluded from the training allowlist. A valid repair requires overlapping class-conditional sensor distributions plus nuisance/confounder scenarios and renewed negative-control/group-holdout evidence.
- **N02:** the simplified lumped thermal RC model still does not reliably distinguish fan-efficiency loss from airflow obstruction. The five-seed negative control previously outperformed the real-label baseline. N02 remains excluded from training pending a more observable thermal network and independent fault scenarios.
- **M02:** the generator still calculates the target residual from observed IMU yaw and exposed reference yaw, and the reference is generated by a simplified algebraic formula. M02 remains excluded from training pending an independently specified latent-state two-wheel dynamics simulator and removal of oracle/reference channels from model inputs.

Run #41 verifies the tested PR merge snapshot and the evidence-generation pipeline; it does not scientifically repair H01/N02/M02. No code change in this section unblocks any topic. The portfolio remains **PARTIAL (9/12 exploratory synthetic topics)**; physical validation remains **NOT DONE**; Q1 readiness remains **HOLD**. The PR remains Draft/Open/unmerged.


## 13. Run #49 and Run #51 verification; full Fast Track queued

### Run #49 — verified earlier redesign baseline
- Commit: `e625d145129ccedfda5c44593f9805eff17a16d7`
- Workflow: https://github.com/Pui89/PUI89-Research/actions/runs/52821507570
- Conclusion: **SUCCESS**; five-seed all-12 structural/semantic/hash pipeline completed.
- Artifact ID: `18269986605`; digest: `sha256:74d7e85019caaa0dbf78c86cf86754397edaa9ca3d6702c062f4e10808ddea79`.
- Portfolio remained **PARTIAL (9/12)**; H01/N02/M02 blocked.

### Run #51 — verified H01/M02 source-contract hardening
- Tested merge snapshot head: `266f7b6ae6df92de3fdfba674e890991c1716f48` (source, semantics and regression-test changes included; the later workflow-only commit was not yet part of this run).
- Workflow: https://github.com/Pui89/PUI89-Research/actions/runs/52822683173
- Conclusion: **SUCCESS**. All configured validation/test stages and five-seed all-12 execution completed.
- Test groups recorded in the run: 5 + 5 + 2 + 9 + 7 + 9 = **37 tests PASS**.
- Five seeds × 12 topics × 1,200 records = **72,000 synthetic records**.
- Artifact ID: `18270197802`; digest: `sha256:71eecb59aa877a414d15bfcaad586423263f2aada0ba3fa5bf20d52b569f02f2`; size 35,583,710 bytes.
- Artifact integrity: **PASS**. Experiment portfolio: **PARTIAL (9/12)**. H01, N02 and M02 remain blocked for all seeds.

### Source changes included in Run #51
- H01 nuisance injection states were moved out of model inputs into audit-only simulator truth; semantic and generator contracts reject nuisance-oracle input fields.
- M02's roll update now uses a dimensionally consistent simplified roll-moment balance; scooter observations use front/rear wheel channels, explicit sample timestamps, and audit-only physical parameters. This is still a simplified uncalibrated simulator, not an independently validated vehicle dynamics model.
- The three blocked topics remain excluded from the training allowlist. No scientific gate was relaxed.

### Full Fast Track extension
The PR head subsequently gained a workflow step to execute the complete 72-workstream plan/screen plus 12-topic, 1,200-record-per-topic synthetic generation/audit, followed by the five-seed 72,000-record integrity pipeline. This new workflow revision is at `092c5d6b3e4e739284272d4979a5a7e8f1e34837`; it is not yet covered by Run #51. Baseline fitting remains disabled (no explicit authorization). A new run is required to verify this added step.

### Remaining scientific gates
- **H01 BLOCKED:** still needs confounder-stratified, grouped OOD/episode holdout and negative-control evidence; synthetic overlap alone does not establish robust occupancy inference.
- **N02 BLOCKED:** the canonical title is residual-based, while the current executable generator targets degradation class from thermal/actuator observations without a residual input. Resolve canonical scope and executable protocol, then demonstrate independent fault observability, sensitivity and negative controls. External thermal calibration is not done.
- **M02 BLOCKED:** corrected equations and contracts do not establish model fidelity. Needs independent dynamics review, fault/negative controls, meaningful episode-level holdout, and physical validation.
- Current scene identifiers are still one record per scene; this does not establish meaningful independent site/device/episode holdout.

Physical validation remains **NOT DONE**; novelty/legal clearance remains **NOT ESTABLISHED**; Q1 submission readiness remains **HOLD**. The PR remains Draft/Open/unmerged.


## 14. Latest branch and CI dispatch audit — 31 December 2026

- Latest PR branch HEAD after the CI-trigger marker commit: `be25002518977ed2a274bdc2eb4ec249b3bd27c7`.
- The workflow file is present at that HEAD and includes the parallel plan/screen + 12-topic synthetic generation step followed by the five-seed all-12 integrity run.
- The workflow's 72 workstreams are **planned and screened only**; `workstreams_executed=0`. The script explicitly does not execute rights, provenance, privacy, dataset-hash approval or physical GT verification.
- GitHub Actions run lookup for the new HEAD returned no run. The available connected GitHub actions expose run listing and rerun operations but no workflow-dispatch operation. Updating the branch through the connected GitHub integration did not produce a new run. Therefore the new workflow revision is **NOT EXECUTED / NOT VERIFIED**.
- No new tests are claimed for this HEAD. Run #51 remains evidence only for its exact earlier tested merge snapshot; it does not validate the workflow revision or latest branch commit.
- Current comparison against `main`: **160 commits ahead / 82 behind**, status `diverged`; PR #446 remains Draft/Open/Unmerged and mergeable=false.
- N02 scope decision remains HOLD: canonical protocol is explicitly residual-based (thermal model residuals, residual thresholds, EWMA/CUSUM), while the current generator's supervised target is `degradation_state` and residual outputs are not generated as model inputs. Do not silently relabel this as a residual-based experiment. Implement the declared residual detector with frozen thermal parameters and independent residual computation, or formally revise the canonical scope before any claim of protocol alignment.
- H01 remains blocked because unique scene-per-record IDs do not establish episode/site/device group holdouts; add genuine multi-record episodes and confounder-stratified OOD/negative-control evaluation before training.
- M02 remains blocked because the simplified roll-moment generator has no independent parameter calibration, independent dynamics review, or physical validation.
- Physical validation: **NOT DONE**. Novelty/legal clearance: **NOT ESTABLISHED**. Q1 readiness: **HOLD**.


## 15. Source remediation and full-pipeline defect audit — 31 December 2026

This section supersedes earlier statements in sections 13–14 where those statements describe H01 as one-row scenes only or N02 as having no residual input features.

### Changes implemented on the PR branch (source edits; tests not yet executed)
- **Generator revision:** `0.7.3`.
- **H01 grouped synthetic design:** five records per episode; ten episodes per site-device group; shared site/device sensor-bias confounders; episode-shared heater state. Group IDs, site IDs and device IDs are metadata, not model inputs. The semantic validator now checks episode consistency and site-device group identity/confounder consistency.
- **H01 split isolation:** the all-topic runner now prioritizes `site_device_group_id` over `episode_id` when assigning group splits, so episodes from the same synthetic site-device group remain in one split. This is a synthetic grouping improvement only; independent real-site/device OOD and negative-control evidence are still absent.
- **N02 residual features:** added a fixed nominal healthy two-node RC predictor (synthetic assumptions: core-to-sink resistance 0.17 K/W; sink-to-air resistance 0.75 K/W). Core and heatsink measured-minus-predicted residuals are explicit observable model inputs, not ground-truth fields. The residual model revision is recorded. Faulted or stale temperature telemetry yields UNKNOWN and null residuals. These parameters are not manufacturer values and are not calibrated.
- **N02 remaining scope gap:** the full residual detector benchmark, frozen threshold/EWMA/CUSUM comparisons, energy-aware fan/load controller, workload/ambient and parameter-shift OOD, negative controls, sensitivity/ablation, statistical evaluation and external thermal calibration are not complete. N02 remains BLOCKED.
- **M02 test correction:** updated a stale test that expected removed `imu_valid` and yaw-residual fields; the current model contract uses timestamped IMU roll/yaw observations and front/rear wheel observations. This does not validate physical dynamics.
- **Critical full-pipeline defect found and fixed:** `research_tools/generate_audit_12topic_dataset.py` previously indexed `row["sequence_id"]`, but the current generator emitted scene/group IDs and no `sequence_id`. This would fail the generation stage before the Fast Track could finish. The pipeline now derives the group key from `site_device_group_id`, then `episode_id`, then `scene_id`, writes the compatibility `sequence_id`, and applies group-disjoint split assignment. Pipeline version is 1.1.0; split policy is `site_device_episode_group_hash_70_15_15_v2`.
- Added/updated contract tests for N02 residual observability, H01 episode/site-device grouping, site-device split precedence, all-12 artifact generation/split isolation, and the corrected M02 contract.

### Current execution and CI status
- These source and test changes are committed on the PR branch, but **no Python test suite has been executed against this latest HEAD** in the available environment.
- Latest-head Actions lookup still returns no run. The branch's workflow file includes the full Fast Track extension, but the current `main` workflow definition does not contain that extension. The connected GitHub operations do not expose workflow dispatch, and integration-created branch commits have not triggered a new run. Therefore neither the new workflow step nor the new tests are verified.
- Run #51 remains a historical SUCCESS for its exact earlier snapshot only; it does not validate generator v0.7.3, the new H01 grouping, N02 residual features, the group-aware artifact split fix, or the current full workflow.

### Current scientific disposition
- **H01 BLOCKED:** grouped synthetic episodes now exist; still needs confounder-stratified OOD, group/site/device holdout analysis and explicit negative-control evaluation.
- **N02 BLOCKED:** residual features are implemented; full residual detector benchmark and energy-aware controller remain missing, as do OOD/negative-control/statistical and external calibration evidence.
- **M02 BLOCKED:** simplified uncalibrated roll simulator still needs independent dynamics review, sensor-fault/negative controls, episode-disjoint robustness and physical validation.
- Physical validation: **NOT DONE**. Novelty/legal clearance: **NOT ESTABLISHED**. Q1 submission readiness: **HOLD**.


## 16. Final latest-HEAD verification snapshot — 31 December 2026

- Latest PR branch HEAD at this audit: `8c1dcc8be729ae377c9213945b1bf766cb4ab651`.
- Comparison to `main`: **189 ahead / 82 behind**, `diverged`; PR #446 remains Draft/Open/Unmerged and `mergeable=false`.
- Latest-head Actions lookup returned no workflow run. Run #51 remains an older snapshot only. No latest-source Python tests, 12-topic artifact generation, 72-workstream plan/screen, or five-seed rerun is claimed as executed.
- Main-branch workflow does not contain the PR branch's extended full Fast Track step. A branch-specific `workflow_dispatch` cannot be invoked through the available connected GitHub operations.
- H01 synthetic group structure is implemented, but the current simulator still does not implement canonical room-layout geometry/count estimation or independent site/device OOD; it remains BLOCKED.
- N02 residual features are implemented as model inputs using fixed nominal synthetic RC parameters; residual detector baselines, the energy-aware fan/load controller, OOD/negative-control/statistical experiments and external calibration remain incomplete; it remains BLOCKED.
- The artifact pipeline's missing-`sequence_id` defect is fixed in source and covered by new tests, but the fix remains unexecuted on GitHub Actions.
- M02 remains uncalibrated and independently unreviewed; physical validation is NOT DONE.
- Novelty/legal clearance is NOT ESTABLISHED; Q1 submission readiness remains **HOLD**.



## 17. Run #99 — verified latest branch HEAD and Full Fast Track execution — 31 December 2026

### Exact execution identity
- PR #446 branch: `gpt/parallel-12topic-runner-20261230`
- Exact checked-out HEAD: `6bfa82c812a71f10be74fa06992e9ea597104f8b`
- GitHub Actions Run #99: https://github.com/Pui89/PUI89-Research/actions/runs/52973535845
- Run ID: `52973535845`; job ID: `164015077983`
- Workflow conclusion: **SUCCESS**. The job log confirms checkout of the exact HEAD above and successful completion of all configured steps.

### Automated checks
- Canonical 12-topic experiment configuration validation: completed.
- 12 research dossier validation: completed.
- Canonical portfolio alignment tests: **4/4 PASS**.
- All-topic runner tests: **18/18 PASS**.
- Five-seed orchestrator tests: **7/7 PASS**.
- Fast-track generator/ground-truth/artifact contract tests: **11/11 PASS**.
- The CLI-import discovery step reported **0 tests**, so it is not counted as substantive test coverage.
- Total substantive unit tests reported in these four suites: **40/40 PASS**. Structural/configuration validators also completed successfully.

### Full Fast Track result — execution boundary must remain explicit
- Workstreams planned: **72**.
- Workstreams screened: **72**.
- Workstreams executed: **0**.
- The 72-workstream stage is a manifest plan/screen only. It did not execute rights, provenance, privacy, physical-GT, product-adaptation, or external verification work.
- Twelve-topic synthetic generation and audit: **PASS_SYNTHETIC_DATA_AND_AUDIT_ONLY**.
- Five-seed portfolio: 12 topics × 1,200 records × 5 seeds = **72,000 synthetic records**.
- Portfolio artifact integrity: **PASS**.
- Per-seed experiment gate: **9/12 exploratory synthetic PASS; 3/12 BLOCKED**.

### Five-seed topic disposition
- **Exploratory synthetic PASS (9):** C01, C02, H02, M01, N01, S01, S02, V01, V02.
- **BLOCKED (3):** H01, M02, N02. For all five seeds, these topics have `experiment_status=BLOCKED`, `holdout_gate=NOT_RUN`, and `test_status=NOT_RUN`.
- The nine passes are limited to the declared synthetic pipeline. They do not establish physical performance, safety, novelty, publication acceptance, or product readiness.

### Immutable evidence artifacts
- 72-workstream plan/screen + 12-topic synthetic pipeline artifact ID: `18332898025`; size 7,368,785 bytes; expires 2027-01-14.
- Five-seed all-12 synthetic evidence artifact ID: `18332803329`; size 36,799,136 bytes; ZIP SHA-256: `b6606355a31172d07c9a3c79e52b87fa6a587586ac726857a81ac68f257ead7b`; expires 2027-01-14.
- Both artifacts are attached to Run #99 and should be retrieved from the Actions run page before expiry.

### Remaining blockers — do not waive
- **H01:** the current model target is binary occupancy; count is only retained in simulator audit truth and is not yet a scored count-estimation endpoint. Room-layout profiles and room/site-device group IDs are synthetic proxies, not independent real rooms/sites/devices. Need a count-estimation endpoint/baseline, explicit geometry/trajectory OOD, confounder-stratified negative controls, and privacy/non-linkability evaluation. No physical room/sensor validation.
- **M02:** the current generator is a simplified planar roll-moment model, not an independently reviewed full two-wheel dynamics model. Need independent dynamics review, orthogonal road-disturbance vs sensor-fault negative controls, parameter/OOD robustness, and physical validation. Do not describe the current simulator as a validated scooter model.
- **N02:** fixed nominal two-node RC residual features and fixed-threshold/EWMA/CUSUM diagnostics exist, but thresholds are uncalibrated. The energy-aware fan/load controller is only specified and not simulated. Need workload/ambient transient and parameter-shift OOD, negative controls, sensitivity/ablation, paired controller simulation, statistical evaluation, and external thermal calibration.
- Across all topics: physical validation remains **NOT DONE**; data rights/provenance review remains **NOT VERIFIED** where specified; novelty/prior-art/legal clearance remains **NOT ESTABLISHED**; Q1 submission readiness remains **HOLD**.

### PR and integration status at this audit
- PR #446 remains Draft/Open/Unmerged.
- The branch was 239 commits ahead and 82 behind `main` at the time of the Run #99 audit; comparison status was `diverged`.
- Do not merge or force-rebase this branch without a separate conflict-aware integration review.
- Run #99 is the first verified full configured Fast Track + five-seed execution for the exact HEAD above. It does not close the scientific blockers listed here.
