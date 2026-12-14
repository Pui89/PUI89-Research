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

The feature-branch model/weight candidate register contains four candidates:
- Meta SAM 2 / SAM 2.1 — CONDITIONAL, not approved; exact checkpoint licence, training-data provenance, dependencies, and CPU feasibility remain to be checked.
- Microsoft Florence-2 — CONDITIONAL, not approved; exact pinned checkpoint licence, training-data provenance, dependencies, and CPU feasibility remain to be checked.
- Meta DINOv2 — CONDITIONAL, not approved; official model card states Apache-2.0 for code/weights and names LVD-142M as pretraining data, but source-level corpus rights/provenance remain unresolved.
- OpenAI CLIP — HOLD, not approved; MIT code licence does not establish exact checkpoint rights or WIT training-data rights/provenance.

**Approved downloadable weights: 0.** Candidate registration is not model readiness. Screen model origin/control under the revised Founder policy: Chinese-origin/controlled AI models and model weights remain excluded.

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

All twelve entries currently show `TITLE_NOT_RETRIEVED` and `NOT_RUN` in the canonical topic register. Do not invent submitted paper titles. The 72-cell product-applicability matrix is separate from the 12 research topics.

## 4. Immediate maximum-speed work queues

Execute independent work in parallel, while keeping all gates evidence-backed:
1. **Governance:** Apply the revised global-data / restricted-China-technology policy to all intake docs, candidate registers, manifests, and validators.
2. **Code verification:** Run dependency-free unit tests for intake gates, training preflight, manifest validators, leakage audit, and synthetic smoke harness in an approved CPU environment. Record command, commit SHA, exit code, stdout/stderr, and report hash.
3. **Global real-data discovery:** Search official publishers worldwide, including China, for authentic images, video, RGB-D, thermal, LiDAR, radar, IMU, GPS, depth, point clouds, trajectories, telemetry, and metadata for all P01–P12 topics.
4. **Exact-file rights:** Record publisher/rightsholder, capture geography, controller, exact file/subset, licence, commercial AI-training permission, privacy/consent, retention, and download route. Unclear rights = HOLD; research-only = REJECT for commercial training.
5. **Technology exclusion:** Do not use China-origin/controlled hardware, cloud/hosted compute/storage, AI models, model weights, or model APIs. Distinguish dataset geography/publisher from infrastructure provider.
6. **Acquisition:** Download only exact assets that pass rights and privacy review; use approved non-excluded storage, quarantine, hash, scan, inspect, and keep raw media outside public Git.
7. **Automatic reference generation:** Prefer deterministic/sensor/geometry/physics/metadata labels. No human annotation and no pseudo-labels as ground truth; unsupported targets = UNKNOWN.
8. **Model gate:** Screen exact model code, weight files, dependencies, upstream provenance, and origin/control. CPU smoke first; no paid compute.
9. **Training:** Start only after per-file training preflight and explicit exact-dataset/model run approval. Begin with small reproducible CPU baselines where feasible.
10. **Checkpoint/runtime/validation:** Hash checkpoints, record lineage, clean-load test, actual device/memory/latency, grouped splits, leakage audit, independent references, confidence intervals, and failure cases.

## 5. Execution blockers that must remain visible

- Current media manifest contains zero assets.
- Current model registry reports zero approved weights and zero D2–D7 assets for all 72 routes.
- Real-data training is therefore blocked for all 72 routes.
- Synthetic smoke tooling exists, but no new successful test run is claimed in this status snapshot.
- GitHub Actions workflow-dispatch is not available through the connected GitHub actions in this session; do not bypass the restriction or use an unapproved workflow.

## 6. Required live scoreboard

Only update counts from exact repository manifests, file hashes, test reports, training logs, checkpoint hashes, runtime logs, and validation reports. Keep these statuses distinct:

`DISCOVERED → RIGHTS_SCREENED → DOWNLOAD_APPROVED → DOWNLOADED → QUARANTINED → TEST_USE_APPROVED / TRAIN_USE_APPROVED → PREFLIGHT_PASSED → TRAINED → CHECKPOINT_VERIFIED → RUNTIME_TESTED → VALIDATED`

No stage may be inferred from a preceding stage.


## 7. Founder policy update — global real-world media/data (2026-12-14)

The latest Founder direction supersedes the earlier blanket China-origin exclusion:
- Authentic real-world images, video, and raw/sensor datasets may be sourced worldwide, **including China**.
- China-origin or China-controlled hardware, cloud/hosted compute/storage, and AI models/model weights/model APIs remain excluded.
- A China-based dataset publisher or China-captured scene is not, by itself, a rejection reason.
- Dataset download must not require PUI89 to provision or rely on excluded Chinese cloud/compute/storage infrastructure.
- Commercial AI-training rights, exact-file provenance, privacy/legal basis, integrity, and permitted use must still pass per exact file/subset. Public availability is not permission.

Re-screen the existing registers under the revised policy. Do not automatically approve previously held candidates; update each record only with evidence.

## 8. Initial real-world data discovery shortlist (not yet rights-approved)

| Source / candidate | Real data | Relevant PUI89 workstreams | Current decision |
|---|---|---|---|
| FPV Labs EgoAtlas (CC BY 4.0 dataset card; includes recorded work sites in China and other countries) | Egocentric stereo video, IMU, real work activities | HOME, NOMAD, Sentinel perception research where task match is demonstrated | DISCOVERED; verify upstream licence, exact downloadable subset, privacy/consent, and commercial AI-training scope before approval |
| NVIDIA PhysicalAI-Autonomous-Vehicles | Multi-camera driving clips and sensor data across 25 countries | SUV P09/P10; scooter P11/P12 only where relevant signals exist | DISCOVERED; inspect dataset agreement and exact download terms before approval |
| Official USDA ARS image records already in the candidate register | Real coconut/palm imagery; official agency source | Coconut P01/P02 | DISCOVERED; exact asset rights/credit and Founder per-file approval remain pending |
| Open robotics dataset catalogues (publisher links only) | Robot video, images, sensor/trajectory data | HOME P03/P04; Sentinel P05/P06; NOMAD P07/P08 | DISCOVERY INDEX ONLY; inspect each original publisher's licence and files individually |

The shortlist is not a download approval, rights approval, or claim that any dataset is already in PUI89 storage. For example, CN-Celeb's official page states that it is for research only and prohibits commercial use; therefore it is **REJECT for PUI89 commercial training**, despite being downloadable on request. Do not confuse accessibility with commercial permission.

## 9. Revised immediate acquisition order

1. Expand real image/video/sensor-data discovery across all 12 topics and six products in parallel, with no country whitelist.
2. Prioritize official dataset owners and direct downloadable subsets with explicit commercial AI-training rights.
3. Separate dataset publisher/capture geography from technology infrastructure provider; exclude China hardware, cloud, hosted compute/storage, and AI models.
4. Screen exact files, licence text, privacy, capture/source provenance, and hashes before training authorization.
5. Download eligible exact files to approved non-excluded storage, quarantine, inspect, and record integrity.
6. Begin test/training only after exact-file use approval and model/dependency preflight. No human annotation and no pseudo-labels as ground truth.
