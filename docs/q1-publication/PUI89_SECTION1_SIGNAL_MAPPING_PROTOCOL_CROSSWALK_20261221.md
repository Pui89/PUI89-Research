# PUI89 Full-Spectrum Signal Mapping / Canonical Protocol Crosswalk

**Date:** 21 December 2026  
**Status:** DOCUMENTED / REVIEWED — design-level crosswalk only. No runtime, sensor, dataset, training, or physical-validation result is claimed.  
**Branch:** `docs/full-spectrum-section1-camera-free-section2-policy-20261221`

## 1. Authority and review method

The canonical topic registry controls topic ID, owner, title, scope, automatic ground truth and prohibited claims. The topic-specific protocol document controls the research question, synthetic-data design, GT construction, baselines, metrics, ablations and boundaries. The Full-Spectrum signal mapping is subordinate: it proposes sensor/input roles and may not silently alter either authority.

Reviewed against:
- `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`
- `PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md` (active v1.1 content)
- `PUI89_SECTION1_CANONICAL_12_TOPIC_SIGNAL_MAPPING_20261221.md`
- `PUI89_SECTION_SIGNAL_ARCHITECTURE_FULL_SPECTRUM_VS_CAMERA_FREE_20261221.md`

Review rule: a protocol that does not name a sensor is not interpreted as forbidding that sensor. A mapped optional sensor is not an approved requirement. Any added modality must preserve the canonical estimand and GT, have a defensible forward/measurement model, and earn inclusion through ablation.

## 2. Twelve-topic crosswalk

| ID | Protocol's core evidence / GT | Mapping disposition | Required guardrail |
|---|---|---|---|
| C01 | Appearance parameters and deterministic appearance-group rules; visual variation | **ALIGNED** — RGB/texture remains primary; stereo/RGB-D only a separately stated robustness comparison | Do not let depth/range change the appearance-only estimand or imply biological maturity/harvest readiness. |
| C02 | Known 3D transforms, mesh geometry, camera calibration and rendered depth | **ALIGNED** — calibrated RGB/stereo and image geometry primary; direct depth/LiDAR/UWB are optional comparators | Report image-derived geometry separately from direct sensor range; fully unobservable targets remain UNKNOWN. |
| S01 | Terrain mesh/height, robot configuration, contact/support and simulator outcomes | **ALIGNED** — geometry/range plus robot/contact state; camera and other sensors optional | Traversability remains robot/gait/envelope-conditioned; no sensor alone creates a universal safe label. |
| S02 | Simulator excitation source, contact forces, joint/motor state and injected fault state | **ALIGNED** — synchronized IMU/vibration/joint/motor/contact telemetry primary | Preserve source attribution between terrain excitation and robot fault; visual context cannot replace dynamics/fault GT. |
| H01 | Anonymous occupancy geometry, agent presence/position, obstacles and sensor state | **ALIGNED WITH INPUT-PRIVACY CLARIFICATION** — PIR/contact/thermal and candidate RF/UWB/radar/range signals are compatible | No identity recognition or persistent cross-session identifiers. Camera imagery is not required; any visual comparator needs separate privacy review and must not become identity input. |
| H02 | Hazard/event state, physical-source parameters, deterministic sensor response and injected faults | **ALIGNED** — water/leak, smoke, temperature, humidity, electrical measurements; capacitive/dielectric/flow/acoustic channels are optional | Keep hazard / no-hazard / insufficient-evidence states distinct. Optional camera evidence is not required by protocol and cannot substitute for calibrated physical references. |
| N01 | Rigid-body pose/motion, contact events/impulses, transforms and deterministic event rules | **ALIGNED** — IMU and contact/force telemetry primary; UWB/encoder/microphone optional support | UWB is trajectory/range support, not event GT. Impact exposure is not damage diagnosis. |
| N02 | Thermal-network nodes, heat inputs, boundary conditions, fan/airflow assumptions and injected cooling faults | **ALIGNED** — node/ambient temperature, fan RPM/current/power, battery/workload; thermal camera only comparator | Preserve N02's independent thermal-model scope; novelty HOLD. No transfer of assumptions to AI NOMAD 2027 product design without separate decision. |
| V01 | Road elevation, water-surface geometry, camera calibration and simulator hazard state | **ALIGNED** — RGB/video and visual geometry primary; LiDAR/radar/direct water-level are optional comparisons | Do not conflate visual depth with direct ranging; no wading capability or safe-crossing claim. |
| V02 | World/vehicle state, true event state, timestamps, calibration and injected faults | **ALIGNED** — timestamped camera/radar/IMU/wheel-speed channels support asynchronous risk estimation | Sensor fusion must model latency, sampling, timestamp uncertainty and fault states; UWB only if tied to a distinct estimand. |
| M01 | Road profile/elevation, water surface, camera pose/calibration and simulated water depth | **ALIGNED** — calibrated rider-view RGB/video and visual geometry primary; ToF/LiDAR/radar/water-level optional comparators | Image alone cannot establish physical depth; independent gauge/reference needed for physical claims. |
| M02 | Vehicle/rider state, wheel/contact state, inputs, physical parameters and deterministic instability/fault rules | **ALIGNED** — IMU, wheel speed, steering and dynamics/contact; other channels optional | Stay within declared dynamics envelope; separate road disturbance from sensor fault; no actuation or riding-safety certification. |

## 3. Portfolio findings

1. **No canonical scope conflict found in the signal mapping.** The twelve mappings preserve the protocol questions and registry boundaries at the documentation level.
2. **The protocol is intentionally more modality-neutral than the mapping.** This is acceptable: the mapping adds candidate input roles, not new mandatory instrumentation.
3. **Primary visual topics remain visual where the canonical protocol depends on camera geometry:** C01, C02, V01 and M01. V02 remains multimodal/asynchronous. Non-camera topics do not need a camera merely because The Full-Spectrum stream permits camera and non-camera inputs.
4. **The Full-Spectrum and Camera-Free research streams may share non-camera signal families.** The Camera-Free stream excludes camera imagery/video from model inputs; the Full-Spectrum stream may use camera and/or non-camera signals. Shared modality names do not establish duplicate research.
5. **Optional sensor intake is not adoption.** Radar, RF/Wi-Fi CSI, UWB, capacitive/dielectric, inductive, acoustic, thermal imaging and other candidates require topic-specific forward models, calibration/provenance, rights where applicable, and ablation. No hardware purchase or BOM change is authorized.
6. **The canonical registry and protocol are not modified by this crosswalk.** Topic IDs, titles, product ownership, GT definitions and boundaries remain unchanged.

## 4. Required implementation contract for each experiment

Before a signal enters a runnable experiment, its record must specify:
- exact raw measurement/field, sensor/source and whether it is direct, image-derived, simulated or proxy-derived;
- units, sample rate, sensor pose/location, coordinate frame, calibration and uncertainty;
- forward/observation model and environmental assumptions;
- synchronization/latency, missingness, dropout, drift and fault injection;
- independent automatic GT source and UNKNOWN conditions;
- primary-only, auxiliary-only where meaningful, fused and modality-dropout ablations;
- metrics tied to the canonical estimand, plus per-condition failure and calibration reporting;
- provenance, rights, privacy and SHA-256 for any real media/data.

Do not use human annotation, manual label correction, pseudo-labels, or AI predictions as ground truth. Synthetic labels, physical measured references and operational labels must remain separate.

## 5. Evidence state

| Item | State |
|---|---|
| Canonical IDs / product owners / scope | Unchanged; source registry remains authoritative |
| Protocol-to-signal documentation crosswalk | DOCUMENTED |
| Signal mapping consistency review | ALIGNED at documentation level |
| Optional candidate sensor approval | NOT APPROVED BY THIS DOCUMENT |
| Forward-model fidelity / calibrated sensor performance | NOT YET VERIFIED |
| Runtime code/tests / synthetic experiments | NOT VERIFIED by this crosswalk |
| Dataset rights / physical tests / training | NOT VERIFIED / NOT AUTHORIZED by this crosswalk |
| Novelty clearance | HOLD; no topic cleared |
| Independent or product physical validation | NOT YET VERIFIED |

**Conclusion:** The Full-Spectrum signal mapping can be retained as a candidate-input layer over the existing canonical protocols. The next technical gate is not to add more signal names; it is to implement and verify topic-specific observation models, automatic-GT invariants, modality ablations and runtime tests without changing canonical scope.
