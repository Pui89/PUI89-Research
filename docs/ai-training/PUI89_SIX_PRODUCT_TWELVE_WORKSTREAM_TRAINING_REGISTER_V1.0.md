# PUI89 6-Product / 12-Workstream Training & Evaluation Register

| Product | Workstream | Train route | Real dataset | Real training | Real evaluation |
|---|---|---|---|---|---|
| Coconut Harvest AI | P01 | Classification | HOLD / none approved | NOT STARTED | NOT STARTED |
| Coconut Harvest AI | P02 | Regression starter; detection/3D adapter pending | HOLD / none approved | NOT STARTED | NOT STARTED |
| AI HOME | P03 | Classification | HOLD / none approved | NOT STARTED | NOT STARTED |
| AI HOME | P04 | Classification | HOLD / none approved | NOT STARTED | NOT STARTED |
| Sentinel | P05 | Classification | HOLD / none approved | NOT STARTED | NOT STARTED |
| Sentinel | P06 | Classification | HOLD / none approved | NOT STARTED | NOT STARTED |
| NOMAD | P07 | Classification | HOLD / none approved | NOT STARTED | NOT STARTED |
| NOMAD | P08 | Classification | HOLD / none approved | NOT STARTED | NOT STARTED |
| Global SUV | P09 | Regression starter; temporal model pending | HOLD / none approved | NOT STARTED | NOT STARTED |
| Global SUV | P10 | Classification | HOLD / none approved | NOT STARTED | NOT STARTED |
| Step-Through Scooter | P11 | Regression | HOLD / none approved | NOT STARTED | NOT STARTED |
| Step-Through Scooter | P12 | Regression starter; temporal model pending | HOLD / none approved | NOT STARTED | NOT STARTED |

## Current execution evidence
- Synthetic route harness: see `tools/training/run_all_synthetic_smoke.py`.
- Test suite: see `tools/training/test_all_workstream_smoke.py`.
- Real-world data ingestion/training/evaluation: NOT STARTED.
- Model adapters for raw RGB/video/depth/LiDAR/IMU/temporal inputs: NOT IMPLEMENTED.
- Never mark a real product task as TRAINED or VALIDATED from synthetic tests.


## Updated implementation register — 13 December 2026
- Shared AI Core now has seven registered families: Video, Segmentation, Temporal, Depth, LiDAR, ROS Bag-derived features and Sensor Fusion.
- Classical CPU baselines and a pure-Python MLP backend are implemented for numeric feature records. These are research baselines, not product-ready deep perception models.
- The synthetic harness is designed to execute all 12 routes under both backend modes. Execution status: NOT YET RUN in repository runtime.
- Real dataset inventory approved for training: 0 confirmed in this update.
- Real-data training and evaluation: NOT STARTED; Founder/legal/provenance/privacy/origin/compute gates remain CLOSED.
