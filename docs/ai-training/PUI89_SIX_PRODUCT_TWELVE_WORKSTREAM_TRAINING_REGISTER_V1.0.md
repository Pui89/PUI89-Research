# PUI89 Six-Product / Canonical 12-Topic Training Register

**Naming authority:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`

| Product | Canonical topic | Training task | Synthetic route | Real dataset rights | Training | Evaluation |
|---|---|---|---|---|---|---|
| Coconut Harvest AI | C01 — Automatic Coconut Appearance-Group Classification under Visual Variations | appearance_group | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| Coconut Harvest AI | C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | coconut_3d_pose | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| PUI89 Sentinel | S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | robot_conditioned_traversability | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| PUI89 Sentinel | S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | vibration_source | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| AI HOME | H01 — Privacy-Preserving Identity-Free Occupancy Estimation | identity_free_occupancy | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| AI HOME | H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | home_hazard_evidence | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| AI NOMAD | N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data | handling_event | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| AI NOMAD | N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | thermal_fault_and_control | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| PUI89 AI Global SUV | V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | road_water_hazard | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| PUI89 AI Global SUV | V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | asynchronous_vehicle_risk | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| AI Step-Through Scooter | M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | rider_view_water_depth | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |
| AI Step-Through Scooter | M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | two_wheel_stability | Proposed; not yet run | HOLD / no file-level approval | NOT STARTED | NOT STARTED |

## Ground-truth and annotation controls

- No human annotation, manual correction or AI pseudo-labels.
- Automatic ground truth only from synthetic geometry, simulator state, physics, sensor measurements, deterministic rules or metadata.
- Unsupported states are UNKNOWN; AI predictions are not labels.
- Preserve synthetic, simulated, bench and physical evaluation as distinct evidence classes.

## Execution evidence

- Synthetic generator implementation, training harness and tests must be verified per topic before marking IMPLEMENTED or TESTED.
- Real-data ingestion/training/evaluation: NOT STARTED unless separately evidenced.
- Rights approval, SHA-256, provenance and privacy checks are required before any real-data training.
- A synthetic smoke test is not model training, real-world testing, independent validation or product validation.
