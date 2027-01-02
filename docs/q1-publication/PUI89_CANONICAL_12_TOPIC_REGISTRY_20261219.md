# PUI89 — Canonical 12-Topic Research Registry

**Version:** 1.3 (Founder-approved coconut three-paper scope clarification)  
**Date:** 30 December 2026  
**Status:** DOCUMENTED / PROPOSED — 12 active topic IDs remain. Founder-approved coconut manuscript work packages C02-R and C02-S are subordinate studies under C02, not additional topic IDs. N02 remains subject to novelty review. This is not evidence of research completion.  
**Portfolio invariant:** 6 products × 12 active research topics = 12 topics across six products. Shared AI Core is infrastructure, not a seventh product.

This file is the source of truth for topic ID, product ownership, canonical working title and scope boundary. Companion documents may use shortened display labels, but must preserve the same ID, product and scientific scope. Final manuscript titles remain provisional until G1 literature review and G2 design approval.

## Founder-approved Synthetic-First Portfolio Standard — 2 January 2027

**Scope decision:** All 12 canonical research topics are to be developed and evaluated using synthetic data, including synthetic images and/or synthetic videos where appropriate to each research question. Synthetic data is the intended primary research domain, not a temporary substitute that automatically requires real-image or real-video validation before a paper can be considered complete.

1. Each topic must define its synthetic world, renderer/simulator, parameter ranges, causal observation model, deterministic or independently audited ground-truth rules, and explicit operating envelope.
2. Validate data integrity, generator determinism, label/GT recomputation, train/validation/test separation at the correct independent unit, leakage resistance, scenario coverage, nuisance/fault coverage, multi-seed reproducibility, baseline fairness, uncertainty and statistical validity.
3. Keep evaluator-only simulator truth, future state and injected fault labels out of model/planner inputs unless the method explicitly models them as causal observations available at decision time.
4. Use synthetic-only results to support claims only within the declared synthetic generator/simulator and tested parameter envelope. Do not imply field performance, real-world generalization, physical safety, biological truth or sim-to-real transfer without separate evidence.
5. Real photographs, real videos, field trials and physical robot tests are optional external-validity extensions unless a specific approved research question or journal claim explicitly requires them. Their absence is not an automatic G4 failure for a synthetic-first paper.
6. Expert taxonomy certification is not universally mandatory. For rule-generated synthetic labels, document the construct, parameterization, deterministic label function, boundary cases and limitations. Expert review is needed only when the paper claims expert-defined categories, agronomic/clinical semantics, or real-world construct validity.
7. Do not lower scientific standards: synthetic benchmarks still require credible renderer/simulator assumptions, strong baselines, ablations, robustness, statistical analysis, reproducible artifacts and claim-level novelty review.

This standard applies across all 12 topic IDs and their approved subordinate work packages, including C01, C02-R, C02-S and PSP-C03. It does not merge distinct manuscripts or permit reuse of the same test outcomes as independent evidence.

## Canonical registry

| ID | Product | Canonical working title | Primary research scope | Primary automatic GT | Explicit boundary |
|---|---|---|---|---|---|
| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations | Classify four operational groups of observable external appearance under lighting, viewpoint, texture and occlusion changes. | Synthetic material/appearance parameters and deterministic appearance-group rules. | Not biological maturity, internal quality, cultivar, harvest readiness or harvesting safety. |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Localize visible coconut targets in 3D and quantify geometric/range uncertainty under occlusion and multi-view changes. | Known 3D object geometry/transforms, camera calibration and rendered depth. | Localization output alone does not establish reachability, collision-free manipulation or safe harvesting. These require the separately specified C02-R and C02-S sub-studies and their own evidence gates. |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Estimate terrain properties and traversability conditional on a declared quadruped geometry, gait and operating envelope. | Terrain mesh/height map, contact/support state and declared robot configuration. | No universal terrain-safe label; synthetic traversability is not physical validation. |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Distinguish external terrain excitation from robot/system anomalies using synchronized dynamics and sensor evidence. | Simulator dynamics, contact forces, injected faults and deterministic event rules. | Anomaly detection is not fault diagnosis certification or autonomous recovery authority. |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation | Estimate occupancy and environmental state without identity recognition or persistent cross-session identifiers. | Simulator occupancy geometry, agent position, obstacle geometry and sensor state. | No face recognition, identity inference, demographic inference or legal-compliance claim. |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | Distinguish supported hazard, supported no-hazard and insufficient evidence under sensor faults and contradictory modalities. | Simulator hazard/event state, physical-source parameters, sensor response and injected faults. | Not a substitute for certified safety detectors or emergency response systems. |
| N01 | AI NOMAD | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Reconstruct handling events and quantify impact exposure from time-aligned inertial/contact telemetry across payload and orientation changes. | Rigid-body simulator state, contact events/impulses, sensor transforms and deterministic event rules. | Impact is not proof of physical damage; no damage diagnosis without independent physical damage GT. |
| N02 | AI NOMAD | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | Detect cooling degradation by comparing observed or simulated thermal response against a declared thermal model under workload, ambient and operating-state changes; evaluate energy-aware fan and load control within a defined portable-luggage thermal envelope. | Deterministic thermal-network simulation, known heat inputs, thermal boundary conditions, declared fan/airflow assumptions and injected cooling faults. | PROPOSED / DOCUMENTED only. Novelty HOLD; adjacent prior art exists in thermal observers/RC models, residual-based fault diagnosis, fan/airflow monitoring and energy-aware cooling. No complete claim-level patent/literature clearance, implementation, training, testing or physical validation is claimed. |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Estimate road/water geometry and road hazards under weather and visibility changes. | Road elevation, water-surface geometry, camera calibration and simulator hazard state. | No wading capability, roadworthiness or safe-crossing-depth claim. |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Estimate vehicle risk while exposing timestamp uncertainty, sensor contradiction, fault and evidence insufficiency. | Simulator world/vehicle state, timestamps, calibration state and injected sensor faults. | No autonomous steering/braking authority or vehicle safety certification. |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Estimate water depth relative to rider-view road geometry and assess two-wheel-specific hazard envelope. | Road profile/elevation, water-surface geometry and calibrated rider-view camera pose. | Not generic flood-depth detection alone; no dangerous floodwater riding tests or safe-riding guarantee. |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Detect incipient instability and distinguish road disturbances from sensor faults within a declared two-wheel dynamics envelope. | Simulator vehicle/rider state, contact state, inputs, parameters and deterministic instability rules. | No actuator control, riding safety certification or claim beyond the declared simulation envelope. |

## Founder-approved Coconut three-paper workstream (30 December 2026)

The Founder approved a controlled clarification that preserves the 12-topic / six-product invariant. C01 anchors Paper 01. C02 anchors Paper 02 localization and the subordinate C02-R reachability sub-study. C02-S is a system-level safety-aware planning and fault-recovery sub-study integrating C02/C02-R outputs; it is not a thirteenth topic or a new product. Localization metrics must never be presented as reachability or safety evidence. See [Founder-approved scope clarification](#founder-approved-coconut-three-paper-workstream-30-december-2026) for boundaries and gates.

## AI NOMAD N02 status and scope lock

N01 and N02 are distinct research topics under AI NOMAD. N02 is defined exclusively by the canonical title, research scope, automatic ground-truth sources and explicit boundary in row N02 above. No alternate N02 title or scope is active.

N02 status is PROPOSED / DOCUMENTED only. Novelty remains HOLD pending claim-level patent and literature review. This registry does not establish novelty, implementation, training, testing, or physical validation. If a defensible distinction from closest prior art cannot be established, N02 must be rejected or redesigned rather than retained solely to preserve the topic count.


## Research-question and experiment alignment

- [12-Topic Novelty Programme](PUI89_Q1_ALL_TOPIC_NOVELTY_PROGRAMME_20261219.md) and [all-topic Novelty Screening Register](PUI89_Q1_NOVELTY_SCREENING_REGISTER_ALL_ACTIVE_TOPICS_20261219.md) document current screening scope, claims and evidence gates.
- [Canonical 12-Topic Research Protocols v1.1](PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) contains active topic-specific methods, synthetic-data and automatic-GT strategies, baselines, metrics and boundaries. The superseded 16 December content is preserved in Git history.

## Naming and change-control rules

1. Topic IDs are stable identifiers; do not silently reassign an ID to a different product or research question.
2. Canonical working titles in this registry should be used in new documents. Short labels are permitted only where table width requires them.
3. Any proposed scope change requires Founder approval, a claim-level impact review, an updated canonical registry version, and synchronized updates to every affected artifact before the change is treated as current. Current documents must use only the active canonical title and scope.
4. A topic title is not a novelty claim. G1 must compare the precise task, context, GT, method and evaluation against closest prior work.
5. A product mapping does not prove the product exists or has been built.
6. Preserve the evidence states: PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. No stage advances without evidence.
7. All 12 active topics remain research candidates. The preliminary G1 screen is not a systematic review; novelty clearance remains HOLD unless a later evidence-backed decision explicitly changes it.

## Required downstream consistency

- [Full 12-Topic Consistency Audit — 20 December 2026](PUI89_FULL_12_TOPIC_CONSISTENCY_AUDIT_20261220.md) records inspected findings, implemented changes and remaining checks.

At minimum, keep this registry aligned with:
- `PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md`
- `PUI89_G1_PRELIMINARY_LITERATURE_SCREEN_12_TOPICS_20261217.md`
- `PUI89_G1_TOPIC_STATUS_20261217.csv`
- `PUI89_12_TOPIC_PUBLICATION_EXECUTION_BOARD_20261217.csv`
- `PUI89_FAST_TRACK_12_TOPIC_PUBLICATION_STRATEGY_20261217.md`
- `PUI89_MASTER_RESEARCH_COMPLETENESS_MATRIX_20261217.md`
- `PUI89_RESEARCH_NOVELTY_FRAMEWORK_V4_20261217.md`

**Current gate status:** Synthetic-First scope is Founder-approved as of 2 January 2027. G1 remains HOLD for all 12 pending topic-specific novelty evidence. This scope decision does not imply that training, testing or validation has been completed.