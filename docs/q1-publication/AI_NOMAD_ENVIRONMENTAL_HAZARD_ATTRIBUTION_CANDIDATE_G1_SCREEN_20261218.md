# AI NOMAD — Environmental Hazard Attribution Candidate: Preliminary G1 Screen

**Date:** 18 December 2026  
**Artifact status:** DOCUMENTED — preliminary candidate screen only  
**Candidate title:** Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage  
**Portfolio status:** NOT CANONICAL; NOT ASSIGNED AN ACTIVE TOPIC ID; NOT APPROVED AS N02  
**Gate:** G1 = HOLD — claim-level and systematic review incomplete  
**Implementation state:** Documentation only. No code, dataset, model, training, test or validation has been implemented.

## 1. Purpose and scope

Record an initial prior-art screen for a possible future AI NOMAD research direction. This document is deliberately separate from the canonical topic registry. The current canonical registry states that AI NOMAD has one active topic, N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data — and that the former second NOMAD topic is retired and not replaced. This candidate must not be presented as a replacement or as an active topic unless the registry is formally changed through the project's change-control process.

Candidate question: In a moving luggage environment, can a system distinguish a genuine environmental hazard signal from motion-induced measurement disturbance, changing ambient conditions, and sensor faults, while conserving energy and abstaining when evidence is insufficient?

Potential scope elements for screening:
- Time-aligned IMU/motion state with external environmental measurements (e.g., temperature, pressure, VOC/air-quality channels where a specific sensor model is defensible).
- Explicit separation of environmental event, motion-related disturbance, sensor fault, and insufficient evidence.
- Physics/deterministic synthetic ground truth from known scene conditions, motion trajectories, sensor response models and injected faults.
- Adaptive sensing evaluated against a fixed-rate baseline under a declared energy budget.
- UNKNOWN output for unobservable, contradictory, out-of-range or unsupported conditions.

This candidate does not imply that every listed sensor is selected, that all hazards can be detected, or that an alert certifies safety.

## 2. Initial prior-art screen

| Prior work | Overlap with candidate | Consequence |
|---|---|---|
| CN110367665B, *Intelligent luggage case with environment sensing function* | Smart luggage measures air pressure, temperature, humidity, VOC, noise and PM2.5; threshold alerts and Bluetooth reporting. | Environmental sensing and threshold alerts in luggage are already disclosed. Do not claim these as novel. |
| JP2024103297A, *Package and transportation method thereof* | Luggage/container sensors record environmental information with time and/or position; listed measurements include temperature, pressure, vibration, motion, gas and others. | Time/position-associated environmental monitoring in luggage is already disclosed. |
| EP2830027A1 / US20150029026A1, *Methods and devices for supervising baggage items* | Baggage monitoring uses acceleration, position, vibration, air pressure, humidity and temperature sensors; movement/tilt/jolt can trigger status changes. | Generic motion sensing and multimodal baggage monitoring are already disclosed. |
| US20170109987A1, *Monitoring for safety in moving environments* | Environmental-factor monitoring in an enclosed environment capable of motion, including temperature-based alerts. | Moving-environment hazard monitoring is already disclosed in a broader setting. |
| Gas classification in motion (Sensors and Actuators B: Chemical, 2017) | Directly studies gas classification by a sensor carried on a moving platform; reports motion-speed-dependent transient response and classification degradation. | This is a very close collision with the broad gas-sensor motion-compensation premise. A candidate must go beyond classifying gas while moving and establish a distinct luggage-specific causal attribution/evidence decision contribution. |\n| Multi-sensor fusion for real-time multi-object tracking (Processes, 2023) | Includes movement compensation, sensor failure tolerance and sensor malfunction concepts in environmental perception. | Generic movement compensation and fault-tolerant fusion are established methods outside luggage. |
| Adaptive compensation of measurement delays in multi-sensor fusion for inertial motion tracking (2026 search result) | Addresses measurement timing and delay compensation in moving inertial sensor fusion. | Time alignment/delay compensation alone is not a defensible novelty claim. |

## 3. Preliminary claim-level collision assessment

| Proposed claim | Preliminary assessment | Decision |
|---|---|---|
| Smart luggage measures temperature/pressure/VOC and sends alerts | Directly overlaps existing smart-luggage patent disclosure. | REJECT as novelty claim |
| Combine environmental sensors with an IMU | Broad multimodal sensor combination is well established; baggage patents already disclose motion and environmental sensing. | REJECT as standalone novelty claim |
| Compensate sensor readings for movement | Movement compensation and inertial/multisensor compensation are established. | HOLD; require exact method and closest-claim comparison |
| Attribute an apparent environmental anomaly among true external event, motion-induced artifact, sensor fault and UNKNOWN | Potentially narrower research question, but no novelty clearance established. | POTENTIAL GAP / HOLD |
| Adapt sensing rate to energy budget while maintaining calibrated hazard evidence and UNKNOWN coverage | Adaptive sensing is established broadly; luggage-specific combination and measurable contribution remain unverified. | POTENTIAL GAP / HOLD |
| Generate deterministic physics-based labels without human annotation or pseudo-labels | Fits PUI89 labeling policy, but synthetic GT alone is not novelty. | Method constraint, not novelty claim |

## 4. Candidate contribution to test — not yet a novelty claim

A defensible contribution, if supported by deeper review and experiments, would need to be narrower than sensor fusion:

**A motion-conditioned environmental evidence-attribution protocol for moving luggage that explicitly separates (a) externally generated environmental change, (b) motion-induced measurement disturbance, (c) sensor fault, and (d) insufficient evidence, and evaluates the resulting decision quality under a fixed energy budget.**

Required evidence:
1. A formal causal/measurement model defining how luggage motion affects each selected sensor channel. Do not assume all environmental sensors are motion-sensitive.
2. Controlled counterfactual pairs: same external environment with different motion; same motion with different external hazard state; sensor fault without hazard; hazard with sensor fault.
3. Deterministic labels from simulator state, known external conditions, sensor-response equations and injected fault schedules. Ambiguous cases are UNKNOWN.
4. Baselines: raw thresholding; environmental-only classifier; IMU-conditioned correction; conventional late/early fusion; fault-aware rule baseline; fixed-rate sensing.
5. Metrics: attribution macro-F1, false hazard attribution, missed supported hazard, sensor-fault recall, UNKNOWN coverage, calibration/risk-coverage, detection delay, energy per decision and performance under held-out motion/environment combinations.
6. Ablations isolating motion compensation, fault attribution, uncertainty/abstention and adaptive sensing.
7. Locked test split by route/trajectory, environment seed, sensor-response parameters and fault schedule. No adjacent-frame leakage.

## 5. Search record and limitations

Initial web search conducted 18 December 2026 using combinations of:
- motion compensation + sensor fusion + environmental hazard detection + moving platform/luggage;
- smart luggage + motion sensor + environmental monitoring + hazard detection;
- motion-aware sensor fault detection + mobile environmental sensing.

This was a targeted web search, not a systematic review. It did not include exhaustive patent-family analysis, claim charts for every family member, Scopus, IEEE Xplore, Web of Science, Derwent, backward/forward citation chaining or full-text eligibility screening. Search snippets/abstracts are triage evidence only.

## 6. Sources surfaced in the initial screen

1. CN110367665B — https://patents.google.com/patent/CN110367665B/en
2. JP2024103297A — https://eureka.patsnap.com/patent/JP2024103297A
3. EP2830027A1 — https://patentimages.storage.googleapis.com/6e/72/7f/75d825b1a4dfdc/EP2830027A1.pdf
4. US20150029026A1 — https://patents.google.com/patent/US20150029026A1/en
5. US20170109987A1 — https://patents.google.com/patent/US20170109987
6. Multi-Sensor Data Fusion for Real-Time Multi-Object Tracking, Processes (2023) — https://www.mdpi.com/2227-9717/11/2/501
7. Adaptive compensation of measurement delays in multi-sensor fusion for inertial motion tracking using moving horizon estimation — https://pure.tudelft.nl/ws/portalfiles/portal/114815636/Adaptive_compensation_of_measurement_delays_in_multi_sensor_fusion_for_inertial_motion_tracking_using_moving_horizon_estimation.pdf

## 7. Gate decision and next actions

**Preliminary result: HIGH COLLISION RISK / HOLD. No Novelty PASS.**

The broad idea collides with existing smart-luggage environmental sensing, baggage motion monitoring, moving-environment safety monitoring and established motion-compensated sensor fusion. The 2017 gas-classification-in-motion study is a particularly close collision with the central premise that motion changes gas-sensor response. A narrower luggage-specific causal evidence-attribution protocol may still be investigable, but the current evidence is insufficient to assert novelty or patentability. The candidate may need to exclude gas classification as its claimed contribution or demonstrate a materially different, falsifiable mechanism.

Next actions, in order:
1. Build claim charts for the independent claims and relevant dependent claims of the closest patent families above; verify family members, priority dates, legal status and prosecution history.
2. Search academic literature for mobile gas/environmental sensing, motion-induced sensor artifacts, inertial compensation, sensor fault attribution and energy-aware sensing.
3. Define the physical sensor channels and identify which are actually affected by motion, vibration, airflow, orientation or temperature gradients.
4. Freeze a falsifiable experiment and synthetic sensor/physics model only after the gap survives deeper G1 review.
5. If and only if G1 supports the exact contribution, submit a separate canonical-registry change proposal. Until then, retain the current 11-topic registry unchanged.

**Evidence boundary:** DOCUMENTED (preliminary search memo) only. Not IMPLEMENTED, TRAINED, TESTED, VALIDATED or rights-approved.
