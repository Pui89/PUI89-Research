# PUI89 Maximum-Speed Execution Status — 6 Products × 12 Q1 Topics × 72 Applicability Cells

**Snapshot date:** 2026-12-14  
**Branch:** pui89/max-speed-execution-20261214  
**Status:** Repository audit and execution coordination; no real-data training is claimed.

## 1. Current repository evidence

The main-branch Shared AI Core model registry contains **72 product-topic workstream records** (six products × twelve perception workstreams). A programmatic aggregation of the checked-in registry returned:

| Measure | Verified repository value |
|---|---:|
| Product-topic workstream records | 72 |
| Records with approved weights | 0 |
| Records with any D2–D6 assets | 0 |
| Records with D7 assets | 0 |
| Records with training authorized | 0 |
| Records with training executed | 0 |
| Records with evaluation executed | 0 |
| Trainer implementations marked source-only / not runtime-verified | 72 (66 standard + 6 audit routes) |

The 72 records are applicability/workstream routes, not 72 trained models. The separate canonical research register contains twelve Q1 topic archetypes (P01–P12, two per product); exact submitted Q1 paper titles remain unrecovered in the checked-in register. Do not invent titles.

## 2. Model and weight candidates

The feature-branch model/weight candidate register now contains four candidates:
- Meta SAM 2 / SAM 2.1 — CONDITIONAL, not approved; exact checkpoint licence, training-data provenance, dependencies, and CPU feasibility remain to be checked.
- Microsoft Florence-2 — CONDITIONAL, not approved; exact pinned checkpoint licence, training-data provenance, dependencies, and CPU feasibility remain to be checked.
- Meta DINOv2 — CONDITIONAL, not approved; official model card states Apache-2.0 for code/weights and names LVD-142M as pretraining data, but source-level corpus rights/provenance remain unresolved.
- OpenAI CLIP — HOLD, not approved; MIT code licence does not establish exact checkpoint rights or WIT training-data rights/provenance.

**Approved downloadable weights: 0.** Candidate registration is not model readiness. Re-screen every candidate under the current non-China-all-resources policy before any download or use.

## 3. Canonical twelve-topic map

The checked-in topic register recovers these topic archetypes (not the exact submitted Q1 paper titles):

| Topic | Product | Canonical task archetype |
|---|---|---|
| P01 | Coconut Harvest AI | coconut_four_stage_maturity |
| P02 | Coconut Harvest AI | coconut_instance_count_and_3d_harvest_target |
| P03 | AI HOME | identity_free_indoor_hazard_perception |
| P04 | AI HOME | human_aware_navigation_and_safe_hold |
| P05 | PUI89 Sentinel | quadruped_terrain_obstacle_slip_perception |
| P06 | PUI89 Sentinel | quadruped_stability_and_balance_loss_prediction |
| P07 | AI NOMAD | nomad_free_space_and_traversability |
| P08 | AI NOMAD | four_wheel_terrain_interaction_and_failure_prediction |
| P09 | PUI89 AI Global SUV | multimodal_temporal_road_hazard_world_model |
| P10 | PUI89 AI Global SUV | evidence_conditioned_self_challenging_risk_assessment |
| P11 | PUI89 AI Step-Through Scooter | scooter_flood_hazard_and_water_depth_estimation |
| P12 | PUI89 AI Step-Through Scooter | action_conditioned_two_wheeler_future_state_prediction |

All twelve entries currently show `TITLE_NOT_RETRIEVED` and `NOT_RUN` in the canonical topic register. Do not invent submitted paper titles.

The 72-cell product-applicability matrix is a separate cross-product coverage register. Do not confuse the 72 cells with 72 Q1 papers or 72 model checkpoints.

## 4. Immediate maximum-speed work queues

Execute independent work in parallel, while keeping all gates fail-closed:

1. **Governance:** Apply `PUI89_FOUNDER_POLICY_OVERRIDE_NON_CHINA_ALL_RESOURCES_2026-12-14.md` to older intake docs, model candidates, supplier records, and validators.
2. **Code verification:** Run dependency-free unit tests for the strict intake gate, training preflight, manifest validators, leakage audit, and 12-route synthetic smoke harness in an approved CPU environment. Record command, commit SHA, exit code, stdout/stderr, and report hash. Synthetic smoke is plumbing only.
3. **Source discovery:** For every P01–P12 topic and all six products, expand official non-China sources in parallel. Record exact file/subset, source/version, origin, publisher, controller, licence, commercial AI training permission, copy/retention, privacy, and zero-cost access.
4. **Exact-file rights:** Keep all incomplete provenance or ambiguous licence records HOLD. No source-level or collection-level shortcut.
5. **Acquisition:** Download only exact assets that have passed the current policy and have a documented per-file PUI89 review. Respect existing transfer caps and keep raw media outside public Git.
6. **Data integrity:** Hash exact bytes, record size and immutable provenance, quarantine, scan, and inspect. Keep each permitted use separate: download, test, annotate/derive, train, and redistribute.
7. **Automatic reference generation:** Prefer deterministic/sensor/geometry/physics/metadata labels. Do not human-annotate or use model-generated pseudo-labels as ground truth. Mark unsupported targets UNKNOWN.
8. **Model gate:** Screen model code, exact weight files, dependencies, upstream provenance, and origin/control. CPU smoke first; no paid compute.
9. **Training:** Start only after a per-file training preflight and explicit exact-dataset/model run approval pass. Begin with small reproducible CPU baselines where feasible.
10. **Checkpoint:** Hash checkpoint, record model/config/code/data lineage, and pass a clean load test.
11. **Runtime:** Record actual device, memory, latency, throughput, failure and abstention behaviour.
12. **Validation / Q1:** Freeze grouped splits, audit leakage, use independent reference measurements, report confidence intervals and failure cases. Submit each paper only after its own Q1 acceptance gate.

## 5. Execution blockers that must remain visible

- Current media manifest contains zero assets.
- Current model registry reports zero approved weights and zero D2–D7 assets for all 72 routes.
- Real-data training is therefore blocked for all 72 routes.
- The repository contains synthetic smoke tooling, but no result from a new run is claimed in this status snapshot.
- The merged non-China intake PR does not itself download media or execute training.
- GitHub Actions workflow-dispatch is not available through the connected GitHub actions in this session; do not bypass the restriction or use an unapproved workflow.

## 6. Required live scoreboard

Only update counts from exact repository manifests, file hashes, test reports, training logs, checkpoint hashes, runtime logs, and validation reports. Keep these statuses distinct:

`DISCOVERED → RIGHTS_SCREENED → DOWNLOAD_APPROVED → DOWNLOADED → QUARANTINED → TEST_USE_APPROVED / TRAIN_USE_APPROVED → PREFLIGHT_PASSED → TRAINED → CHECKPOINT_VERIFIED → RUNTIME_TESTED → VALIDATED`

No stage may be inferred from a preceding stage.
