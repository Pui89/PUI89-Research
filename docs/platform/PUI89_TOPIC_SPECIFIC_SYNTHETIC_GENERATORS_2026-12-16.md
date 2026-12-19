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
- N01: rigid-body luggage handling events, contact impulses, payload/orientation and time-aligned inertial measurements.
- N02: simplified lumped thermal-RC trajectories, injected heat-sink/fan/airflow degradation, fan energy and sensor-fault-aware UNKNOWN targets.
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
