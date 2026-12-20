# PUI89 Fast Parallel Development Execution — 12 Topics / 6 Products

> **Execution update (20 December 2026):** The authoritative operational sprint is now [PUI89 Parallel Q1 Submission Sprint — 12 Topics](PUI89_PARALLEL_Q1_SUBMISSION_SPRINT_12_TOPICS_20261220.md). Where this earlier plan conflicts with that sprint, the sprint controls. In particular, current main-branch source and tests already contain a thermal N02 generator; the old N02 travel-perception mismatch below is historical and must not be treated as a current code defect. Test execution remains NOT YET VERIFIED.

**Date:** 20 December 2026  
**Policy:** Fast-Track Development, maximum speed with legal, privacy, provenance, security and evidence gates preserved.  
**Status:** EXECUTION PLAN / DOCUMENTED. This file does not claim implementation or validation.  
**Canonical naming authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`

## 1. Operating model

Develop all six product lines in parallel, with two topic workstreams per product (12 total). Do not serialize all research behind the first paper. Share reusable engineering components, but keep topic-specific ground truth, evaluation and claims separate.

Each workstream moves independently through:

`Proposed → Discovered → Screened → Approved → Implemented → Trained → Tested → Validated`

Every gate must have evidence. Use status labels `DOCUMENTED`, `IMPLEMENTED`, `TESTED`, `NOT YET VERIFIED`; decisions `PASS`, `CONDITIONAL/HOLD`, `REJECT`. No paper, model, dataset or product is marked complete based on a plan or a successful software smoke test alone.

## 2. Twelve parallel workstreams

| Product lane | Topic | Research execution lane | First concrete deliverable |
|---|---|---|---|
| Coconut Harvest AI | C01 | Appearance-group synthetic benchmark | Perspective/lighting/appearance scene generator and exact four-group GT |
| Coconut Harvest AI | C02 | Occlusion-aware 3D reconstruction | Perspective multi-view coconut-cluster generator, depth, instance masks, geometry GT |
| PUI89 Sentinel | S01 | Robot-conditioned terrain traversability | Terrain mesh/heightfield + robot footprint/clearance/friction GT |
| PUI89 Sentinel | S02 | Terrain vibration vs robot anomaly | Physics/simulator vibration decomposition scenarios with fault injection |
| AI HOME | H01 | Identity-free occupancy | Anonymous occupancy scenes and privacy-preserving occupancy GT |
| AI HOME | H02 | Sensor-fault-aware home hazard evidence | Time-aligned hazard events, sensor quality/fault/freshness and UNKNOWN cases |
| AI NOMAD | N01 | Luggage handling-event reconstruction | Rigid-body event sequences, synchronized IMU/contact/force and impact isolation variables |
| AI NOMAD | N02 | Thermal residual detection and energy-aware cooling | Thermal RC simulator, workload/ambient/fan telemetry, degradation/fault GT and safe control constraints |
| PUI89 AI Global SUV | V01 | Road/water hazard perception | Temporal road/water scenes with metric geometry and hazard GT |
| PUI89 AI Global SUV | V02 | Asynchronous multimodal risk estimation | Timestamp-skewed sensor streams, fault injection, uncertainty and abstention GT |
| AI Step-Through Scooter | M01 | Rider-view floodwater depth and mobility hazard | Calibrated camera/water-plane geometry and depth GT |
| AI Step-Through Scooter | M02 | Two-wheel stability anomaly under sensor faults | Physics-guided two-wheel dynamics with IMU/wheel-sensor fault injection |

Canonical titles must remain unchanged. This table uses short descriptions only.

## 3. Parallel execution waves

### Wave A — Shared foundations (run concurrently)
- **A1 — Data rights/provenance gate:** file-level lawful access, download, commercial use, AI training, derivatives, provenance, privacy, SHA-256 and technology-origin checks.
- **A2 — Synthetic ground-truth engine:** deterministic scene/state generation, no human annotation, no manual correction, no pseudo-labels; AI predictions never GT; unsupported states UNKNOWN.
- **A3 — Reproducibility engine:** stable seeds, manifests, split-by-source/family, hash verification, environment/command/output capture.
- **A4 — Evaluation engine:** common metric reporting, uncertainty calibration, abstention/selective risk, robustness and group-leakage tests.
- **A5 — Literature/patent collision review:** topic-specific full-text and claim-level analysis; all topics remain Novelty HOLD until evidence supports a narrower claim.

### Wave B — Six product lanes (parallel)
Each product lane implements its two topic generators and baseline evaluation independently while reusing Wave A interfaces. The first publication lane is Coconut Harvest AI; C01 and C02 are developed concurrently, with C02 protocol already documented in PR #274.

### Wave C — AI integration (parallel only after each lane's data gate)
Select models independently per topic after code/weights/license/commercial/training rights/origin checks. Benchmark against deterministic and non-learned baselines. Keep model detection/segmentation errors separate from geometric/physical estimation errors. CPU-first; free compute only.

### Wave D — Publication packages (parallel)
Each paper package contains: claim-level related-work matrix, preregistered questions/hypotheses, dataset/data-card, automatic-GT specification, baseline implementation, ablations, statistical analysis, limitations, reproducibility bundle and target-journal fit. Submit only after measured results and novelty review.

## 4. Current code-to-registry alignment status (20 December 2026)

The current main-branch source was re-inspected against the canonical registry:

- `src/pui89_core/topic_generators.py` contains a thermal RC simulation branch for canonical N02, including injected cooling degradation, fan-energy telemetry and sensor-fault/stale-data UNKNOWN handling.
- `tests/test_topic_generators.py` includes N02 scope, fault-abstention, deterministic-output and nonnegative-energy tests.
- `docs/platform/PUI89_TOPIC_SPECIFIC_SYNTHETIC_GENERATORS_2026-12-16.md` describes N02 as a simplified thermal-RC scenario.
- These are source and test artifacts only. The test suite has not been verified as executed in this review; the thermal model is not calibrated against physical luggage hardware and is not physical validation.
- The former travel-environment/free-space N02 mismatch is a historical issue and is not the current source implementation. Never restore that retired scope.
- The 12-topic structured generator does not replace missing topic-specific photorealistic/calibrated sensor pipelines. C02 still requires its perspective/multi-view geometry vertical slice and validation.

Use the new parallel submission sprint for current priorities and per-topic release gates.

## 5. Rubber integration — scientifically bounded

- **N01:** investigate natural-rubber outer layer + natural-latex inner cushioning as a mechanical isolation subsystem. Model and measure transmitted acceleration/impact response, temperature/humidity dependence, compression/creep and mass trade-offs. Compare against a rigid baseline and at least one non-rubber control material with rights/provenance established. Do not infer damage or protection from an impact index alone.
- Do not force rubber into unrelated topics merely to satisfy a theme. Any additional use must be justified by a measurable physical variable and a clear causal role.

## 6. Shared technical contracts

Every generator emits a versioned record containing:
- canonical `topic_id`, `product_id`, `sample_id`, `scene_or_episode_family_id`, seed and generator version;
- source/provenance and rights record for every external asset;
- deterministic simulator/geometry state and explicit GT source/rule;
- timestamps, coordinate frames, units and calibration parameters where applicable;
- `human_annotation_used=false`, `manual_correction_used=false`, `pseudo_labels_used=false`;
- UNKNOWN status for insufficient, faulty or unsupported evidence;
- SHA-256 for each output file and canonical manifest;
- train/validation/test split assigned by family/source before model development;
- `training_approved=false` until a separate founder approval gate is passed.

## 7. China-origin media and technology boundary

China-origin images, videos and raw data are eligible for discovery/use/download only when each file independently passes lawful access, commercial-use, AI-training, derivative-rights, provenance, privacy and SHA-256 checks.

China-origin or China-controlled models/weights, hardware, sensors, robotics, components, compute/cloud/infrastructure and platform dependencies remain excluded. Record media origin separately from technology/dependency origin and processing location. No Kaggle or paid sources.

## 8. Speed controls without evidence shortcuts

- Workstreams may proceed in parallel when they do not depend on an unresolved upstream gate.
- Shared interfaces are frozen early; topic-specific physics and labels are not homogenized.
- Run small deterministic pilots first, then scale only after integrity and leakage checks pass.
- Use a stop rule: once a topic has enough lawful, diverse, rights-cleared data for its preregistered pilot, stop broad discovery and move to implementation.
- No unapproved GitHub Actions, merges, deployments, paid compute, purchases or external services.
- Never describe code as tested unless tests were actually run against the relevant commit/environment.
- Never claim Q1 suitability, novelty, physical safety or product readiness from synthetic smoke tests.

## 9. Current execution authority

Follow [PUI89 Parallel Q1 Submission Sprint — 12 Topics](PUI89_PARALLEL_Q1_SUBMISSION_SPRINT_12_TOPICS_20261220.md) for the current simultaneous work packages, implementation cohorts, first-paper selection, release gates and submission-readiness board. Do not use the historical queue below this document's previous version as the active order.

## 10. Current evidence boundary

Existing source contains structured topic generators and schematic visual fixtures, but source inspection alone does not establish that their tests pass or that their labels are scientifically adequate. The C02 3D protocol is documented; perspective/multi-view geometry still requires its own execution and validation evidence. The inspected `topic_generators.py` on this branch contains a simplified thermal-RC N02 scenario with injected cooling faults, fan-energy telemetry and UNKNOWN handling for stale/faulty temperature telemetry. This is a source-level synthetic prototype, not a calibrated physical thermal model; its tests have not been verified as executed. No N02 canonical-scope mismatch is identified in this inspected source. No new dataset, training run, Q1 result, novelty PASS or physical validation is claimed by this plan.
