# PUI89 Temporal Synthetic Sequences and Sensor Synchronization

**Status:** source implementation proposed in this PR; tests authored, not executed.  
**Dependencies:** Python standard library only.  
**Scope:** all 12 topics; aligned schematic frames, timestamped sensor-proxy records, synchronization report, ROS 2-style JSONL.

## Outputs
- Per-sample RGB PPM, depth PGM, semantic mask PGM and geometry JSON.
- sensor_sync.csv: reference frame time, modality timestamps, offsets and tolerance result.
- ros2_compatible_topics.jsonl: topic, timestamp seconds/nanoseconds, frame ID, sequence ID and payload.
- lidar_geometry_proxy.jsonl: geometry-derived object-center points, not LiDAR returns.
- ground_truth.jsonl: deterministic scenario records; UNKNOWN remains UNKNOWN.
- manifest.json: SHA-256, byte sizes, policy and limitations.

## Run
    py -m pytest -q tests/test_temporal_sequences.py
    py -m pui89_core.temporal_cli generate-all --count 30 --seed 89 --out artifacts/temporal_synthetic
    py -m pui89_core.temporal_cli generate --topic N01 --count 100 --seed 89

## Time and sequence rules
Each sample has a reference scene timestamp. Camera, depth, geometry-derived LiDAR proxy and idealized IMU proxy clocks receive deterministic offsets. Every offset is reported; records outside tolerance are flagged, never silently corrected. Sequence IDs change every ten samples. Temporal windows must not cross sequence boundaries.

## ROS 2 compatibility boundary
JSONL uses ROS 2-style topic names, timestamps, frame IDs and payload records to support a later adapter. It does not serialize ROS messages, create rosbag2, or prove ROS 2 runtime compatibility. A future adapter must be tested against an installed ROS 2 distribution.

## Limitations
- RGB/depth/masks remain 96x72 schematic outputs from the existing renderer.
- Depth is a declared synthetic layer, not calibrated depth-camera output.
- LiDAR is a geometry proxy, not ray-cast returns, reflectivity, range noise or calibrated point cloud.
- IMU fields are copied from topic inputs when available; otherwise NOT_MODELED. No sensor dynamics/noise are simulated.
- Clock offsets are deterministic test values, not measured device clock drift.
- No physical simulator, training, hardware test, product safety evidence or real-world validation.
- Synthetic-only; no human annotation or pseudo-labels; AI predictions are not ground truth; training authorization remains false.

This stage supports pipeline integration, timestamp-alignment tests, sequence-boundary checks, reproducibility and later ROS 2 adapter work only.
