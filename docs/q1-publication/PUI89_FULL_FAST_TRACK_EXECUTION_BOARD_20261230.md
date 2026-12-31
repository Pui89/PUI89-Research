# PUI89 Full Fast Track Execution Board — 30 December 2026

**Scope:** exactly 12 canonical topics (C01–M02), six products.  
**Mode:** parallel, zero-cost, CPU-first.  
**Branch:** `gpt/parallel-12topic-runner-20261230`.  
**PR:** https://github.com/Pui89/PUI89-Research/pull/446  
**Evidence rule:** code committed ≠ tests executed; synthetic GT ≠ physical GT; prior-art discovery ≠ novelty clearance.

## 1. Current branch work completed by GPT

- Integrated C01 and S01 observation/latent-GT separation into the all-topic branch, including generator, structural/semantic validators and tests.
- Added deterministic sequence-group split assignment and a no-cross-split invariant. The current generator still assigns one unique sequence ID per record; therefore this remains record-level isolation, not episode/scene/site/device holdout.
- Added a holdout gate: at least 30 known test records and at least two classes are required before fitting.
- Added N02 label routing to the simulator's `degradation_state` class. Residual and fan-energy outputs are diagnostics, not class labels.
- Revised V02 modality-quality and timestamp-age distributions while retaining asynchronous sensor-quality/latency gating. A fixed-seed contract requires at least 30% known-label coverage; the current branch has not yet been run, so the measured coverage is pending.
- Added standard-library regression/contract tests and wired the dedicated workflow to execute them before generating the portfolio.
- Implemented bounded process-level parallel execution across all 12 topics (`--workers`, default capped at 8). The five-seed wrapper now runs seeds concurrently through a bounded thread pool and forwards a per-seed topic-worker budget; the default combined worker budget is CPU-aware to avoid nested oversubscription.
- Updated the 5-seed baseline report and execution-gap audit to distinguish historical artifact metrics from the newer source state.

## 2. Twelve-topic status and immediate work

| ID | Product | Current branch action | Remaining highest-priority GPT work |
|---|---|---|---|
| C01 | Coconut Harvest AI | Noisy camera-feature observations; exact score in audit-only latent GT; baseline eligible | Build image-rendered fruit scenes, cultivar/lighting/viewpoint/occlusion variation, object-level holdouts and taxonomy justification |
| C02 | Coconut Harvest AI | Noisy multi-view 2D detections; latent 3D truth retained in GT; positive/negative localizability labels; least-squares calibrated triangulation baseline reports held-out XYZ/range/reprojection errors and invalid-scene abstention | Add image-rendered fruit geometry, calibration/pose uncertainty, uncertainty-aware 3D regression and held-out object/scene tests |
| S01 | Sentinel | Noisy terrain estimates; exact terrain parameters in audit-only latent GT; baseline eligible | Add mesh/contact/robot gait and payload physics, parameter sources, false-safe analysis |
| S02 | Sentinel | 256-sample signal decomposition and sensor-fault abstention; baseline eligible | Add paired counterfactual terrain/fault episodes, motor/joint/force channels, time drift, stronger source attribution and unseen-condition holdouts |
| H01 | AI HOME | Identity-free occupancy toy channels; baseline eligible | Add RF/multipath/room geometry and device-placement variation, privacy/linkability attack tests, utility-risk curves |
| H02 | AI HOME | Hazard GT computed from latent physical event state; noisy continuous sensor readings exposed; thresholded hazard flags removed; exploratory baseline enabled | Calibrate sensor response/noise, model nuisance events and correlated failure modes, and validate abstention/risk-coverage |
| N01 | AI NOMAD | Event-conditioned inertial/contact features; baseline eligible | Upgrade to multi-axis time sequences, rigid-body trajectories, timestamp jitter and overlapping-event reconstruction |
| N02 | AI NOMAD | Multi-step lumped RC thermal pilot; classifier target is hidden degradation_state; baseline eligible | Add multi-node thermal network, calibrated component parameters, workload/ambient/fan confounders and identifiability analysis |
| V01 | AI Global SUV | Noisy road/water scalar measurements; baseline eligible | Add spatial-temporal road/water geometry, camera/radar observation models, pose/calibration/weather degradation and false-safe metrics |
| V02 | AI Global SUV | Asynchronous quality/latency gates; generator coverage redesigned; baseline eligible subject to holdout gate | Verify current coverage and baseline in CI; add clock drift, sensor-specific corruption, correlated failures, calibration and risk–coverage curves |
| M01 | Step-Through Scooter | Visibility-dependent rider-view water-depth noise and UNKNOWN conditions; baseline eligible | Add camera pitch/mount, road datum, wheel-path geometry, depth reference and two-wheel mobility hazard envelope |
| M02 | Step-Through Scooter | Simplified yaw residual with injected sensor faults; baseline blocked | Replace scalar bicycle-like rule with declared roll/yaw/steering/contact dynamics and sourced parameters; add temporal fault discrimination |

## 3. Runner baseline eligibility

- **Eligible for exploratory CPU baselines:** C01, C02 (localizability classification only; not 3D regression), S01, S02, H01, H02, N01, N02, V01, V02, M01.
- **Blocked by research/data design gates:** M02 (residual directly derivable from exposed yaw/reference inputs and simplified dynamics). C02's current baseline target is only localizability classification; the 3D reconstruction claim remains unvalidated.
- Even eligible baselines are synthetic diagnostics only. The minimum 30-known/two-class holdout gate is a floor, not a power analysis.

## 4. Historical execution evidence — do not conflate versions

The successful Actions run #52580785009 generated 72,000 records (12 topics × 1,200 × five seeds) and all five seed-level audits passed. GPT separately computed 60 nearest-centroid fits on that artifact. The artifact SHA-256 is `f88c357cc7f1f4679c2dfe7a3d931a16868eef741333017f574e03bed3d623af`.

Those results predate the current branch's C01/S01/V02 generator changes. They are historical evidence for the earlier source revision, not current-source baseline results. No successful CI run has been observed for the latest commits. The v0.7.0 generator contract tests and runner have NOT YET BEEN EXECUTED in CI; no current-source result is claimed.

## 5. Portfolio-wide non-code gates

1. File-level rights and commercial-use/AI-training/privacy provenance for every admitted source file.
2. Full-text review and DOI/metadata verification of closest scientific papers.
3. Official patent-family, prosecution and claim-by-claim comparison for all 12 topics.
4. Simulator calibration and parameter provenance; independent GT recomputation.
5. Object/episode/scene/site/device/route-held-out evaluation, counterfactuals, OOD, calibration, confidence intervals and independent reruns.
6. Physical validation where the research claim requires hardware evidence.
7. Manuscripts generated only from the exact tested source/data/result versions.

**Release disposition:** all 12 topics remain G1 NOVELTY HOLD / NOT CLEARED. No Q1-ready, legal clearance, product safety, commercial readiness or physical-validation claim is made.


## 6. Mandatory GPT-First Execution policy

This policy is mandatory for PUI89 research execution. It controls execution order and cost; it does not weaken scientific or release gates.

1. Audit current source, generators, validators, runner, tests, and prior evidence for all 12 canonical topics before changing code or starting a new run.
2. Use GPT + local Python/CPU first for all feasible source inspection, static checks, unit/contract tests, synthetic generation, Auto-GT checks, integrity checks, and CPU experiments.
3. Test deterministic generation, schema/semantic contracts, UNKNOWN handling, and separation of model-visible observations from simulator-latent audit-only truth.
4. Verify SHA-256 manifests, deterministic reruns, duplicate/record/group leakage, forbidden target-derived inputs, and train/validation/test separation. Record-level splits are not scene/object/site/device/route holdouts.
5. Run five canonical seeds (8901, 18901, 28901, 38901, 48901) where supported. Preserve per-seed outputs and variability; do not conceal seed-level failures. Mark unsupported work NOT IMPLEMENTED/BLOCKED.
6. Run eligible classical CPU baselines only after validation, label-coverage, and holdout gates pass. Perform feasible robustness, ablation, and statistical analyses without bypassing blocked topics.
7. Create tables, plots, and manuscript text only from traceable, actually executed source/data/result versions. Record exact commit, command, runtime, seeds, hashes, and limitations.
8. Reconcile source, tests, data, metrics, logs, and manuscript claims. Distinguish NOT RUN, PASS, FAIL, BLOCKED, and NOT IMPLEMENTED.
9. Use GitHub Actions only for a necessary independent CI check or work that cannot reasonably run in GPT/local CPU. Prefer standard Ubuntu and manual dispatch for expensive portfolio runs.

**Non-negotiable evidence rule:** reduce Actions minutes without reducing test coverage, scientific rigor, or evidence quality. Never report PASS unless the exact test/audit was executed and its result inspected. Software tests, simulation, HIL, physical validation, and external certification are separate evidence classes.

**Current boundary:** this documentation does not mean v0.7.0 has been locally executed. Current-source five-seed results, full robustness/ablation, and publication-grade evidence remain unverified until outputs are captured and audited.


## 7. Five-seed local CPU orchestration added

Added `scripts/run_five_seed_portfolio.py` and `tests/test_five_seed_orchestrator.py`. The wrapper runs the five canonical seeds independently, retains per-seed source outputs and console logs, checks all 12 topic records and structural/semantic validators, recomputes JSONL SHA-256 against manifest and portfolio summary, and aggregates per-topic test accuracy/macro-F1 as mean, sample SD, and individual seed values. Any failed run or hash mismatch fails the portfolio. This is implementation only: current-source execution remains pending until tests and all five runs are actually executed and audited.


## 8. Bounded parallel five-seed execution update

The five-seed wrapper now supports concurrent seed scheduling with `--seed-workers` and per-seed topic parallelism with `--topic-workers`. Defaults are derived from detected CPU count, cap per-seed topic workers at four, and keep the product of seed/topic workers within the detected CPU budget. Results are reordered to canonical seed order before aggregation, and each seed retains separate stdout/stderr logs and independent integrity validation. A unit test covers worker-budget bounds for 1, 2, 4, 8, 16, and 32 CPU cores. This is source implementation/read-back only; no current-source Python test or five-seed execution has been run.


## CI verification request — 30 December 2026

A pull-request synchronization was requested to invoke the existing `main`-branch CI workflow for the current PR revision. This workflow exercises the governance/configuration/dossier checks and the legacy `research_tools/run_q1_portfolio.py` pipeline; it does not, by itself, prove execution of `scripts/run_five_seed_portfolio.py` or the new all-topic runner. Record actual Actions run IDs and inspect logs/artifacts before assigning PASS.


## 9. Current source remediation — 31 December 2026

- Generator v0.7.3 adds grouped H01 synthetic episodes and site-device groups; site/device sensor biases are shared at group level and heater state at episode level. Site-device group is the primary split unit.
- N02 now emits core and heatsink thermal-model residuals as observable inputs from a fixed nominal healthy two-node RC predictor. Parameters are synthetic assumptions only and are not calibrated. The residual detector benchmark and energy-aware fan/load controller remain NOT IMPLEMENTED / NOT RUN.
- Fixed the artifact-generation defect where the audit pipeline expected `sequence_id` absent from generated records. The pipeline now derives a stable group key from site-device group, episode or scene metadata, emits the compatibility sequence ID and validates group-disjoint splits. Pipeline v1.1.0 / split policy v2.
- Added contract coverage for all-12 artifact generation, H01 group integrity/split isolation, N02 residual feature and UNKNOWN handling, and M02 current sensor schema.
- **Execution status:** source changes are committed but not executed by Python or GitHub Actions on the latest HEAD. Run #51 is historical and does not validate these changes. The main-branch workflow does not yet contain the new full Fast Track step; branch workflow dispatch is unavailable through the connected GitHub operations.
- **Disposition remains HOLD:** H01 OOD/negative controls, N02 residual benchmark/controller/calibration, M02 independent dynamics review/physical validation, legal/novelty clearance and Q1 readiness are still open.


## 10. Final latest-HEAD audit — 31 December 2026

Latest branch HEAD: `8c1dcc8be729ae377c9213945b1bf766cb4ab651`; comparison `main`: 189 ahead / 82 behind; diverged; PR #446 remains Draft/Open/Unmerged and mergeable=false. No Actions run or Python test result exists for this latest source snapshot. The main-branch workflow does not yet include the branch's extended Full Fast Track step, and the connected GitHub tools cannot dispatch it. H01 room-layout/count OOD and negative controls remain blocked; N02 residual baselines/controller/calibration remain blocked; M02 independent dynamics review and physical validation remain blocked. Novelty/legal clearance is not established; Q1 remains HOLD.



## 11. Current-source CI and evidence audit — 31 December 2026

This section supersedes earlier statements in sections 9–10 about the absence of a current-HEAD Actions run. It records only evidence from the exact commit and run below.

- **Verified HEAD:** `be28d777dd41dfae984a239e854afcbbe869e4b3`
- **GitHub Actions:** [Run #62](https://github.com/Pui89/PUI89-Research/actions/runs/52923640057) — `SUCCESS`, event `push`, exact head SHA matched.
- **Workflow trigger implementation:** branch-scoped `push` trigger added for `gpt/parallel-12topic-runner-20261230`; `pull_request` and `workflow_dispatch` retained. No change to `main`, no merge.
- **Tests:** all 34 executed unit/contract tests passed across the all-topic runner, five-seed orchestrator and generator contracts; configuration, dossier, governance and canonical portfolio checks also passed.
- **Full Fast Track plan/screen:** 72 workstreams planned and 72 screened; status counts are 60 `ADAPTATION_REVIEW_REQUIRED` and 12 `SCREENED_BLOCKED_MISSING_EVIDENCE`. Evidence manifest absent. **Workstreams executed: 0.** No rights, provenance, privacy, external dataset or ground-truth approvals were independently verified.
- **12-topic synthetic generation:** 1,200 records/topic × 12 topics = 14,400 records, seed 8901, 12 workers. Structural and semantic audit passed; 12/12 topic datasets included; zero audit problems. This stage did not authorize or run classical baselines.
- **Five-seed portfolio:** canonical seeds 8901, 18901, 28901, 38901, 48901; 72,000 records across 60 topic-seed JSONL datasets. Independent ZIP audit recomputed SHA-256 for all 60 JSONL files and matched all 60 manifests; all 60 record counts were 1,200; no duplicate record IDs or cross-split grouping-key overlaps were found. For topics without repeated episode/site/device metadata, the split key falls back to unique scene IDs and therefore does not establish meaningful episode/site/device/route OOD.
- **Exploratory classical baselines:** trained for C01, C02, S01, S02, H02, N01, V01, V02 and M01 in all five seeds. H01, N02 and M02 remained blocked in all five seeds. Portfolio summary: 0 experiment-PASS seeds, 5 experiment-PARTIAL seeds, 0 failed seeds. A trained baseline is not a completed experiment or scientific validation.

### Artifact digests

- Full Fast Track plan/screen + 12-topic synthetic pipeline ZIP: `a96de20a5625314cd2b8f3b236101f90555ed71c9f7b0f2073cf07c035142ea6`
- Five-seed all-12 evidence ZIP: `48170839255138ad6d77415eee02f02f8e9267e92034e8751e633a1186125d93`

### Topic-level five-seed macro-F1 (synthetic exploratory baselines)

| Topic | Mean macro-F1 | Seed scores | Disposition |
|---|---:|---:|---|
| C01 | 0.6822 | 5/5 | Exploratory baseline only |
| C02 | 0.9153 | 5/5 | Exploratory localizability baseline only; 3D reconstruction remains unvalidated |
| S01 | 0.6964 | 5/5 | Exploratory baseline only |
| S02 | 0.6655 | 5/5 | Exploratory baseline only |
| H01 | — | 0/5 | BLOCKED; room-layout/count and confounder-stratified OOD/negative controls remain open |
| H02 | 0.6788 | 5/5 | Exploratory baseline only |
| N01 | 0.7923 | 5/5 | Exploratory baseline only |
| N02 | — | 0/5 | BLOCKED; residual-detector benchmark, energy-aware controller and external thermal calibration remain open |
| V01 | 0.7126 | 5/5 | Exploratory baseline only |
| V02 | 0.9893 | 5/5 | Exploratory baseline only |
| M01 | 0.6792 | 5/5 | Exploratory baseline only |
| M02 | — | 0/5 | BLOCKED; independent dynamics review and physical validation remain open |

**Evidence boundary:** all data and baselines are synthetic-only. Physical validation, simulator-to-hardware calibration, novelty/legal clearance, independent scientific reproduction and Q1 readiness are NOT ESTABLISHED. H01, N02 and M02 remain blocked. Overall publication disposition remains **HOLD**.
