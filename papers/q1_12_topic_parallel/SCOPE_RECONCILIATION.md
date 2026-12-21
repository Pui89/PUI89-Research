# PUI89 — 12-Topic Canonical Scope Reconciliation Register

**Status:** Audit and proposed resolutions only. No Founder-approved canonical scope is silently changed by this document.

## Why reconciliation is required

The Research synthetic generator and Shared AI Core registry assign the same topic IDs to materially different tasks. A manuscript cannot be frozen for Q1 submission while its title, target label, generator and canonical registry describe different scientific questions.

| ID | Generator implementation | Shared AI Core registry | Current disposition |
|---|---|---|---|
| C01 | Four-bin observable external appearance score; explicitly not biological maturity | Visual coconut maturity-stage understanding | HOLD. Candidate resolution: rename scope to observable appearance grouping; do not infer maturity. |
| C02 | Calibrated multi-view 3D target localization with pixel projections and occlusion | 3D coconut harvest-target localization | ALIGNED at high level. Clarify correspondence is supplied by view IDs and image data are not generated. |
| S01 | Geometry/friction threshold traversability for declared Sentinel quadruped baseline | Terrain and slip understanding | PARTIAL. Candidate narrowing: robot-specific terrain traversability; slip dynamics not currently modelled. |
| S02 | Vibration source attribution from gait/contact/anomaly components with injected sensor faults | Balance-loss and recovery prediction | HOLD. These are distinct tasks; select one canonical target before paper title freeze. |
| H01 | Identity-free occupancy state from motion/thermal/door features | Privacy-preserving perception in approved common indoor areas | PARTIAL. Candidate narrowing: identity-free occupancy estimation; privacy-zone constraints remain separate policy conditions. |
| H02 | Multimodal home-hazard evidence state from water/smoke/temperature/electrical/humidity | Human-aware navigation in approved common indoor areas | HOLD. These are distinct tasks; select hazard evidence or human-aware navigation. |
| N01 | Luggage handling-event reconstruction from event-conditioned inertial/contact features | Wheel-terrain interaction for an upright suitcase companion robot | HOLD. These are distinct tasks and likely require different sensing and simulator models. |
| N02 | Thermal-model residual cooling degradation detection and fan-energy analysis | Thermal-model residual cooling degradation and energy-aware control | ALIGNED. |
| V01 | Scenario-level temporal road/water hazard state from distance/speed/water/friction | Temporal road-hazard prediction | PARTIAL. Current generator samples scenario states; continuous temporal trajectories are not yet implemented. |
| V02 | Asynchronous normalized multimodal risk evidence with freshness/quality/disagreement gates | ECHO-Safe decision intelligence | PARTIAL/HOLD. Define the ECHO-Safe acronym and map it to the implemented target, or revise generator to match approved scope. |
| M01 | Rider-view flood hazard from scalar depth/current/visibility/edge evidence | Flood-depth and hazard perception | PARTIAL. Flood-depth task aligns broadly, but current generator is not image-based. |
| M02 | Two-wheel yaw-residual anomaly detection under IMU/wheel/fraction faults | Hybrid action-conditioned prediction | HOLD. These are distinct tasks; select one canonical research question. |

## Release rule

A HOLD topic cannot be declared Q1 submission-ready. Before freezing the title, record: (1) Founder-approved title and scope, (2) target variable, (3) input signals, (4) deterministic GT source, (5) UNKNOWN rules, (6) implemented generator path, (7) evaluation metrics and (8) registry commit. Changes to generator, tests and registry must be reviewed together.

## Recommended fast-track sequence

- Keep C02, N02 as closest aligned topics for methods expansion.
- Resolve C01, S01, H01, V01, M01 wording with explicit boundaries.
- Obtain a Founder decision on S02, H02, N01, V02 and M02 before major model-specific experiments.
- Do not create duplicate model-training jobs for the 60 cross-product transfer-screen cells.
