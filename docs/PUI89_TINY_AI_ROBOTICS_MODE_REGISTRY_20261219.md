# PUI89 Tiny AI & Robotics Mode Registry

**Date:** 19 December 2026  
**Status:** DISCOVERED / PROPOSED CANDIDATES — NOT APPROVED FOR DOWNLOAD OR DEPLOYMENT  
**Scope:** Six PUI89 products and the canonical 12 research topics. This registry adds capability modes; it does not create new research topics or change product scope.

## 1. Purpose

Create a reusable, resource-aware AI stack that can select a small specialist model for a defined task instead of using one large model for everything. Model discovery on Hugging Face is not approval. Exact weights, publisher/control, training-data provenance, commercial and AI-training rights, dependencies, security, and runtime cost must be screened before any download or use.

## 2. Capability modes

| Mode ID | Mode | Input → output | Typical methods | Required fallback |
|---|---|---|---|---|
| M-VIS-01 | Image perception | RGB image → classes, boxes, masks | MobileNet, compact detector, MobileSAM | UNKNOWN on low quality/OOD |
| M-VIS-02 | Video perception | Frames + timestamps → tracks/events | compact detector + tracker; temporal CNN | invalidate stale tracks |
| M-SPA-01 | Depth & 3D perception | RGB-D/stereo/LiDAR → geometry, depth, point cloud | calibrated geometry first; compact depth model as cue | no metric claim without calibration |
| M-SEM-01 | Visual-language understanding | image/video + question → grounded structured description | SmolVLM2 class | evidence-linked output; abstain if ungrounded |
| M-SEN-01 | Sensor time-series | IMU/contact/thermal/electrical → state/event/anomaly | rules, 1D CNN/TCN/GRU, tiny sensor CNN | UNKNOWN on missing/conflicting channels |
| M-FUS-01 | Multimodal fusion | asynchronous sensor streams → aligned state + uncertainty | timestamp alignment, filters, late fusion, learned fusion if justified | report per-sensor health and disagreement |
| M-LOC-01 | Localisation & mapping | camera/LiDAR/IMU/odometry → pose/map | visual/LiDAR SLAM, ROS 2 integrations | localisation-invalid state |
| M-PLAN-01 | Motion & route planning | map + robot state + constraints → candidate trajectory | Nav2, MoveIt 2, OMPL, sampling/search planners | planner failure → hold / operator |
| M-ACT-01 | Action policy / imitation | observations + instruction/state → action chunk proposal | ACT, Diffusion Policy, SmolVLA, compact VLA | simulation-only until independently cleared |
| M-CTL-01 | Low-level control | state + setpoint → bounded motor command | deterministic PID/MPC/impedance control | independent watchdog, hard limits, emergency stop |
| M-SAF-01 | Safety supervisor | evidence + health + proposed action → allow/reject/hold | deterministic rules, envelope checks, watchdogs | fail-safe HOLD; AI cannot override |
| M-OPS-01 | Robot operations | battery, thermal, comms, logs → health/degraded mode | rules + tiny anomaly models | degraded mode / human escalation |

**Important separation:** perception describes the world; planning proposes a route; action policies propose robot actions; low-level control executes bounded commands; the independent safety supervisor can reject or stop them. A VLA is not a safety controller.

## 3. Hugging Face candidate shortlist

These are leads found in the Hugging Face ecosystem. Model-card licence labels are initial evidence only; exact revisions, checkpoint files, data provenance, commercial rights, origin/control and dependency chains remain unverified.

| Candidate | Mode / task fit | Public model-card facts | PUI89 status |
|---|---|---|---|
| `timm/mobilenetv3_small_100.lamb_in1k` | M-VIS-01 image classification / feature backbone | 2.5M parameters; Apache-2.0 label | DISCOVERED / SCREEN REQUIRED |
| `qualcomm/MobileSam` | M-VIS-01 promptable image segmentation | Apache-2.0 label; mobile-optimised implementation | DISCOVERED / SCREEN REQUIRED |
| `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` | M-SEM-01 image/video question answering and descriptions | 500M family; model card reports 1.8GB GPU RAM for video inference; Apache-2.0 label | DISCOVERED / SCREEN REQUIRED; not a tiny CPU model |
| `depth-anything/Depth-Anything-V2-Small-hf` | M-SPA-01 relative monocular depth cue | Apache-2.0 label; depth model, not automatically metric range | DISCOVERED / SCREEN REQUIRED |
| `mobility-model-zoo/pace-cnn` | M-SEN-01 IMU activity recognition reference / TinyML pattern | int8 CNN for accelerometer + gyroscope windows; Apache-2.0 label; experimental | DISCOVERED / SCREEN REQUIRED; not trained for luggage events |
| `ibm-granite/granite-timeseries-ttm-r2` | M-SEN-01 time-series forecasting comparator | Newer R2 indicated by the R1 model card; inspect R2 card and exact licence | DISCOVERED LEAD / NOT SCREENED |
| `lerobot/smolvla_base` | M-ACT-01 vision-language-action research policy | 450M parameters; Apache-2.0 label; image, robot state and optional language → continuous actions | DISCOVERED / SCREEN REQUIRED; not tiny and not cleared for real actuation |
| LeRobot ACT / Diffusion Policy | M-ACT-01 imitation-learning baselines | Supported policy families in LeRobot docs | METHOD CANDIDATES; exact code/checkpoint/data audit required |
| `Adaptive-Machine-Patterns/amp-tadpole` | M-ACT-01 compact VLA research comparison | 6.5M parameters; CC BY-NC 4.0; card says not suitable for real machinery | REJECT for PUI89 commercial use under current licence; research reference only |
| `eoinedge/pose-micro` | M-VIS-01 edge keypoint/pose | 38,067 parameters; Apache-2.0 label | DISCOVERED / SCREEN REQUIRED; not human/robot safety evidence |

## 4. Product routing (capability options, not mandatory modules)

- **Coconut Harvest AI:** image classification, fruit detection/segmentation, temporal tracking, depth/3D geometry, uncertainty and evidence logging. No autonomous cutting or reach command from perception alone.
- **PUI89 Sentinel:** terrain/obstacle perception, depth/point-cloud geometry, localisation, traversability, vibration/time-series anomaly separation, route planning and safety supervisor.
- **AI HOME:** identity-free occupancy and scene-state perception, multimodal hazard/fault detection, privacy gate, human notification. No identity recognition or persistent tracking.
- **AI NOMAD:** inertial/contact time-series, handling-event sequence reconstruction, impact-exposure estimation, sensor-fault and UNKNOWN handling. VLA is not required for N01.
- **PUI89 AI Global SUV:** road/water perception, depth/geometry, temporal risk estimation, sensor-health/fusion, driver-warning interface. No autonomous driving approval implied.
- **AI Step-Through Scooter:** rider-view road/flood perception, geometry and water-depth estimation, two-wheel vibration/stability monitoring, warning-only output. No control intervention or dangerous-water testing implied.

## 5. N01-specific model mode

N01 remains **Luggage Handling-Event Reconstruction from Multimodal Sensor Data**. The primary model track should be sensor time-series, not VLM/VLA:

1. Deterministic contact/physics event baseline.
2. Feature-based Random Forest/SVM.
3. Compact 1D CNN.
4. TCN as the primary temporal candidate.
5. GRU comparator.
6. Sensor fusion and timestamp-uncertainty experiments.
7. UNKNOWN/abstention calibration.

The PACE CNN is only a TinyML architecture/reference candidate; its activity classes are not luggage handling labels. Generate N01 ground truth from simulator state/contact/impulse and deterministic rules only. No human labels or pseudo-labels.

## 6. Robotics operating modes

Every robot software stack should expose explicit states:

- **OBSERVE:** read sensors; no motion command.
- **LOCALISE:** estimate pose and quality; no motion if localisation is invalid.
- **MAP:** update environment representation; preserve map uncertainty.
- **PLAN:** generate a candidate path/trajectory; no execution.
- **PROPOSE_ACTION:** policy generates a bounded proposal with confidence and evidence.
- **VALIDATE_ACTION:** independent safety layer checks workspace, speed, force, collision envelope, freshness, sensor health and operational limits.
- **EXECUTE_BOUNDED:** only a separately approved controller can execute a validated command within hard limits.
- **DEGRADED:** reduce capability when a sensor/model/compute channel is unavailable.
- **HOLD:** stop or remain stationary when evidence or safety checks fail.
- **RECOVER:** operator-authorised recovery with recorded cause and audit trail.

Default for all new model candidates is OBSERVE / offline evaluation only. No model may directly actuate motors, bypass a safety controller, change hard limits or convert UNKNOWN to SAFE.

## 7. Tiny-model evaluation protocol

For each candidate record:
- immutable Hugging Face repo revision and exact checkpoint filename(s);
- model and weight licences separately, commercial use and AI training/fine-tuning rights;
- upstream owner, control/country nexus, training-data provenance and privacy;
- code, tokenizer, processor, runtime and transitive dependencies;
- SHA-256 for downloaded files (only after approved download);
- parameters, checkpoint size, RAM/VRAM peak, CPU latency, throughput, energy where measurable;
- task-specific accuracy, calibration, OOD/fault performance and failure cases;
- export/quantisation support (ONNX, TFLite/LiteRT, ExecuTorch) and numerical parity;
- dataset split, seed, evaluation script and reproducible evidence.

Compare INT8/FP16/FP32 only where supported and validate accuracy degradation. Parameter count alone does not establish memory, latency or edge suitability.

## 8. Admission gates

`DISCOVERED → SCREENED → APPROVED FOR SPECIFIC USE → DOWNLOADED → IMPLEMENTED → TESTED → VALIDATED`

- Unknown rights/origin/control or dependencies = HOLD.
- Non-commercial-only model = REJECT for PUI89 commercial product pathway.
- No paid APIs, hosted inference, cloud GPU, purchases or Kaggle.
- No China-origin/China-controlled model weights, AI models, cloud or hardware for PUI89.
- No bulk downloads; exact-file SHA-256 and provenance required after approval.
- No GitHub Actions, merge, release or deployment without explicit Founder approval.
- A registry entry is not download or training permission.

## 9. Current implementation status

- Capability-mode taxonomy: DOCUMENTED in this registry.
- Hugging Face leads: DISCOVERED; not fully screened.
- Model weights downloaded: NONE authorised by this document.
- Runtime benchmarks: NOT RUN.
- Product integration: NOT IMPLEMENTED.
- Robot actuation: NOT AUTHORISED.
- Research topic count: unchanged at 12; canonical naming authority is `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`.

## 10. Primary discovery references

- SmolVLA: https://huggingface.co/lerobot/smolvla_base
- LeRobot policy docs: https://huggingface.co/docs/lerobot/third_party_policies
- SmolVLM2: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- MobileNetV3-Small: https://huggingface.co/timm/mobilenetv3_small_100.lamb_in1k
- MobileSAM: https://huggingface.co/qualcomm/MobileSam
- Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- PACE CNN: https://huggingface.co/mobility-model-zoo/pace-cnn
- Granite TTM R1 / R2 pointer: https://huggingface.co/ibm-granite/granite-timeseries-ttm-r1
- AMP Tadpole: https://huggingface.co/Adaptive-Machine-Patterns/amp-tadpole
- PoseMicro: https://huggingface.co/eoinedge/pose-micro

**No novelty claim:** this capability registry is an engineering/model-selection framework, not a Q1 research contribution by itself.


## 11. Current non-China free/open model watch (20 December 2026)

The current candidate inventory and exact mapping to all 12 canonical topics is maintained in [PUI89 Non-China Free/Open Model Watch — 12-Topic Mapping](research/PUI89_NON_CHINA_FREE_MODEL_WATCH_12_TOPICS_20261220.md).

Key updates:
- DINOv3 (Meta) is the leading small visual-backbone candidate, subject to its custom commercial license, access and trade-control checks.
- MOMENT-1 (Auton Lab / Carnegie Mellon), Chronos-2 (Amazon) and TimesFM 2.5 (Google) are the principal time-series candidates.
- SmolVLM2 and Florence-2 are optional grounded visual-language baselines, not GT generators.
- NVIDIA FoundationStereo is HOLD because its model card discloses pseudo-label ground truth in pretraining.
- Apple DepthPro2 and Microsoft MoGe-3 weights are excluded from PUI89's commercial pathway due non-commercial terms.
- China-origin/control models, including DeepSeek, Qwen and THU-SAIL Time-RCD, remain excluded regardless of popularity or permissive-looking licence labels.
- Free weights do not provide free hosted inference. No weights have been downloaded or approved by this register.
