# PUI89 Shared AI Core — CPU Adapter Wave 2

## Implemented
- Depth: CPU k-nearest-neighbour metric regression over supplied calibrated depth feature vectors; MAE/RMSE/bias.
- LiDAR: CPU kNN classification over point-cloud features or deterministic XYZ point statistics; requires point format, frame and extrinsics.
- ROS Bag: optional ROS 2 reader now preserves allowlisted serialized CDR messages, topic schema and bag timestamps. Typed deserialization is intentionally not claimed.
- Sensor Fusion: trainable CPU kNN classifier over synchronized modality features; rejects missing calibration/common frame or excessive timestamp skew.
- One CPU registry exposes Video, Segmentation, Temporal, Depth, LiDAR, ROS Bag and Sensor Fusion adapters. Existing P01-P12 registry and runner remain the routing authority.

## Boundaries
- These are classical CPU baselines, not deep neural networks or pretrained foundation models.
- Depth requires metric ground truth/calibration and validity masks. LiDAR requires known coordinate frames/extrinsics. ROS Bag raw extraction requires an installed compatible ROS 2 runtime and matching storage plugins. Fusion requires calibrated aligned features.
- No ROS 2 runtime, OpenCV, dataset files, model weights, or training corpus were installed/acquired by this change.
- No real-data training, model evaluation on real media, or product validation is claimed.
- Test files are committed but have not been executed in a repository runtime; no GitHub Actions were dispatched.
- Real-data training remains fail-closed behind rights, provenance, privacy, non-China origin/control/processing, annotation, grouped split, integrity and Founder approval.
