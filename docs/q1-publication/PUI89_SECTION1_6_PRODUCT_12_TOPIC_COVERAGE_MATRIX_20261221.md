# PUI89 Section 1 — Six-Product / Twelve-Topic Coverage Matrix

**Branch:** `research/section1-signal-intake-impact-review-20261221`  
**Status:** IMPLEMENTED in code as a deterministic synthetic-proxy intake harness; execution and regression tests NOT YET VERIFIED.  
**Canonical authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`

## Portfolio coverage invariant

- Six products are represented.
- Twelve canonical research topics are represented.
- The display matrix has 6 × 12 = **72 cells**.
- The canonical registry assigns each topic to exactly one owning product: **12 topic-to-owner assignments**.
- The 60 non-owner cells are marked NOT ASSIGNED; they are not extra research workstreams.
- Each product owns exactly two topics. Shared AI Core is infrastructure, not a seventh product.

## Explicit 6 × 12 ownership grid

| Product | C01 | C02 | S01 | S02 | H01 | H02 | N01 | N02 | V01 | V02 | M01 | M02 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Coconut Harvest AI | OWNER | OWNER | — | — | — | — | — | — | — | — | — | — |
| PUI89 Sentinel | — | — | OWNER | OWNER | — | — | — | — | — | — | — | — |
| AI HOME | — | — | — | — | OWNER | OWNER | — | — | — | — | — | — |
| AI NOMAD | — | — | — | — | — | — | OWNER | OWNER | — | — | — | — |
| PUI89 AI Global SUV | — | — | — | — | — | — | — | — | OWNER | OWNER | — | — |
| AI Step-Through Scooter | — | — | — | — | — | — | — | — | — | — | OWNER | OWNER |

**OWNER** = canonical topic assignment. **—** = not assigned to that product. Every topic has one owner; every product owns two topics.

## Complete topic inventory

| Product | Topic | Canonical research focus | Existing Section 1 baseline signal families | New candidate intake | Synthetic GT status |
|---|---|---|---|---|---|
| Coconut Harvest AI | C01 | External coconut appearance-group classification | RGB mean, surface hue, reflectance | Baseline-only; no unrelated RF sensor added | Deterministic appearance parameters / four observable groups |
| Coconut Harvest AI | C02 | Occlusion-aware 3D localization and geometric reconstruction | Stereo/RGB-D geometry, disparity | FMCW/mmWave radar and UWB range comparators | Known target geometry/range and visibility |
| PUI89 Sentinel | S01 | Robot-conditioned terrain traversability | IMU, foot contact, terrain slope/geometry | FMCW/mmWave radar range comparator; not a traversability label by itself | Terrain slope, roughness, support margin, traversability rule, obstacle state |
| PUI89 Sentinel | S02 | Separate terrain-induced vibration from robot anomalies | IMU, chassis dynamics, motor current | Inductive/eddy-current conditional component-state comparator | Terrain excitation and injected robot/component anomaly state |
| AI HOME | H01 | Privacy-preserving identity-free occupancy | PIR, thermal-presence proxy, door contact | Wi-Fi CSI, UWB, BLE channel sounding, radar comparators | Anonymous occupancy/zone and independent anchor-range state |
| AI HOME | H02 | Fault-aware multimodal home hazard evidence | Water leak, smoke, temperature, current, humidity | Capacitive and microwave-dielectric water/moisture proxies | Home hazard class/presence, water event and injected sensor fault |
| AI NOMAD | N01 | Luggage handling-event reconstruction | IMU, angular speed, contact impulse | UWB range/trajectory-support comparator only; RFID/NFC deferred | Rigid-body handling event, luggage zone/range and impact impulse |
| AI NOMAD | N02 | Thermal-model residual cooling-degradation detection and energy-aware control | Temperature, fan RPM/power, battery state | Baseline-only; no unrelated spectroscopy added | Injected cooling fault, thermal residual, fan/workload/ambient state |
| PUI89 AI Global SUV | V01 | Vehicle-centric road and water-hazard perception | Camera range, radar range, wheel speed, water depth | FMCW/mmWave radar comparator | Obstacle and water-surface/road-plane geometry |
| PUI89 AI Global SUV | V02 | Asynchronous multimodal risk with fault-aware abstention | Camera/radar risk, IMU yaw, wheel speed, timestamp age | FMCW/mmWave radar comparator; UWB not active without a distinct risk estimand | Hazard range/time and injected sensor-fault state |
| AI Step-Through Scooter | M01 | Rider-view floodwater depth and two-wheel mobility hazard | Water depth/current, visibility, edge clearance | FMCW/mmWave radar water-surface range comparator | Water-surface range, road-plane range and water depth |
| AI Step-Through Scooter | M02 | Physics-guided two-wheel stability anomaly detection | IMU yaw, wheel speed, steering, friction estimate | Baseline-only; inductive sensing not justified by stability estimand | Injected stability anomaly, stability margin, steering and sensor-fault state |

## Candidate technology disposition

| Technology | Active topics in this batch | Deferred / boundary |
|---|---|---|
| FMCW/mmWave radar | C02, S01, H01, V01, V02, M01 | Procedural range proxies only; no chirp/waveform/point-cloud or propagation simulation |
| UWB | C02, H01, N01 | N01 is trajectory support only; not handling-event GT |
| Wi-Fi CSI | H01 | Feature proxies only; not channel impulse/CSI waveform simulation |
| BLE channel sounding | H01 | Comparator only; no calibrated phase-ranging model |
| Capacitive | H02 | Water/leak response proxy only |
| Microwave dielectric | H02 | Permittivity/loss proxies only; no material calibration |
| Inductive / eddy-current | S02 | Conditional component-state proxy; not physical eddy-current simulation |
| RFID/NFC | None | Deferred; tagged-item presence does not directly answer N01 handling-event reconstruction |
| THz | None | Deferred specialist research |
| GPR | None | Deferred specialist research; subsurface mapping is not surface traversability |

## Execution and audit

The software creates topic-specific records in parallel (default 12 workers), with deterministic per-topic seeds. Every topic receives its existing baseline channel set, including C01, N02 and M02. Candidate sensors are added only where the current topic estimand justifies a comparison.

The audit checks:
1. Exact six-product and twelve-topic sets.
2. Exactly two canonical topics per product and the full 6 × 12 matrix.
3. Twelve canonical topic-to-owner assignments, not 72 invented research pairings.
4. Every topic's baseline channel schema and candidate modality schema.
5. Complete topic-specific ground-truth fields sourced from deterministic scenario state.
6. No human annotation, manual correction, AI pseudo-labels or training authorization.
7. Explicit baseline and candidate dropout flags without erasing ground truth.

**Evidence boundary:** All generated sensor values are procedural synthetic proxies. They do not establish physical sensor fidelity, accuracy, calibration, novelty, safety, product readiness or hardware adoption. Regression tests and CLI execution remain NOT YET VERIFIED until run in a Python environment.
