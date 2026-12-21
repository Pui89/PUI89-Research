# PUI89 — Full-Spectrum and Camera-Free Research Architecture

**Date:** 21 December 2026  
**Status:** DOCUMENTED / PROPOSED — architecture clarification for Founder review; not a canonical topic reassignment, sensor procurement approval, implementation, experiment, or validation.  
**Applies to:** PUI89 research streams and the six-product / twelve-topic research portfolio.

## 1. Architecture decision

PUI89 distinguishes the two research streams by their **research identity and camera-input policy**, not by exclusive ownership of every sensor type.

- **Full-Spectrum Multimodal Vision & Physical Intelligence Research:** may use cameras and any relevant visual or non-visual sensor signals. Camera input is allowed and may be central, but is not mandatory for every topic.
- **Camera-Free Physical & Material Intelligence Research:** studies perception and inference without camera image/video input. It may use one or many non-camera physical signals, including signals that are also used by Full-Spectrum Research.

**Signal overlap is allowed.** No sensor family is reserved exclusively for one stream. The distinction is whether camera-derived image/video is part of the Camera-Free Research model input and what scientific question the experiment answers.

## 2. Full-Spectrum Research — Full-spectrum signal envelope

Full-Spectrum Research may combine any task-relevant modalities, including but not limited to:

| Signal family | Examples |
|---|---|
| Camera / visual | RGB image, RGB video, grayscale, stereo, optical flow |
| Image-derived geometry | Monocular/stereo depth, visual odometry, visual point cloud, image-based 3D reconstruction |
| Active ranging / spatial | LiDAR, direct depth sensors, ToF, structured light, point clouds |
| Thermal / infrared | Thermal images, IR imaging |
| Radar / radio | FMCW, mmWave, UWB, RF, Wi-Fi CSI, RFID, BLE channel measurements |
| Inertial / motion | IMU, accelerometer, gyroscope, magnetometer, vibration, odometry |
| Acoustic | Microphone/audio, ultrasonic, acoustic emission |
| Physical / material | Magnetic, inductive, capacitive, electrical impedance, microwave, terahertz, GPR |
| Environmental / process | Temperature, humidity, pressure, force, strain, current, voltage, power, flow, water level |
| Position / navigation | GNSS/GPS, UWB positioning, wheel/joint encoders |

Full-Spectrum Research may be camera-led, sensor-led, or genuinely multimodal. Each topic must declare its primary signal(s), auxiliary signals, synchronization/calibration requirements, and ablation plan. Do not add a modality merely because it is available; justify it against the research question and measurable benefit.

## 3. Camera-Free Research — Camera-free signal envelope

Camera-Free Research uses non-camera physical measurements as model inputs. Candidate signal families include:

- RF and wireless channel measurements: RF, Wi-Fi CSI, UWB, RFID, BLE channel sounding.
- Radar and ranging: FMCW, mmWave, radar range/Doppler/point measurements, non-imaging ranging.
- Acoustic: audio waveform, ultrasonic, acoustic emission and vibration-acoustic measurements.
- Magnetic and electromagnetic: magnetometer, magnetic field, inductive/eddy-current, capacitive, electrical impedance.
- Material/structure probing: microwave, terahertz (THz), GPR and other justified non-camera physical probes.
- Inertial and mechanical: IMU, accelerometer, gyroscope, force, pressure, strain, vibration, encoders.
- Environmental and electrical: temperature, humidity, pressure, current, voltage, power, flow and water-level measurements.
- Position and motion: GNSS/GPS, UWB position, odometry and encoder telemetry.

Camera-Free Research may combine multiple non-camera modalities. It must not use RGB, grayscale, stereo, thermal-camera frames, camera video, optical flow, or image-derived depth as model input. If a study uses camera data as a model input, it belongs to Full-Spectrum Research or must be explicitly re-scoped and approved.

## 4. Shared modalities and source-of-signal rules

A modality can appear in both research streams where scientifically justified. Examples:

| Modality | Full-Spectrum Research use | Camera-Free Research use |
|---|---|---|
| LiDAR | Fuse range/geometry with camera perception | Camera-free geometry or physical-scene inference |
| IMU / vibration | Support visual-motion or multimodal state estimation | Infer motion, events, or anomalies without camera input |
| Radar / mmWave | Add range/motion evidence to camera-led perception | Camera-free occupancy, motion, or material/scene inference |
| UWB / RF / Wi-Fi CSI | Auxiliary context or sensor-fusion ablation | Primary non-camera sensing and inference |
| Acoustic / ultrasonic | Auxiliary event or condition signal | Camera-free event/material/scene sensing |
| Temperature / humidity / electrical | Contextual or fault evidence | Primary physical-state/material evidence |

Always record the physical source and processing lineage. Examples:
- Visual depth from stereo/RGB is camera-derived.
- LiDAR depth/range is directly measured by LiDAR.
- Thermal-camera frames are images; thermistor/RTD temperature is a scalar physical measurement.
- Radar point clouds are radar-derived measurements, not camera point clouds.
- ROS Bag is a container/log format, not a sensor modality.
- Timestamp, calibration, coordinate transforms and uncertainty are metadata/measurement-system properties, not standalone signal families.

## 5. Required per-topic modality contract

Every topic dossier and experiment configuration must specify:

1. **Research stream** and the reason for assignment.
2. **Research question / estimand** — what is inferred, predicted or reconstructed.
3. **Primary signals** — minimum required inputs.
4. **Auxiliary signals** — optional inputs and their expected contribution.
5. **Camera policy** — camera input allowed (Full-Spectrum Research) or prohibited as model input (Camera-Free Research).
6. **Signal provenance** — sensor type, raw measurement, units, sampling rate, field of view/range, coordinate frame and calibration.
7. **Synchronization** — timestamp source, alignment tolerance, missing-data and latency policy.
8. **Automatic ground truth** — deterministic simulator state, geometry, physics, direct independent measurement or traceable metadata; never AI predictions or pseudo-labels.
9. **Ablations** — primary-only, auxiliary-only where meaningful, fused, sensor dropout, noise/drift and modality-conflict tests.
10. **Evidence boundary** — synthetic proxy, real recorded data, calibrated physical measurement, hardware test or independent validation; never conflate these stages.

## 6. Research differentiation when signals overlap

Shared signals do not make two studies duplicates by themselves. To remain distinct, each study must demonstrate a defensible difference in:
- research question and target estimand;
- camera-input policy and modality role;
- physical forward model / signal-generation mechanism;
- automatic ground-truth source;
- method or theoretical contribution;
- baselines, ablations and evaluation metrics;
- operating conditions, failure modes and intended application.

If these elements are materially the same, consolidate or redesign the studies rather than claiming novelty from a different stream label.

## 7. Relationship to the canonical 12 topics

This document does **not** change the canonical IDs, titles, product ownership, scope, ground-truth definitions or boundaries in `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`. It also does not automatically reassign C01–M02 between research streams. The current 12-topic registry remains authoritative until a separate, Founder-approved change-control update is made.

Existing Full-Spectrum Research multimodal coverage and sensor-intake artifacts remain valid as topic-specific designs subject to their own scope, rights and evidence gates. A Camera-Free Research portfolio, if maintained separately, must have its own approved topic registry and camera-free input contracts.

## 8. Evidence and governance constraints

- Synthetic signal proxies are not physical sensor validation.
- A listed sensor is a candidate modality, not evidence of hardware availability, purchase, integration or calibration.
- Verify asset-level rights, provenance, privacy and PUI89 technology-origin/control restrictions before acquisition or use.
- No human annotation, manual label correction or AI pseudo-labels. Use deterministic/physics-based automatic GT and UNKNOWN when evidence is insufficient.
- Keep sensor ablations, calibration, noise, drift, dropout, synchronization, uncertainty and failure cases in the experiment record.
- No training, testing, validation or publication-readiness claim follows from this architecture document.

## Decision summary

**Full-Spectrum Research = full spectrum, camera included and all relevant sensor modalities allowed.**  
**Camera-Free Research = camera-free model inputs, with all relevant non-camera physical modalities allowed.**  
**Signals may overlap across research streams; research identity, input policy, scientific question and evidence must remain distinct.**
