# PUI89 — 12-Topic Fast Implementation Batch 01

**Date:** 20 December 2026  
**Status:** IMPLEMENTED IN SOURCE / TESTS ADDED / EXECUTION NOT VERIFIED  
**Scope:** Focused semantic corrections to the deterministic synthetic generator layer. This batch does not establish novelty, model training, publication readiness, or physical validation.

## Changes in this batch

| Area | Change | Evidence |
|---|---|---|
| C02 | Replaced random view-count-only placeholder with four calibrated pinhole camera views, explicit per-view occlusion state, projected image coordinates, and deterministic geometry-derived target coordinates. | `src/pui89_core/topic_generators.py`; C02 projection/occlusion invariant test |
| H01 | Changed target from a privacy action label to canonical identity-free occupancy state; added noisy synthetic motion/thermal channels and door-event evidence; explicitly excludes identity data. | `src/pui89_core/topic_generators.py`; H01 identity-free occupancy test |
| V02 | Added latent simulator hazard state, per-modality timestamp age and quality, noisy estimates, stale/low-quality filtering, conflict spread, and UNKNOWN abstention when evidence is insufficient. | `src/pui89_core/topic_generators.py`; V02 asynchronous/abstention test |
| Packaging | Repaired malformed multiline `[project.scripts]` declarations in `pyproject.toml`. | `pyproject.toml` |

## Test additions

- C02 projection coordinates must agree with declared camera intrinsics, camera offsets and 3D target geometry; occlusion mask must match visible projections.
- H01 ground truth must represent occupancy and must not require or contain identity features.
- V02 must filter by timestamp and quality, and must emit UNKNOWN with null value when evidence fails the sufficiency/conflict gate.

Existing all-topic deterministic generation, manifest hashing, label-policy and N02 thermal tests remain in place.

## Important limits and next implementation batch

1. The changes are source-level synthetic improvements. They are not photorealistic rendering, calibrated physical sensors, ROS integration, or hardware evidence.
2. C02 projection currently uses a simplified pinhole camera model and synthetic lateral camera offsets. Lens distortion, full camera extrinsics, occluder geometry and renderer validation remain future work.
3. H01 synthetic occupancy channels do not establish real-world privacy guarantees; threat-model and leakage evaluation remain required.
4. V02 timestamp/quality fusion is a simplified controlled benchmark; sensor-specific error models and calibration remain required.
5. S02, H02, N01, N02, S01, V01, M01 and M02 still require their topic-specific semantic and physics validation work. Do not infer they are complete from this batch.
6. No tests were executed in this batch. No GitHub Actions, training, external paid compute, merge or deployment was initiated.

## Evidence policy

No human annotation, manual label correction or pseudo-labels. Simulator state and declared deterministic equations are the only synthetic ground-truth sources. AI predictions are never ground truth. Insufficient evidence is UNKNOWN. Keep synthetic and physical evidence separate.

## Immediate next actions

1. Execute `python -m pytest tests/test_topic_generators.py -q` in an approved local/free environment and attach the complete output.
2. Run the all-topic generator smoke command and archive manifests plus SHA-256.
3. Extend the same semantic audit to S02, H02, N01 and N02 before any training authorization.
4. Begin claim-level novelty and patent review independently for all 12 topics.
