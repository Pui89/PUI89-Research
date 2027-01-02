# PUI89 Q1 Experiment Harness — v0.1.0

## Purpose
A standard-library-only deterministic harness covering the 12 canonical topic IDs. It checks the first engineering layer: scenario row creation, deterministic rule labels, provenance fields, group-level split manifests, SHA-256 hashes and a simple nearest-centroid baseline.

## Critical scientific boundary
**This is a synthetic-PROXY pipeline smoke test only. It is not a physics simulator, image/video renderer, realistic sensor simulator, independent ground-truth source, scientific benchmark, trained model, or paper result.** The rules directly encode the proxy labels, so any measured proxy accuracy is not evidence of real-world task performance and must never be inserted into manuscript Results as a research finding.

## Run (Python 3.9+; standard library only)
\`\`\`bash
python experiments/proxy_harness/pui89_q1_harness.py --out artifacts/synthetic_proxy_v0.1 --groups 600 --repeats 3
python -m unittest discover -s experiments/proxy_harness -p 'test_*.py' -v
\`\`\`

Expected default volume: 12 topics × 600 scenario groups × 3 correlated variants = 21,600 proxy rows.

## Outputs per topic
- \`<TOPIC>_proxy.csv\`: deterministic proxy feature rows and rule labels.
- \`<TOPIC>_split_manifest.csv\`: stable group-level train/validation/test assignments.
- \`<TOPIC>_manifest.json\`: class counts, group/sample split counts, SHA-256 digests, smoke-test baseline score and explicit limitation status.
- \`portfolio_summary.json\`: combined run summary.

## Split policy
All variants of a scenario group remain in one split. Assignment is stable from SHA-256 of group ID. Default approximate allocation is 70/15/15 at group level; exact counts depend on the stable hash buckets. Never split individual rows randomly.

## Ground-truth policy
The proxy harness records \`DETERMINISTIC_PROXY_RULE_V1\` and \`SYNTHETIC_PROXY_NOT_PHYSICS_GROUND_TRUTH\`. This is deliberately distinct from the final study requirement: automatic labels must eventually derive from topic-specific simulator state, calibrated geometry, physical equations, direct calibrated measurements or traceable metadata. No human annotation, manual correction, pseudo-labels, clustering labels or AI predictions as GT.

## Required next engineering step per topic
Replace the proxy feature/label function with a validated domain generator:
- C01: render object/material appearance parameters and controlled image formation.
- C02: mesh, camera intrinsics/extrinsics, depth, visibility and world-frame target geometry.
- S01: terrain mesh + declared robot/gait/payload/contact model.
- S02: synchronized gait/contact/IMU/joint/motor dynamics with separately injected causes.
- H01: room geometry, anonymous occupancy state and range/depth sensor model.
- H02: causal hazard state and independent sensor response/fault models.
- N01: rigid-body luggage pose, contact impulses and handling-event state machine.
- N02: multi-node thermal network, boundary conditions, heat loads, fan/airflow and fault injection.
- V01: road/water geometry, calibrated vehicle camera and adverse-weather image formation.
- V02: multi-rate sensor streams, true timestamps, calibration and injected degradation.
- M01: road profile, water-surface geometry and calibrated rider-camera projection.
- M02: declared two-wheel dynamics, rider/vehicle state, road disturbance and sensor faults.

For each replacement, add unit/property tests, conservation or geometry checks where relevant, deterministic seed replay, group-split leakage checks and independent reference validation. Keep simulation and physical evidence in separate directories/manifests.

## Status
Harness source and unit tests are committed. A local smoke test of the initial implementation completed 12 topics and 21,600 rows with 6/6 tests passing and matching hashes on repeated runs. This statement refers to the local test run, not a GitHub Actions run. Remote branch has not been run in CI. No training, physical test or paper experiment is claimed.
