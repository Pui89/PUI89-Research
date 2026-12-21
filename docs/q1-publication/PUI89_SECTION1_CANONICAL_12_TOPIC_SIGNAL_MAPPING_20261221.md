# PUI89 Section 1 — Canonical 12-Topic Signal Mapping

**Date:** 21 December 2026  
**Status:** DOCUMENTED / PROPOSED — topic-level modality design; no new sensor acquisition, hardware integration, dataset rights approval, execution, training, testing or validation is claimed.  
**Authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Architecture policy:** `PUI89_SECTION_SIGNAL_ARCHITECTURE_FULL_SPECTRUM_VS_CAMERA_FREE_20261221.md`

## 1. Purpose and governing rule

This document maps candidate input signals to the existing twelve canonical topics C01–M02 without changing their IDs, titles, product ownership, research questions, automatic ground truth or explicit boundaries.

**Section 1 is full-spectrum:** cameras are allowed, and every scientifically relevant visual or non-visual sensor family may be considered. A camera is not mandatory for every topic. Each modality must be justified by the topic's estimand and tested through ablation; do not add sensors simply to increase modality count.

**Section 2 is camera-free:** it may use multiple non-camera physical signals, including signals also used in Section 1, but camera images/video and camera-derived features must not be model inputs. Shared sensor families are allowed; research questions and evidence must remain distinct.

The twelve canonical topics below are the existing Section 1 portfolio inventory. This mapping does not create or assign a second set of twelve Section 2 topics.

## 2. Signal mapping — all 12 canonical topics

| Topic / product | Primary signals | Auxiliary / optional signals | Camera role | Signal-to-question rationale |
|---|---|---|---|---|
| **C01 — Coconut Harvest AI** | RGB still images and video; calibrated colour/reflectance; image texture | Stereo or RGB-D only if it supports a separately reported appearance-robustness experiment; illumination reference | **Primary** | Observable external appearance groups under lighting, viewpoint, texture and occlusion variation. Do not infer biological maturity, internal quality, cultivar or harvest readiness. |
| **C02 — Coconut Harvest AI** | Calibrated RGB/stereo images; camera pose; visual depth/disparity; 3D geometry | Direct depth/ToF, LiDAR, point cloud, UWB/range comparator; IMU for camera/platform motion | **Primary** | Visible-target 3D localization and geometric reconstruction under occlusion/multi-view changes. Keep sensor-derived range comparisons distinct from image-derived geometry. |
| **S01 — PUI89 Sentinel** | Terrain geometry/height map; LiDAR or direct depth range; robot configuration; foot-contact/support state | RGB/stereo camera, IMU, joint encoders, force/contact sensors, radar range comparator | **Optional / complementary** | Estimate terrain properties and traversability conditional on declared robot geometry, gait and operating envelope. A sensor reading alone is not a universal safe/unsafe label. |
| **S02 — PUI89 Sentinel** | Synchronized IMU (acceleration/angular rate); chassis vibration; joint/motor telemetry; contact force/impulse | Motor current/voltage, encoder speed/position, microphone/acoustic emission, LiDAR/RGB context for separately evaluated terrain description | **Not required; contextual only** | Separate terrain-induced excitation from robot/system anomalies using dynamics and sensor evidence. Do not let visual labels replace physical excitation/fault ground truth. |
| **H01 — AI HOME** | PIR/motion presence; door/contact state; non-identifying thermal-presence measurement | Wi-Fi CSI/RF, UWB, mmWave/FMCW radar, BLE channel measurements, ultrasonic range; privacy-safe depth/range sensing if justified | **Not required; avoid identity-bearing imagery** | Estimate anonymous occupancy/environmental state without identity recognition or persistent cross-session identifiers. Any camera-based experiment needs explicit privacy review and must not infer identity. |
| **H02 — AI HOME** | Water/leak state; smoke signal; temperature; humidity; electrical current/power | Capacitive moisture, microwave dielectric response, pressure/flow, acoustic leak signal, camera evidence as an optional independent modality | **Optional** | Distinguish supported hazard, supported no-hazard and insufficient evidence under sensor faults and contradictory modalities. Do not replace certified detectors or emergency response. |
| **N01 — AI NOMAD** | IMU acceleration/angular rate; rigid-body motion; contact/impact impulse; timestamped handling telemetry | Force/contact switches, pressure, wheel/encoder data, UWB position/range as trajectory support, microphone for impact-event comparison | **Not required; optional context only** | Reconstruct handling events and quantify impact exposure across payload/orientation changes. Impact exposure is not proof of physical damage. |
| **N02 — AI NOMAD** | Temperature at declared thermal nodes; ambient temperature; fan RPM; fan current/power; battery/workload telemetry | Humidity, pressure/airflow, thermal camera only as a separate measurement comparator, additional calibrated temperature references | **Not required; thermal camera is optional comparator, not necessary input** | Compare measured/simulated thermal response with a declared thermal model to detect cooling degradation and evaluate energy-aware control. Thermal-model residuals and AI predictions are not ground truth. Novelty remains HOLD. |
| **V01 — PUI89 AI Global SUV** | RGB camera/video; calibrated road/water geometry; visual depth | LiDAR, FMCW/mmWave radar, direct water-level/depth sensor, wheel speed, rain/visibility, GNSS/IMU | **Primary** | Vehicle-centric road and water-hazard perception under adverse conditions. Do not claim vehicle wading capability, roadworthiness or safe-crossing depth. |
| **V02 — PUI89 AI Global SUV** | Timestamped camera perception; radar range/Doppler; IMU yaw/acceleration; wheel speed | GNSS/GPS, steering angle, brake/vehicle telemetry, LiDAR, UWB only if a distinct risk estimand is justified | **Allowed; one modality among asynchronous inputs** | Estimate vehicle risk while exposing timestamp uncertainty, sensor contradiction, faults and insufficient evidence. No autonomous steering/braking authority is implied. |
| **M01 — AI Step-Through Scooter** | Calibrated rider-view RGB video; camera pose; road-plane and water-surface geometry; visual depth | Direct depth/ToF, LiDAR, radar water-surface range, water-level sensor, IMU/GNSS for pose and motion | **Primary** | Estimate floodwater depth relative to rider-view road geometry and assess a two-wheel-specific hazard envelope. No dangerous floodwater riding tests or safe-riding guarantee. |
| **M02 — AI Step-Through Scooter** | IMU yaw rate/acceleration; wheel speed; steering angle; vehicle/rider dynamics and contact state | Wheel/joint encoders, force/pressure, suspension travel, motor current, road-friction estimate, camera/radar context for separate disturbance characterization | **Not required; optional context** | Detect two-wheel stability anomalies and distinguish road disturbances from sensor faults within a declared dynamics envelope. No actuator control or riding-safety certification. |

## 3. Signal families available to Section 1

Section 1 may use any of the following when relevant to a topic:

1. **Camera and visual:** RGB, grayscale, video, stereo, optical flow, visual odometry, image-derived depth and visual 3D reconstruction.
2. **Spatial and ranging:** LiDAR, ToF, structured light, direct depth sensors, point clouds, range and radar-derived spatial measurements.
3. **Thermal and infrared:** thermal-camera frames, IR measurements and independent temperature probes (keep image vs scalar measurement provenance explicit).
4. **Radio and radar:** RF, Wi-Fi CSI, UWB, RFID, BLE channel sounding, FMCW and mmWave radar.
5. **Inertial and mechanical:** IMU, accelerometer, gyroscope, magnetometer, vibration, force, pressure, strain, contact, encoders and odometry.
6. **Acoustic:** microphone/audio, ultrasonic and acoustic emission.
7. **Magnetic and electrical:** magnetic field, inductive/eddy-current, capacitive, impedance, current, voltage and power.
8. **Material/structural probes:** microwave, THz and GPR where the research question directly requires them and the forward model is defensible.
9. **Environmental/process:** temperature, humidity, pressure, airflow, flow rate, water level, smoke and other independently measurable physical states.
10. **Position/navigation:** GNSS/GPS, UWB positioning, wheel odometry and joint encoders.

This is a modality envelope, not a requirement to instrument every topic with every signal.

## 4. Modality provenance and naming rules

- **Camera-derived depth** (stereo/disparity/monocular inference) must be labeled visual/image-derived.
- **Direct depth/ToF** must be labeled active depth measurement with sensor identity and calibration.
- **LiDAR point cloud** and **radar point/range data** must retain distinct sensor provenance; do not call either a camera point cloud.
- **Thermal-camera frames** are images. Thermistor/RTD/IR thermometer outputs are physical measurements; do not conflate them.
- **Radar** includes its own waveform/range/Doppler/angle outputs; a radar point cloud is not optical imagery.
- **ROS Bag, CSV, HDF5, Parquet and video containers** are storage/log formats, not signal modalities.
- **Timestamp, calibration, coordinate transforms, synchronization and uncertainty** are metadata or measurement-system properties, not standalone sensor signals.
- Preserve raw signal, preprocessing lineage, units, sample rate, sensor placement, field of view/range, coordinate frame, calibration and missingness/fault flags.

## 5. Per-topic experiment contract

Before a modality is included in an experiment, record:

- Primary vs auxiliary role and the exact research question it supports.
- Sensor/source, raw field, units, sampling rate, calibration and coordinate frame.
- Camera input policy for the experiment (allowed in Section 1; prohibited as model input in Section 2).
- Synchronization tolerance, latency, missing-data and sensor-fault handling.
- Automatic ground truth from deterministic simulator state, geometry, physics, independent calibrated measurement or traceable metadata.
- Baselines and ablations: primary-only, auxiliary-only where meaningful, fused, sensor dropout, noise/drift, timing offset and modality conflict.
- UNKNOWN/abstention conditions and uncertainty reporting.
- Evidence level: synthetic proxy, real recorded signal, calibrated physical measurement, hardware test or independent validation.

No human annotation, manual label correction, pseudo-labels or AI-generated ground truth are permitted. Keep synthetic ground truth separate from physical measured ground truth. A synthetic proxy does not establish sensor fidelity or physical validity.

## 6. Section 1 / Section 2 boundary

| Rule | Section 1 | Section 2 |
|---|---|---|
| Camera image/video as model input | Allowed; may be primary | Prohibited |
| Non-camera physical signals | Allowed | Allowed; core input domain |
| Multiple sensor modalities | Allowed | Allowed |
| LiDAR, radar, IMU, RF, acoustic, thermal measurements | Allowed when justified | Allowed when justified |
| Shared sensor family across sections | Allowed | Allowed |
| Scientific identity | Full-spectrum multimodal perception/inference; topic-specific | Camera-free physical/material perception/inference |
| Distinction requirement | Declare camera and sensor roles, question and evidence | Demonstrate camera-free operation and non-visual signal contribution |

The same signal family may appear in both sections. A shared sensor name does not establish duplicate research; nor does a different section label establish novelty. Compare research question, estimand, signal-generation/forward model, automatic GT, method, baselines, metrics and operating conditions.

## 7. Canonical scope and status lock

- Do not rename, reassign or broaden C01–M02 in this mapping.
- The canonical registry remains the sole authority for IDs, product ownership, title, research scope, automatic GT and explicit boundaries.
- The existing 6-product × 12-topic coverage matrix remains 12 owner assignments, not 72 invented research topics.
- Section 2 does not inherit or automatically duplicate these twelve topics. Any Section 2 topic registry requires a separate proposal and Founder approval.
- Sensor families listed here are candidate inputs, not procurement decisions or proof of hardware availability.
- Rights/provenance/privacy checks remain mandatory for all real data and assets.
- Current novelty and execution gates are unchanged. N02 remains novelty HOLD; all other evidence states remain governed by their canonical records.

**Decision summary:** Section 1 can use cameras plus the full range of relevant sensor signals. Section 2 can use multiple non-camera physical signals and must remain camera-free at model-input level. Signals may overlap; research objectives and evidence must not be conflated.
