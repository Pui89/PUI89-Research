# PUI89 all-workstream synthetic execution harness

Run from the repository root:

```bash
python -m tools.shared_ai_core.synthetic_all_workstreams --output artifacts/pui89_all_synthetic_smoke.json
python -m unittest discover -s tools/shared_ai_core/tests -v
```

The harness executes 12 research routes × 2 CPU backend modes (classical and pure-Python MLP), using generated synthetic numeric features only. It does not download or read real media, and cannot change real-data training authorization. Output labels explicitly identify synthetic training and test metrics.

The Shared AI Core registry includes seven modality/model families: Video, Segmentation, Temporal, Depth, LiDAR, ROS Bag-derived features, and Sensor Fusion. These are shared infrastructure routes used by the six PUI89 products, not seven products.
