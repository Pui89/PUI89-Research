# PUI89 360° Engineering — 12-topic experiment matrix

This is an engineering-quality layer for the existing twelve topics. It adds no research topic, does not silently change canonical scope, and does not make a research model a product safety controller.

| Topic | Existing research task | 360° experiment extension |
|---|---|---|
| C01 | Observable coconut appearance grouping | Test lighting, shadow, glare, blur, lens dirt/water, compression, camera variation and OOD inputs; report class error, calibration, UNKNOWN coverage, p95 latency, memory and energy/inference. Never claim maturity or harvest readiness. |
| C02 | Multi-view geometric localization | Sweep view count, occlusion, pixel noise, camera calibration perturbation, timestamp skew and camera dropout; compare triangulation/robust geometry; report 3D error, reprojection residual, uncertainty, UNKNOWN and energy. Separate known correspondence from end-to-end detection. |
| S01 | Terrain traversability | Sweep slope, roughness, step, clearance, friction and terrain discontinuity; inject depth/LiDAR/IMU faults; report false-safe/false-stop rates, calibration, coverage, latency and energy. No physical mobility claim without robot testing. |
| S02 | Vibration source attribution | Vary gait frequency, contact impulse, terrain response, anomaly amplitude, noise and sampling; inject bias, drift, saturation and dropout; report attribution error, false alarm/miss, detection delay, UNKNOWN and energy. Distinguish from balance-loss prediction. |
| H01 | Identity-free occupancy | Test multiple occupants, pets, visitors, room transitions, occlusion, empty-room disturbances and modality faults; compare each sensor and fusion; report false-presence/absence costs, privacy leakage, UNKNOWN, latency and energy. |
| H02 | Multimodal home hazard evidence | Sweep hazard severity, sensor count, freshness, drift, bias, correlated faults and network outage; compare single-sensor/fusion; report miss/false alarm, detection delay, UNKNOWN, calibration and energy. Three modalities is a provisional study rule, not certified safety. |
| N01 | Luggage handling-event reconstruction | Vary payload, handle, wheel, surface, orientation and temperature; inject clock offset, dropout, bias and saturation; compare fixed-window/event segmentation; report event F1, onset error, false alarms, delay, energy/day and UNKNOWN. Impact exposure is not damage proof. |
| N02 | Thermal RC residual diagnosis | Sweep ambient, workload, thermal capacitance/resistance, fan efficiency, obstruction and sensor faults; compare healthy RC/residual/statistical baselines; report detection delay, false alarm/miss, temperature error, fan energy and sensitivity. Existing thresholds are simulation-only. |
| V01 | Road/water hazard state | Test TTC, water depth, friction, visibility, quality, weather and speed with temporal correlation, clock skew, dropout and held-out routes; report hazard recall, false alerts, depth/TTC error, latency, energy and UNKNOWN. No autonomous-driving claim. |
| V02 | Asynchronous multimodal risk evidence | Sweep clock offset, delay/jitter, packet loss, duplicate/out-of-order/spoofed data, calibration drift and modality removal; compare latest-sample/synchronised/quality-weighted fusion; report calibration, selective risk, false-safe rate, p95/p99 latency and energy. |
| M01 | Rider-view flood hazard | Vary water depth/current, visibility, glare, rain, night, road-edge clearance and reference availability; inject blur/occlusion/faults; report depth error, hazard recall, false-safe rate, UNKNOWN, latency and energy. Scalar features are not image-based depth estimation. |
| M02 | Two-wheel yaw anomaly under sensor faults | Sweep speed, steering, friction, tyre/load and roughness; inject IMU bias, wheel dropout and friction mismatch; compare yaw/residual baselines; report error, fault detection, false alarm/miss, UNKNOWN, delay and energy. Toy yaw equation is not validated dynamics. |

## Shared experimental rules
1. Preserve the canonical question and claim ceiling.
2. Declare conditions, parameter ranges, seeds, configuration and rationale.
3. Include nominal, boundary, degraded, faulted and held-out conditions where relevant.
4. Compare a transparent baseline and use ablations to isolate mechanisms.
5. Report task quality, calibration, selective risk vs coverage, UNKNOWN, fault detection/false alarms/misses, latency, memory and energy where measured.
6. Use repeated independent runs and confidence intervals/effect sizes where appropriate.
7. Keep simulation and physical results separate; record raw output, software/hardware configuration and SHA-256.
8. Record negative and failed tests; do not fabricate performance or efficiency results.
9. No human annotation, manual correction or AI pseudo-labels. Ground truth only from simulator state, geometry, physics, sensor measurements, deterministic rules or metadata; unsupported = UNKNOWN.
10. No product certification or safety claim follows from these experiments alone.

## Performance non-regression requirement
Every topic must declare baseline model/configuration, dataset split, hardware, workload, target metrics and acceptable regression tolerances before optimisation. Compare on the same conditions with repeated runs. Safety/security/privacy requirements are hard constraints. Any regression beyond approved tolerance is HOLD pending root-cause analysis.
