# PUI89 Cybersecurity Coverage Matrix — 6 Products × 12 Topics

**Date:** 2026-12-20 · **Status:** DOCUMENTED requirements only. Implementation, testing and validation are not implied.

## Portfolio-wide mandatory controls
Every topic must document assets/trust boundaries, data provenance and rights, privacy, threat model, identity and least-privilege access, integrity of data/code/models/configuration, dependency/SBOM review, privacy-safe logs, safe failure/recovery, reproducible security tests and residual risk. Synthetic experiments do not establish real-world security validation. No human annotation, manual label correction or AI pseudo-labels are introduced by this policy.

## Canonical topic coverage

| ID | Product / canonical topic | Topic-specific cybersecurity requirements |
|---|---|---|
| C01 | Coconut Harvest AI — Automatic Coconut Appearance-Group Classification under Visual Variations | Verify image provenance and commercial AI-training rights; strip unnecessary EXIF/location metadata; defend image ingestion against malformed files and resource exhaustion; protect dataset manifests/model hashes; preserve UNKNOWN. |
| C02 | Coconut Harvest AI — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Validate camera calibration, coordinate frames and geometry metadata; reject malformed depth/point-cloud inputs; protect calibration/reconstruction artifacts; bound memory/compute; localization cannot authorize machine motion. |
| S01 | Sentinel — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Authenticate robot/sensor identity and command sources; validate timestamps and replay; isolate perception from locomotion; independent motion limits and local emergency stop; fail safe on uncertainty/link loss. |
| S02 | Sentinel — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Protect IMU/actuator telemetry and calibration; detect spoofed/missing/replayed measurements; secure firmware and diagnostics; anomaly outputs remain advisory; preserve safe-stop behavior. |
| H01 | AI HOME — Identity-Free Occupancy Estimation | Minimize data and avoid identity inference; local processing where feasible; protect occupancy timelines; secure camera/sensor pairing; household roles and retention/deletion; occupancy is not identity evidence. |
| H02 | AI HOME — Sensor-Fault-Aware Home Hazard Detection and Evidence Assessment | Authenticate sensor sources; validate freshness/calibration/consistency; protect alerts from spoofing/suppression; preserve uncertainty/fault state; no AI/cloud-only life-safety dependency. |
| N01 | AI NOMAD — Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Minimize travel/location metadata; secure pairing and sensor identity; freshness-check event streams; protect event logs; event classification cannot authorize unlocking/movement. |
| N02 | AI NOMAD — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | Protect thermal readings/calibration/controller configuration; authenticate firmware/updates; bound fan/thermal commands; retain independent battery/thermal protection; model residuals cannot override hardware limits. |
| V01 | AI Global SUV — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Protect camera/depth/map inputs and model assets; isolate infotainment/telematics from vehicle control; reject stale/spoofed data; perception is advisory absent independent safety validation; no cloud-to-actuator path. |
| V02 | AI Global SUV — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Secure synchronization, sensor identity and fusion config; detect replay/delay/spoofing/dropout; make abstention explicit; isolate from steering/braking/throttle; independently enforce vehicle safety constraints. |
| M01 | AI Step-Through Scooter — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Protect rider-view streams and calibration; validate depth reference/input freshness; minimize location data; warnings remain advisory; no override of rider control or vehicle safety limits. |
| M02 | AI Step-Through Scooter — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Protect IMU/wheel-speed inputs and calibration; detect spoofed/failed sensors; secure diagnostics/firmware; retain independent braking/propulsion safeguards; AI score cannot command unsafe actuation. |

## Common threat/test catalogue
Unauthorized access and privilege escalation; malformed/oversized/corrupt/stale/replayed/spoofed inputs; data/model/configuration tampering; dependency/supply-chain compromise; credential/key/privacy leakage; denial of service/resource exhaustion; network loss/interrupted update; sensor failure/clock drift/calibration corruption; safety-interlock bypass and recovery failure.

## Evidence states
- **DOCUMENTED:** threat, control, owner and acceptance test are specified.
- **IMPLEMENTED:** linked code/configuration/design artifact exists.
- **TESTED:** test executed with version, environment, procedure, output and limitations.
- **VALIDATED:** independent or representative system-level evidence supports the claim.
- **NOT YET VERIFIED / UNKNOWN:** evidence absent or insufficient; never infer PASS.

## Research release gate
Check canonical scope, lawful data/model rights, privacy, threat model, dependency/SBOM, reproducible malformed-input/fault tests, leakage/integrity checks, safe abstention/failure, limitations and residual risks. Proposed controls may be described as proposed, not as implemented or validated.
