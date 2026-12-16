# PUI89 — Canonical 12-Topic Research Registry

**Version:** 1.0  
**Date:** 17 December 2026  
**Status:** DOCUMENTED / PROPOSED — canonical identity and scope registry; not evidence of research completion.  
**Portfolio invariant:** 6 products × 2 topics = 12 topics. Shared AI Core is infrastructure, not a seventh product.

This file is the source of truth for topic ID, product ownership, canonical working title and scope boundary. Companion documents may use shortened display labels, but must preserve the same ID, product and scientific scope. Final manuscript titles remain provisional until G1 literature review and G2 design approval.

## Canonical registry

| ID | Product | Canonical working title | Primary research scope | Primary automatic GT | Explicit boundary |
|---|---|---|---|---|---|
| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations | Classify four operational groups of observable external appearance under lighting, viewpoint, texture and occlusion changes. | Synthetic material/appearance parameters and deterministic appearance-group rules. | Not biological maturity, internal quality, cultivar, harvest readiness or harvesting safety. |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Localize visible coconut targets in 3D and quantify geometric/range uncertainty under occlusion and multi-view changes. | Known 3D object geometry/transforms, camera calibration and rendered depth. | Localization is not reachability, collision-free manipulation or safe harvesting. |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Estimate terrain properties and traversability conditional on a declared quadruped geometry, gait and operating envelope. | Terrain mesh/height map, contact/support state and declared robot configuration. | No universal terrain-safe label; synthetic traversability is not physical validation. |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Distinguish external terrain excitation from robot/system anomalies using synchronized dynamics and sensor evidence. | Simulator dynamics, contact forces, injected faults and deterministic event rules. | Anomaly detection is not fault diagnosis certification or autonomous recovery authority. |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation | Estimate occupancy and environmental state without identity recognition or persistent cross-session identifiers. | Simulator occupancy geometry, agent position, obstacle geometry and sensor state. | No face recognition, identity inference, demographic inference or legal-compliance claim. |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | Distinguish supported hazard, supported no-hazard and insufficient evidence under sensor faults and contradictory modalities. | Simulator hazard/event state, physical-source parameters, sensor response and injected faults. | Not a substitute for certified safety detectors or emergency response systems. |
| N01 | AI NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Reconstruct handling events and quantify impact exposure from time-aligned inertial/contact telemetry across payload and orientation changes. | Rigid-body simulator state, contact events/impulses, sensor transforms and deterministic event rules. | Impact is not proof of physical damage; no damage diagnosis without independent physical damage GT. |
| N02 | AI NOMAD | Privacy-Preserving Context-Aware Travel Environment Perception | Estimate free space and dynamic-obstacle motion in travel scenes while measuring privacy leakage and uncertainty. | Simulator scene/free-space geometry, obstacle position/velocity, camera pose and occlusion. | No persistent identity, face recognition, re-identification or broad novelty claim for privacy-preserving navigation. |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Estimate road/water geometry and road hazards under weather and visibility changes. | Road elevation, water-surface geometry, camera calibration and simulator hazard state. | No wading capability, roadworthiness or safe-crossing-depth claim. |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Estimate vehicle risk while exposing timestamp uncertainty, sensor contradiction, fault and evidence insufficiency. | Simulator world/vehicle state, timestamps, calibration state and injected sensor faults. | No autonomous steering/braking authority or vehicle safety certification. |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Estimate water depth relative to rider-view road geometry and assess two-wheel-specific hazard envelope. | Road profile/elevation, water-surface geometry and calibrated rider-view camera pose. | Not generic flood-depth detection alone; no dangerous floodwater riding tests or safe-riding guarantee. |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Detect incipient instability and distinguish road disturbances from sensor faults within a declared two-wheel dynamics envelope. | Simulator vehicle/rider state, contact state, inputs, parameters and deterministic instability rules. | No actuator control, riding safety certification or claim beyond the declared simulation envelope. |

## AI NOMAD correction / migration record

An earlier version of `PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md` incorrectly assigned these scopes to AI NOMAD:
- Legacy N01: Adaptive Wheel–Terrain Interaction.
- Legacy N02: Traversability and Mobility-Failure Prediction.

These two wheel/terrain scopes are **DEPRECATED under AI NOMAD**. They are not active N01/N02 definitions and must not be used for current AI NOMAD datasets, GT, experiments, manuscripts or product claims. The active AI NOMAD scope is:
- N01: luggage handling-event reconstruction and impact exposure from multimodal sensor data.
- N02: privacy-preserving travel free-space and dynamic-obstacle perception.

The change is a topic taxonomy/scope correction, not a claim that the legacy research is invalid in general. If PUI89 later wishes to study wheel–terrain interaction, it must be proposed as a separately reviewed research topic with an available product owner and without reusing N01/N02 identifiers.

## Research-question and experiment alignment

- [12-Topic Research Alignment Matrix](PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md) is the authoritative companion for each topic's falsifiable research question, hypothesis, independent variables, automatic GT, primary outcomes and falsification criteria.
- [12-Topic Research Protocols](PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) contains the operational methods and evaluation procedures. Where older V4 text differs, use the current registry, alignment matrix and Version 1.1 protocols.

## Naming and change-control rules

1. Topic IDs are stable identifiers; do not silently reassign an ID to a different product or research question.
2. Canonical working titles in this registry should be used in new documents. Short labels are permitted only where table width requires them.
3. Any scope change must record the old title/scope, new title/scope, reason, affected artifacts and migration date.
4. A topic title is not a novelty claim. G1 must compare the precise task, context, GT, method and evaluation against closest prior work.
5. A product mapping does not prove the product exists or has been built.
6. Preserve the evidence states: PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. No stage advances without evidence.
7. All 12 topics remain research candidates. The preliminary G1 screen is not a systematic review; novelty clearance remains HOLD unless a later evidence-backed decision explicitly changes it.

## Required downstream consistency

At minimum, keep this registry aligned with:
- `PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md`
- `PUI89_G1_PRELIMINARY_LITERATURE_SCREEN_12_TOPICS_20261217.md`
- `PUI89_G1_TOPIC_STATUS_20261217.csv`
- `PUI89_12_TOPIC_PUBLICATION_EXECUTION_BOARD_20261217.csv`
- `PUI89_FAST_TRACK_12_TOPIC_PUBLICATION_STRATEGY_20261217.md`
- `PUI89_MASTER_RESEARCH_COMPLETENESS_MATRIX_20261217.md`
- `PUI89_RESEARCH_NOVELTY_FRAMEWORK_V4_20261217.md`

**Current gate status:** taxonomy correction documented; G1 remains HOLD for all 12; no topic is cleared for novelty; no training, testing, independent validation or physical validation is implied.
