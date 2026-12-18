> **H01 SCOPE UPDATE (19 December 2026):** This is a historical planning artifact. Any H01 occupancy/identity-free/privacy description in the body is superseded and is not the active research scope. The current H01 is `Adaptive Household Activity and Appliance-State Estimation`; use the Canonical 11-Topic Registry and the H01 scope-change record. Historical H01 text here must not be used as the current experiment or ground-truth contract.

> **CANONICAL SCOPE NOTICE — 19 December 2026:** This artifact originated under an earlier 12-topic portfolio. The active portfolio is now **11 research topics across six products**. **N02 is RETIRED with no replacement**; AI NOMAD has N01 only. Shared AI Core is infrastructure, not a research topic. Follow [PUI89 Canonical 11-Topic Registry](../q1-publication/PUI89_CANONICAL_11_TOPIC_REGISTRY_20261218.md) for all current IDs, titles, product mappings and scope boundaries. This notice does not establish implementation, testing, novelty clearance or validation.

---

# PUI89 Schematic Visual Synthetic Scenes — 12 Topics

**Status:** SOURCE IMPLEMENTED; TESTS AUTHORED, NOT YET EXECUTED  
**Dependencies:** Python standard library only  
**Output:** RGB PPM, 16-bit depth PGM, 8-bit semantic-mask PGM, geometry JSON, SHA-256 manifest

## Scope

This layer converts each topic's deterministic scenario record into a small aligned schematic image scene. It supports all 12 topic IDs. The scene is generated from deterministic seed + sample index, and the same geometry drives RGB, depth, semantic mask and geometry metadata.

| Topics | Schematic content |
|---|---|
| C01/C02 | Coconut appearance/target and projected target center |
| S01/S02 | Terrain/rocks and quadruped body/foot contacts |
| H01/H02 | Anonymous occupancy/sensitive region; home water, smoke, temperature, electrical and humidity hazard evidence |
| N01/N02 | Smart-suitcase handling/contact/inertial evidence; privacy-preserving travel free-space and dynamic obstacles |
| V01/V02 | Road/ego vehicle/hazard, sensor evidence objects |
| M01/M02 | Scooter, flood-water band, road/friction surface |

## Run

    py -m pytest -q tests/test_visual_scenes.py
    py -m pui89_core.visual_cli generate-all --count 20 --seed 89 --out artifacts/visual_synthetic

Each sample contains four aligned files and a manifest entry with SHA-256 and byte size. The manifest is per-topic and training authorization remains false.

## Important limitations

These are 96×72 schematic orthographic/top-down fixtures, not photorealistic camera images. Depth values are declared layer depths, not calibrated depth-camera output. No ROS bag, LiDAR point cloud, IMU waveform, physically validated dynamics, real sensor noise model or real-world validation is included. This stage is useful for pipeline wiring, mask/depth alignment, reproducibility and software tests only. It is not evidence of model accuracy or product safety.

## Canonical scope alignment

- **H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment:** simulator physical hazard states, sensor responses, injected faults, freshness and cross-sensor evidence sufficiency. Unsupported or contradictory evidence is UNKNOWN.
- **N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data:** rigid-body simulator event state, contact impulses, time-aligned IMU measurements, payload and orientation. Impact exposure is not proof of physical damage.
- **N02 — Privacy-Preserving Context-Aware Travel Environment Perception:** simulator free-space geometry, dynamic-obstacle position/velocity, camera pose and occlusion. No identity persistence, face recognition or re-identification.

The canonical definitions are maintained in the PUI89 Canonical 12-Topic Registry. These schematic scenes remain software fixtures only; they are not calibrated sensor data, a physical simulator or real-world safety evidence.
