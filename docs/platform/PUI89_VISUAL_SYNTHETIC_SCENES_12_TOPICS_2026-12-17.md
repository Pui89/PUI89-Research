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
| H01/H02 | Anonymous person/sensitive region; indoor robot/person/obstacle/route |
| N01/N02 | NOMAD chassis/wheels, terrain and mobility obstacles |
| V01/V02 | Road/ego vehicle/hazard, sensor evidence objects |
| M01/M02 | Scooter, flood-water band, road/friction surface |

## Run

    py -m pytest -q tests/test_visual_scenes.py
    py -m pui89_core.visual_cli generate-all --count 20 --seed 89 --out artifacts/visual_synthetic

Each sample contains four aligned files and a manifest entry with SHA-256 and byte size. The manifest is per-topic and training authorization remains false.

## Important limitations

These are 96×72 schematic orthographic/top-down fixtures, not photorealistic camera images. Depth values are declared layer depths, not calibrated depth-camera output. No ROS bag, LiDAR point cloud, IMU waveform, physically validated dynamics, real sensor noise model or real-world validation is included. This stage is useful for pipeline wiring, mask/depth alignment, reproducibility and software tests only. It is not evidence of model accuracy or product safety.

## H02 correction

The topic-specific H02 structured target is aligned to **Human-Aware Indoor Navigation and Safe-Hold**: robot pose, route clearance, nearest person/obstacle, sensor age, track conflict and collision state. The rule is a synthetic test oracle only, never a real robot safety authorization.
