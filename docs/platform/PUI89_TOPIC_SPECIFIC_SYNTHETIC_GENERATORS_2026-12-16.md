> **H01 SCOPE UPDATE (19 December 2026):** This is a historical planning artifact. Any H01 occupancy/identity-free/privacy description in the body is superseded and is not the active research scope. The current H01 is `Adaptive Household Activity and Appliance-State Estimation`; use the Canonical 11-Topic Registry and the H01 scope-change record. Historical H01 text here must not be used as the current experiment or ground-truth contract.

> **CANONICAL SCOPE NOTICE — 19 December 2026:** This artifact originated under an earlier 12-topic portfolio. The active portfolio is now **11 research topics across six products**. **N02 is RETIRED with no replacement**; AI NOMAD has N01 only. Shared AI Core is infrastructure, not a research topic. Follow [PUI89 Canonical 11-Topic Registry](../q1-publication/PUI89_CANONICAL_11_TOPIC_REGISTRY_20261218.md) for all current IDs, titles, product mappings and scope boundaries. This notice does not establish implementation, testing, novelty clearance or validation.

---

# PUI89 Topic-Specific Synthetic Generators

**Status:** IMPLEMENTED IN SOURCE; TEST EXECUTION NOT YET VERIFIED  
**Scope:** C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01, M02  
**Dependencies:** Python standard library only

## What this adds

The topic_generators module creates reproducible, topic-specific structured scenarios and deterministic targets for all 12 current research topics. It complements the generic synthetic baseline and the RGB/depth/geometry vertical slice.

- C01: four observable external-appearance groups only; no maturity or harvest-readiness claim.
- C02: known 3D target coordinates, range, multi-view visibility and reprojection-based localization target.
- S01: terrain slope, roughness, step, clearance and friction against a declared Sentinel configuration.
- S02: body roll/pitch/rate and foot-contact/support state for balance assessment.
- H01: identity-free privacy action from synthetic sensitive-region visibility.
- H02: water-leak, smoke, temperature, current and humidity sensor state.
- N01: wheel kinematics and deterministic slip-ratio/traction target.
- N02: terrain, sinkage, clearance, payload and friction mobility-risk target.
- V01: temporal road hazard variables including TTC, water depth and friction.
- V02: modality quality/agreement and evidence sufficiency with abstention.
- M01: flood depth/current/visibility hazard assessment; it never authorizes riding.
- M02: action-conditioned one-step dynamics target for prediction research only; no actuator command is emitted.

## Run locally

From the repository root:

    py -m pytest -q tests/test_topic_generators.py
    py -m pui89_core.topic_cli generate-all --count 100 --seed 89 --out artifacts/topic_synthetic
    py -m pui89_core.topic_cli validate-all --input artifacts/topic_synthetic --seed 89

The CLI writes JSONL records and SHA-256 manifests for each topic. validate-all reports a per-topic result. It never authorizes training.

## Ground-truth and evidence limits

Labels are generated only from declared synthetic parameters, deterministic rules, geometry-like values or the stated simplified dynamics equation. Human annotation and pseudo-labels are false by construction; AI predictions are not ground truth. UNKNOWN targets have a null value. Thresholds are illustrative and must be reviewed before research claims. The structured generator does not yet produce photorealistic imagery, calibrated sensors, ROS bags, physical measurements or a validated simulator. Synthetic results do not establish real-world accuracy, product safety or physical readiness.
