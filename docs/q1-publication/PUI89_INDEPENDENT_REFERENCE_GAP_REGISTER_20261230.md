# PUI89 Independent-Reference Gap Register — 2026-12-30

**Status:** GAP OPEN — all 12 topics.  
**Purpose:** Convert the source-level independent-GT audit into a machine-checkable, fail-closed control.  
**Authority:** Canonical 12-topic registry.  
**Interpretation:** A second implementation can check arithmetic or software consistency; it is not physical ground truth. Physical validation still requires independently calibrated instruments and controlled experiments.

## Current gate state

- Synthetic labels remain generator-derived.
- Independent computational-reference implementations: 0/12 verified.
- Independent physical references available: 0/12.
- Physical validation performed: 0/12.
- Q1 readiness: BLOCKED for all 12.
- No human annotation, manual label correction, pseudo-labels, or model predictions as ground truth.
- UNKNOWN/ABSTAIN is not a safe decision.

The machine-readable ledger is `config/independent_reference_gaps.v1.json`; `tools/validate_independent_reference_gaps.py` rejects status promotion without an explicit source change and review. The validator checks status honesty and completeness only; it does not generate reference labels or prove scientific validity.

## Topic-specific next evidence

| Topic | Reference gap | Required next evidence |
|---|---|---|
| C01 | Internal rule recomputation is only a candidate | Freeze an independently specified four-group observable appearance ontology; obtain calibrated, rights-cleared physical appearance measurements across objects and lighting. |
| C02 | Separate reference source required | Generate analytic 3D scenes independently of the target-generation path; independently triangulate projected observations and later compare with traceable metrology. |
| S01 | Internal rule recomputation is only a candidate | Implement a separate geometry/support-margin reference and analytical boundary tests; measure traction, contact and stability for a frozen robot/gait/payload envelope. |
| S02 | Separate reference source required | Implement an independently derived dynamics/signal source model and controlled fault-injection fixtures; later compare against synchronized IMU, force and contact measurements. |
| H01 | Separate reference source required | Create an isolated simulator scene-state occupancy oracle and a privacy threat-model suite for cross-session linkage and sensitive-attribute inference. |
| H02 | Internal rule recomputation is only a candidate | Implement an independent hazard/sensor-response model and fault matrix; calibrate smoke, temperature, water and electrical references in safe laboratory conditions. |
| N01 | Separate reference source required | Build an independently derived rigid-body/contact reference; later use an instrumented handling rig with synchronized event timing and contact-force measurements. |
| N02 | Internal rule recomputation is only a candidate | Implement a separate thermal RC/energy-balance solver with analytic limiting cases; measure thermal parameters, fan curve, airflow and controlled degradation. |
| V01 | Separate reference source required | Generate independent road/water geometry and sensor projections; later compare with surveyed road profiles and calibrated water-depth references. |
| V02 | Internal rule recomputation is only a candidate | Implement a separate timestamp/fault/abstention oracle and hardware-in-loop timing fixtures; establish independent episode-level hazard references. |
| M01 | Separate reference source required | Generate independent road/water surfaces and rider-camera geometry; later survey depth/current/road profile and calibrate camera pose. |
| M02 | Internal rule recomputation is only a candidate | Implement a second two-wheel dynamics solver with analytic/property tests; validate parameters on an instrumented rig or controlled test track. |

## Release rule

No topic may be promoted to independent-reference verified, physical-reference available, physically validated, novelty-cleared or Q1-ready by synthetic seed replication, a structural validator, a semantic audit or a second call to the same generator. Every promotion requires a versioned protocol, independent source, calibration/uncertainty, provenance/hash, frozen split, reproducible results and review appropriate to the claim.
