# Section 1 — Procedural Multimodal Synthetic Generator v2

**Implementation status: source committed to the research branch. Runtime execution and tests are NOT YET VERIFIED.**

## Output contract

For each canonical Section 1 topic (C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01, M02), the standard-library generator writes:

- One procedural still image per scenario in PPM P6 format.
- An ordered sequence of PPM frames per scenario as a synthetic video representation. This is a frame sequence, not an MP4 codec/container.
- A CSV time series with topic-specific illustrative sensor channels.
- `model_index.jsonl` containing model-facing paths and deterministic ground-truth labels, without latent state.
- `latent_audit.jsonl` containing the source scenario state, seed, label, and generator version. Keep this separate from model inputs.
- A portfolio manifest with counts, channel names, label counts, format declarations, and SHA-256 digests.

## Topic coverage

| Topic | Procedural scene / video | Signals represented |
|---|---|---|
| C01 | Four visible coconut-appearance groups; lighting, scale, position and occlusion variation | RGB reflectance proxies, texture |
| C02 | Multi-object orchard-like scene and moving camera/viewpoint proxy | Camera yaw, depth, visibility, occlusion |
| S01 | Terrain profile and robot marker across slope/roughness variation | IMU, gyro, slope, contact force, vibration |
| S02 | Robot motion scene with fault-state scenario | Roll/pitch-related motion proxies, vibration, contact, torque |
| H01 | Indoor room/person-presence scene | Range, occupancy proxy, temperature, sensor health |
| H02 | Indoor obstacle and sensor-fault scenarios | Humidity, temperature, leak proxy, power, sensor health |
| N01 | Handling/motion scenario with impact event | Acceleration, gyro, handle force, wheel speed, impact |
| N02 | Thermal/load/cooling scenarios | Ambient/device temperature, power, fan RPM, cooling efficiency |
| V01 | Road/water/obstacle scene | Vehicle speed, range, water depth, rain, yaw |
| V02 | Road scene with asynchronous arrival and sensor fault | Camera/radar confidence, arrival skew, health, evidence conflict |
| M01 | Rider-view waterline scene | Water depth, camera/IMU pitch, ultrasonic depth |
| M02 | Two-wheel dynamics scenario | Speed, yaw rate, lean, lateral acceleration, vibration |

## Run locally (Python standard library only)

```bash
python research_tools/generate_section1_multimodal_v2.py --scenarios 20 --frames 12 --samples-per-frame 10 --seed 89
python -m unittest research_tools.test_generate_section1_multimodal_v2 -v
```

The default output directory is `build/section1/multimodal_v2`. Scale scenario/frame counts only after checking available local disk space.

## Scientific and evidence limitations

- Procedural PPM scenes are simple geometric illustrations, not photorealistic orchard, indoor, road, or rider-view imagery.
- Frame sequences are not encoded MP4 videos.
- Signal channels are analytical illustrative proxies, not calibrated sensor outputs.
- Some labels are scenario-level classifications; this version does not yet provide dense per-pixel masks, calibrated depth maps, camera intrinsics/extrinsics, 3D point clouds, physically integrated dynamics, or validated sensor synchronization.
- Sensor faults and noise are simplified scenario controls; fault models require topic-specific specification and verification.
- Latent states are kept in a separate audit file. Do not merge them into model-facing features. Audit any derived feature for target leakage.
- No human annotations, manual label corrections, third-party datasets, personal data, or AI pseudo-labels are used.

This is an implementation prototype, not evidence of model training, scientific validity, physical validation, novelty, or Q1 readiness. Tests are authored but must be executed before marking TESTED.
