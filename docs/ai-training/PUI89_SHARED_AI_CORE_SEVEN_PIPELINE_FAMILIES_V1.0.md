# PUI89 Shared AI Core — Seven Pipeline Families v1.0

## Scope
Shared infrastructure for exactly six PUI89 products and twelve research workstreams. The seven families are reusable modalities/model-input pathways, not seven products.

| Family | Primary input | Current CPU adapter | Required evidence |
|---|---|---|---|
| Video | Timestamped clips / sampled frames | Centroid classifier; MLP baseline | Clip sampling, source timestamps, codec provenance |
| Segmentation | Image pixels + reviewed masks | Pixel-feature centroid; MLP baseline | Mask labels, class-map version, annotation QC |
| Temporal | Causal observation windows | Window-feature centroid; MLP baseline | Causal windowing, grouped split, future-target isolation |
| Depth | Calibrated metric depth features | KNN regression; MLP regression | Unit, calibration ID, validity mask, metric ground truth |
| LiDAR | Point-cloud features / XYZ summaries | KNN classifier; MLP baseline | Point format, coordinate frame, sensor extrinsics |
| ROS Bag | Allowlisted ROS 2 serialized messages / extracted numeric features | KNN classifier; MLP baseline | Topic allowlist, message schema, clock policy, compatible ROS 2 runtime |
| Sensor Fusion | Calibrated, time-aligned modality features | KNN classifier; MLP baseline | Calibration ID, common frame, measured skew within policy |

## P01–P12 routing

| Product | Topic | Workstream | Routed families |
|---|---|---|---|
| Coconut Harvest AI | P01 | Maturity / bunch-state perception | Video, Segmentation, Temporal |
| Coconut Harvest AI | P02 | Bunch localization / 3D reachability | Video, Segmentation, Temporal, Depth, LiDAR |
| AI HOME | P03 | Identity-free indoor hazard perception | Video, Segmentation, Temporal |
| AI HOME | P04 | Indoor navigation state | All seven |
| Sentinel | P05 | Terrain / slip perception | All seven |
| Sentinel | P06 | Stability / recovery event prediction | Temporal, ROS Bag |
| AI NOMAD | P07 | Traversability perception | Video, Segmentation, Temporal, Depth, LiDAR |
| AI NOMAD | P08 | Wheel / terrain failure prediction | Temporal, Depth, LiDAR, ROS Bag, Sensor Fusion |
| AI Global SUV | P09 | Temporal road-hazard world model | All seven |
| AI Global SUV | P10 | Evidence-conditioned risk assessment | Video, Segmentation, Temporal |
| AI Step-Through Scooter | P11 | Flood hazard / depth estimation | Video, Segmentation, Temporal, Depth, ROS Bag, Sensor Fusion |
| AI Step-Through Scooter | P12 | Action-conditioned future-state prediction | Temporal, ROS Bag, Sensor Fusion |

## Backend inventory

- Seven classical CPU baseline adapters: centroid classifiers for Video/Segmentation/Temporal; KNN regression for Depth; KNN classification for LiDAR/ROS Bag/Sensor Fusion.
- Seven small one-hidden-layer MLP neural baselines. These are CPU research baselines over numeric features, not pretrained foundation models or production-grade deep perception networks.
- 14 registered adapter entries when registry construction succeeds. A registry entry is not a trained checkpoint or validated model.
- Raw media feature generation is separate from model training. Optional OpenCV is needed for local video/image decoding. ROS Bag CDR extraction requires compatible ROS 2 libraries and message definitions for typed decoding.

## Execution and evidence rules

Synthetic execution command:

```bash
python -m tools.shared_ai_core.synthetic_all_workstreams --output artifacts/pui89_all_synthetic_smoke.json
python -m unittest discover -s tools/shared_ai_core/tests -v
```

The harness is designed for 12 workstreams × two backend modes. It generates synthetic numeric vectors and must never be described as real-media training, product accuracy, safety validation or field validation. At this revision the harness and new tests are committed but NOT YET EXECUTED in a repository runtime.

Real-data training remains CLOSED until all per-file commercial-use/AI-training/adaptation rights, provenance, privacy, SHA-256 integrity, non-China source/control/beneficial-owner/processing, human annotation, grouped splits, zero-cost compute and Founder approval are recorded.

## Intake path

- Model candidates: `tools/shared_ai_core/model_intake_gate.py`.
- Asset metadata screening: `tools/training/asset_intake_gate.py`.
- Offline content-addressed quarantine for already-authorized local files: `tools/training/quarantine_intake.py`.
- Quarantine status is never TRAIN-READY. No network acquisition or deployed quarantine service is implied.
