# PUI89 Six-Product AI Capability & Model Evaluation Matrix

**Document ID:** PUI89-AI-MATRIX-001  
**Version:** 0.1  
**Date:** 3 December 2026  
**Status:** Proposed engineering/research planning baseline — owner review required  
**Portfolio:** Exactly six active products. Shared AI Core is common infrastructure, not a seventh product.

> **Truth and approval notice:** This matrix defines capabilities to investigate and how to test them. It does not state that any model is selected, licensed, origin-cleared, installed, benchmarked or validated. Every named model, dataset, tool, sensor and hardware part remains **Candidate — unverified** until its exact version, legal rights, commercial-use permission, origin and technical evidence pass review. No downloads, purchases, external services or deployment are authorised by this document.

## 1. How to use this matrix

- Requirement IDs link to each product's PRS. The PRS remains the controlling product-requirements record.
- Task rows are research/evaluation work packages, not promises that every capability ships in the first product revision.
- Prefer a simple, measurable baseline before adding a larger model or multimodal pipeline.
- Benchmark on the actual target compute. Do not infer edge performance from parameter count or desktop results.
- Report results by class, distance/range, lighting, weather, surface, scene density and sensor availability where relevant.
- Keep image, video, synthetic, simulation, bench and field evidence in separate evidence strata.
- Model choice is made only after rights/origin screening and reproducible comparison.

## 2. Shared task and model-family strategy

| Task family | Candidate approach families (not approvals) | Minimum useful evaluation | Key failure / fallback |
|---|---|---|---|
| Image classification | CNN; compact vision transformer; frozen visual encoder + calibrated linear/gradient-boosted head | Per-class precision/recall/F1, macro-F1, confusion matrix, calibration, latency | Out-of-domain/ambiguous image → abstain and request human review |
| Object detection | One-stage detector; two-stage detector; transformer detector | AP@[.5:.95], AP50, per-class recall, small/occluded-object recall, latency | Missed/low-confidence object → conservative warning or human review; never infer absence |
| Segmentation / free-space | Semantic or instance segmentation; geometric depth/free-space baseline | mIoU, class IoU, boundary quality, depth error where metric ground truth exists | Invalid depth/low visibility → mark unknown; no route/action based on unsupported estimate |
| Tracking / temporal perception | Detection + association; Kalman/geometry baseline; learned tracker | HOTA/IDF1/MOTA as appropriate, ID switches, track fragmentation, event lead time | Track loss or timestamp mismatch → invalidate stale track and signal degraded mode |
| Depth / 3D / spatial understanding | Stereo/depth sensor; calibrated geometry; point-cloud processing; monocular depth only as a non-metric cue unless validated | Abs-rel/RMSE for metric depth, completeness, range-stratified error, calibration | No metric reference or sensor health issue → do not publish metric distance/depth |
| Multimodal fusion | Late fusion first; confidence-aware fusion; cross-modal model only if justified | Sensor ablation, disagreement detection, calibration, fault injection, latency | Sensor conflict/dropout → degrade to verified modality or abstain |
| Vision-language reasoning | Grounded VLM for structured description/QA with constrained outputs | Grounding accuracy, factuality against evidence, hallucination rate, abstention quality, latency | Ungrounded statement → suppress; no free-form output may override safety rules |
| Anomaly / condition monitoring | Rules + signal thresholds; one-class/statistical baseline; temporal model if sufficient data | Precision/recall at event level, false alarms/hour, detection delay, calibration | Unseen condition → report anomaly/unknown, not a diagnosis |
| Prediction / world modelling | Kinematic baseline; probabilistic temporal model; action-conditioned model in offline simulation | ADE/FDE or task-specific error, calibration, risk ranking, horizon-wise performance | High uncertainty/domain shift → shorten horizon or abstain; never actuate |
| Uncertainty / OOD / abstention | Temperature scaling; ensembles; conformal methods where assumptions fit; OOD score + policy gate | ECE/Brier/NLL, risk-coverage curve, OOD AUROC/AUPR, selective risk | Confidence is not safety proof; thresholded outputs must be independently tested |

**Model-selection rule:** architecture families above are research candidates only. Exact model/repository/version, maintainer, licence text, commercial-use rights, weight licence, training-data provenance where available, release date, origin/control nexus, dependencies, security status, hardware compatibility and reproducible benchmark must be recorded before approval. Code licence does not automatically cover weights or training data.

## 3. Six-product capability and evaluation matrix

### P01 — Coconut Harvest AI

| Capability / PRS link | Inputs and required coverage | Candidate method families | Evaluation / evidence |
|---|---|---|---|
| Four-stage maturity classification (COC-REQ-001) | High-resolution fruit/bunch images; Young Green, Mature Green, Yellow, Brown; multiple cultivars, viewpoints, occlusion, sun/shade and wet/dry conditions | Fine-grained classifier; detector + per-fruit classifier; visual embedding + supervised head | Per-class precision/recall/F1, macro-F1, confusion matrix, calibration, expert agreement and abstention quality |
| Fruit/bunch detection and visible-fruit count (COC-REQ-002/003) | Individual fruits and bunches; overlapping fruit; near/far scales; full bunch context | Object detector; instance segmentation if count boundaries require it | AP@[.5:.95], per-class recall, count MAE, count bias, duplicate/missed count analysis |
| High-canopy/tree context | Real orchard imagery including tall trees and high fruit positions; record tree/canopy height separately from camera-to-target distance | Detection + geometry; calibrated range/depth sensor where available; VLM only for grounded description | Stratify by measured tree/canopy height and camera-target distance; report range-specific recall and uncertainty. Target data envelope: tree/canopy height 0–30 m; initial 0–20 m subset acceptable. Never treat image pixel scale as measured height |
| Harvest decision support (COC-REQ-004) | Maturity evidence, fruit count, uncertainty, orchard context; human-confirmed harvest outcomes | Rule-based policy over validated model outputs; constrained grounded VLM explanation as optional interface | Agreement with qualified human assessors, decision confusion matrix, abstention, calibration; human retains harvest authority |
| Image quality and dataset integrity | Original images/video frames with rights, source, date, orchard/tree/session, height metadata and annotation provenance | Quality rules; duplicate/perceptual hash audit; annotation QA | Blur/exposure/occlusion statistics, inter-annotator agreement, duplicate/leakage audit, per-tree/site held-out split |

**Capture protocol:** Prioritise genuine fruit-on-tree imagery from ground-level and safe elevated viewpoints, including high canopy and tall tree examples. Record (1) estimated/measured tree or canopy height with method and uncertainty, (2) camera-to-fruit distance with measurement method, (3) viewpoint/elevation, (4) fruit stage confirmed by qualified annotator, and (5) orchard/tree/session ID. Do not climb trees or use unsafe capture methods. No autonomous cutting, climbing or harvesting is included.

**Candidate compute:** CPU-first image quality, metadata, small classification baselines; GPU/NPU for training or heavier detection; MCU only for deterministic I/O/safety functions, not assumed to run a vision model. Exact device and runtime remain TBD.

### P02 — Sentinel All-Terrain Inspection Robot Dog

| Capability / PRS link | Inputs and required coverage | Candidate method families | Evaluation / evidence |
|---|---|---|---|
| Terrain and traversability perception (SEN-REQ-001/002) | RGB, depth/stereo, LiDAR/point cloud and IMU only where actually fitted; indoor/outdoor, gravel, grass, mud, slopes and uneven surfaces | Geometric terrain features; point-cloud segmentation; image segmentation; late sensor fusion | Per-class IoU/F1, traversability precision/recall, slope/roughness error against measured reference, range/lighting strata |
| Obstacle detection and clearance | Ground-level 360° coverage where sensor placement supports it; low, thin, overhanging and partially occluded obstacles | Detector + depth/geometry; point-cloud clustering | Recall by obstacle size/height/range, false alarms, minimum detectable dimensions, blind-spot map |
| Localisation and mapping | LiDAR/visual-inertial odometry, IMU and wheel/leg odometry only as available | Geometry/SLAM baseline; loop closure and map consistency tests | ATE/RPE, map drift, relocalisation success, performance under dust/low light/dynamic scenes |
| Inspection evidence and anomaly cues | Timestamped sensor snapshots, robot pose, sensor health and operator-tagged event | Rules + anomaly detection; grounded VLM summaries as optional operator aid | Event precision/recall, false alarms/hour, evidence traceability, human review agreement |
| Safe degradation (SEN-REQ-005/006) | Sensor dropouts, communications loss, compute overload, low battery and localisation uncertainty | Deterministic state machine and watchdog; AI confidence gate | Fault-injection pass/fail, stop/hold latency, stale-data rejection, recovery and operator override |

**Candidate compute:** CPU for ROS 2, state estimation and deterministic orchestration; GPU/NPU for perception if measured power/thermal budget allows; MCU for motor-control and independent safety functions. AI must not replace certified/qualified motor-control or emergency-stop design. No narcotics or X-ray screening scope.

### P03 — AI HOME Indoor Assistance Robot

| Capability / PRS link | Inputs and required coverage | Candidate method families | Evaluation / evidence |
|---|---|---|---|
| Indoor object/person/obstacle awareness (HOME-REQ-001/002) | RGB and depth where fitted; lobby/corridor/doorway, furniture, carts, glass and partially occluded obstacles | Compact detector; segmentation; depth geometry | Per-class AP/recall, near-field recall, false alerts, distance-stratified performance |
| Corridor, doorway and free-space understanding | RGB/depth, odometry and map if available; variable lighting, reflective floors, narrow corridors | Geometric free-space baseline; segmentation; SLAM | Free-space IoU, doorway width error, localisation ATE/RPE, route completion in controlled simulation/bench |
| Human-aware assistance cues | Person location/pose only as needed for safe spacing; no identity recognition | Person detector; coarse pose/occupancy zones; deterministic proximity rules | Detection recall by distance/occlusion, privacy review, false proximity events, human-factors review |
| Privacy-first local operation (HOME-REQ-005/006) | Local sensor processing; no face identity or enforcement; local display/alerts | On-device processing; privacy filters; event minimisation | Data-flow audit, no-face-ID test, network isolation test, retention/deletion verification |
| Safe navigation and fallback | Obstacle state, localisation, sensor health and operator input | Conventional navigation stack + deterministic safety state machine | Stop distance/latency on controlled test rig, obstacle avoidance success, fault injection, manual override |

**Candidate compute:** CPU for local orchestration/navigation; GPU/NPU for vision only if latency, thermal and power measured; MCU for low-level safety/actuation. Built-in display/local alerts are preferred. No remote camera activation.

### P04 — AI NOMAD Compact Four-Wheel Mobile Assistant

| Capability / PRS link | Inputs and required coverage | Candidate method families | Evaluation / evidence |
|---|---|---|---|
| Surface/terrain perception (NOM-REQ-001/002) | RGB/depth/IMU and wheel odometry as fitted; tile, concrete, asphalt, ramps, thresholds, grass and uneven outdoor paths | Image classifier/segmenter; geometric depth; sensor fusion | Per-class F1/IoU, slope/step estimation error, range/lighting/weather strata |
| Obstacle and route awareness | Low objects, poles, curbs, doors, pedestrians, dynamic obstacles; front/side/rear coverage based on actual sensors | Detector + depth geometry; occupancy grid; SLAM | Recall by size/range, free-space IoU, route completion, collision/near-miss counts in controlled tests |
| Wheel-motion and mobility anomaly | Wheel encoder/current/IMU signals if installed; slip, stall, wheel obstruction | Signal rules/statistical anomaly model | Detection delay, precision/recall, false alarms/hour, fault-injection coverage |
| Handle/payload and stability cues | Handle state, load estimate or mechanical sensor only if specified | Deterministic limits + anomaly detection | Calibration error, overload detection, tip/stability test by qualified mechanical engineer |
| Safe stop and human override | Stale perception, blocked path, sensor disagreement, communications loss | Deterministic state machine/watchdog | Stop/hold latency, fail-safe state, override and restart tests |

**Form-factor boundary:** Compact, upright, suitcase-like four-wheel mobile assistant with telescopic handle; not a quadruped, humanoid, bodyguard or conventional carry-on product. Dimensions/mass/load remain provisional until mechanical design and test. Candidate compute follows the CPU + optional GPU/NPU + independent MCU pattern.

### P05 — AI Global SUV

| Capability / PRS link | Inputs and required coverage | Candidate method families | Evaluation / evidence |
|---|---|---|---|
| Road-user and obstacle perception (SUV-REQ-001) | Camera plus radar/LiDAR only if selected; vehicles, pedestrians, cyclists, motorcycles, animals, roadworks and obstacles; day/night/weather | Detector; radar-camera late fusion; tracking | AP, per-class precision/recall, range-stratified recall, false alerts per distance |
| Lane, road edge and free-space (SUV-REQ-002) | Camera and calibrated geometry; faded markings, unmarked roads, glare, rain | Lane/road-edge segmentation; geometry baseline | IoU/F1, lateral error, availability by condition, uncertainty |
| Temporal hazard prediction (SUV-REQ-003) | Multi-frame tracks, ego-motion and timestamped sensor data | Kinematic baseline; probabilistic temporal model; action-conditioned world model for offline research | HOTA/IDF1, ADE/FDE, event precision/recall, lead time, calibration and false alerts/km |
| Flood/water-on-road estimation (SUV-REQ-004) | Sensor-specific observations and measured depth references; road profile, water movement, vehicle motion | Geometry/depth sensor; calibrated multimodal estimation | MAE/RMSE, bias, confidence intervals by condition; no metric depth claim without physical ground truth |
| Advisory HMI and sensor health (SUV-REQ-005/006/007) | Alerts, uncertainty, sensor status and driver input | Rules-based alert prioritisation; deterministic health monitor | Human-factors measures, stale-data rejection, fault injection, negative test proving no steering/throttle/brake command path |

**Boundary:** Advisory-only; no AI steering, throttle or braking. RWD-first/AWD-capable, Full HEV and 700 mm wading are concept preferences/targets, not verified hardware performance. Candidate compute must meet automotive-grade environmental, cybersecurity and functional-safety review; exact standards and architecture TBD.

### P06 — AI Step-Through Scooter

| Capability / PRS link | Inputs and required coverage | Candidate method families | Evaluation / evidence |
|---|---|---|---|
| Road-user and obstacle perception (SC-REQ-001) | Forward/side camera and other sensors only if packaged; motorcycles, cars, pedestrians, animals and obstacles | Compact detector; tracking; optional radar-camera late fusion | Per-class precision/recall/F1, range/lighting/weather strata, false alerts per distance |
| Road-surface hazard perception (SC-REQ-002) | Potholes, gravel, debris, standing water, uneven surfaces, roadworks; rider viewpoint and vibration | Detector/segmenter; temporal classifier; IMU-assisted cue only after calibration | Per-class F1, event recall, false alerts/km, detection lead time, route-held-out test |
| Flood/water estimation (SC-REQ-003) | Calibrated depth/geometry plus measured reference; water surface and road geometry | Sensor geometry or calibrated depth model | MAE/RMSE and uncertainty by depth/condition; never infer safe passage or wading capability |
| Rider alert and vehicle diagnostics (SC-REQ-004/007) | HMI, sensor health and validated vehicle signals | Rules-based alerting; signal diagnostics | Glance/distraction/comprehension study, fault detection delay, false alerts/hour |
| Powertrain boundary (SC-REQ-006) | Petrol-primary powertrain with electric assist; signals only after electrical architecture is defined | Deterministic energy/thermal monitoring; predictive model only after labelled data | Requirements/design audit; no claim of fuel savings, range or power until instrumented tests |

**Boundary:** Mild hybrid means petrol is the primary propulsion source with electric assist; not electric-only. AI remains advisory-only and cannot command steering, throttle or braking. Step-through ergonomics and skirt-compatible ingress/egress require user evaluation. Flood resistance is not a permission to ride through floodwater.

## 4. Dataset and video acquisition specification

For each asset or recording, maintain an immutable asset ID and record:
- Source URL/owner, creator, capture date, access date, exact licence/version and evidence URL or saved licence text.
- Explicit permission for commercial use, modification, ML training/evaluation and intended redistribution (each separately); record restrictions and attribution.
- Country of origin, hosting location where relevant, controlling entity and supplier/model provenance. Reject China-origin/control or unclear origin under PUI89 policy.
- Original filename, cryptographic SHA-256, dimensions, frame rate/duration for video, codec, metadata and transformation history.
- Product, sensor/viewpoint, location/site/route/tree/session, environment, class labels, annotator, annotation version and ground-truth method.
- Privacy/consent status, faces/plates/household information handling and retention/deletion policy.
- Split group key and reason for train/validation/test assignment.

**Video protocol:** Preserve original video only where rights permit. Derive frames at a documented sampling rate; keep source-video ID and timestamps. Do not split adjacent frames from one video across train and test. Split by orchard/tree/session, building/site/session, route/day/session or vehicle/rider/session as appropriate. Use temporal holdout and geographic/site holdout where feasible. Keep synthetic and simulated data separate from real-world test data.

**Coconut height metadata is mandatory for targeted high-canopy samples:** tree/canopy height and camera-to-target distance are distinct fields, each with measurement method, units, uncertainty and capture viewpoint. A height estimate from a single uncalibrated image is not ground truth.

## 5. Benchmark design and metric rules

1. Freeze a written task definition, class taxonomy, inclusion/exclusion rules and annotation handbook before labelling.
2. Use independent annotators for a representative subset; report agreement and adjudication process.
3. Deduplicate exact and near-duplicate images/video frames before splitting.
4. Split by the real unit of independence (tree, orchard, site, building, route, recording session, vehicle or rider), not random adjacent frames.
5. Keep the final test set locked; no tuning, prompt selection or threshold selection on test data.
6. Report per-class precision, recall, F1, macro-F1, confusion matrix and confidence intervals; detection additionally reports AP and small/occluded-object recall.
7. Report calibration (ECE/Brier/NLL as appropriate), risk-coverage, abstention, OOD/domain-shift performance and failure examples.
8. Measure end-to-end latency (p50/p95/p99), throughput, peak RAM/VRAM, power, temperature, startup time and sustained thermal throttling on the named hardware.
9. Include ablations: sensor removed, modality corrupted, low light, glare, rain, occlusion, motion blur, timestamp drift and domain shift.
10. Publish negative results and limitations. A metric without test-set definition, sample count, ground truth and configuration is not an evidence claim.

**No universal F1 target is imposed here.** Product PRS provisional targets must be reviewed and frozen per task/domain before formal testing. Safety-critical acceptance requires hazard-based thresholds and qualified engineering review; high F1 alone is insufficient.

## 6. Compute and deployment tiers

| Tier | Intended role | Candidate workload | Required measurements / restrictions |
|---|---|---|---|
| CPU | Baseline and low-cost local operation | Data QA, metadata, rules, compact classification/detection, ROS 2 orchestration, geometry | Exact CPU, thread count, p50/p95/p99 latency, RAM, power and sustained load |
| GPU | Training and heavier offline/robot perception | Model training, large detectors/segmenters, point-cloud processing, temporal models | Exact GPU/vendor/origin, VRAM, watts, thermal, throughput, reproducibility; no cloud GPU purchase |
| NPU | Efficient on-device inference if compatible | Quantised classification/detection/segmentation | Supported ops, quantisation drift, accuracy delta, compiler/runtime licence, latency, power and thermal |
| MCU | Independent low-level control and safety | Watchdogs, E-stop chain, motor/sensor I/O, deterministic interlocks | Timing determinism, fault response, safety analysis; do not assume a general vision/VLM workload |

All hardware must meet PUI89 origin and commercial-use policy. No vendor, board or compute module is pre-approved. Prefer offline/local processing; paid APIs, subscriptions and cloud inference are out of scope unless the owner explicitly changes policy.

## 7. Model, dataset and dependency approval gate

An item may move from **Candidate — unverified** to **Approved for a defined experiment** only after all checks pass:

- Exact name, version, immutable release/commit and source repository.
- Licence for code, weights, tokenizer, configuration, training data and dependencies separately.
- Explicit commercial-use permission; no non-commercial, research-only, personal-use or ambiguous terms.
- Origin and control review for author, maintainer, organisation, hosting, supplier and relevant model/data provenance; reject China-origin/control and unresolved origin.
- Security review: dependency inventory, vulnerability status, update path, model-file integrity and malware scan process.
- Technical review: input/output contract, hardware support, reproducible environment and benchmark protocol.
- Human approval recorded with reviewer, date, evidence links and scope of permitted use.

**Do not infer licence from a model card badge, repository visibility, free download, permissive code wrapper or dataset access.** If evidence is missing, status remains **Rejected / Hold — rights or origin unresolved** and the item must not enter the build.

## 8. Failure handling and shared AI Core contracts

Every product adapter should emit typed, timestamped outputs compatible with the Shared AI Core concepts:
- **Observation:** sensor identity, timestamp, frame/measurement, calibration and health.
- **WorldState:** estimated entities/environment, provenance, uncertainty and validity window.
- **ActionProposal:** advisory proposal only, preconditions, confidence and expiry; product-specific human authority remains explicit.
- **FailureReport:** sensor/model/compute/data fault, stale-input status, reason, severity and recovery guidance.

Required behaviours:
- Stale, missing, corrupted or out-of-calibration inputs are invalidated.
- Sensor disagreement is surfaced; fusion must not hide conflict.
- Low confidence/OOD/unsupported conditions trigger abstention or a defined degraded state.
- No model output may override E-stop, manual override, deterministic interlocks or human authority.
- SUV and scooter AI have no steering/throttle/brake command path; HOME, NOMAD and Sentinel require independently engineered stop/hold and low-level controls; Coconut has no autonomous cutting/climbing function.

## 9. Evidence maturity and release gates

| Gate | Minimum evidence | Status label |
|---|---|---|
| G0 — Defined | Approved task, PRS link, taxonomy, operating domain and risk boundary | **Specified** |
| G1 — Rights cleared | Asset-level licence, commercial rights, origin and provenance accepted | **Rights-reviewed** |
| G2 — Reproducible baseline | Frozen split, baseline code/config, experiment record and repeatable run | **Implemented** only for code actually present |
| G3 — Offline benchmark | Locked test results, metrics, uncertainty, failure analysis and hardware record | **Tested** only after execution |
| G4 — Integration/bench | Exact sensor/compute configuration, fault injection and safety review | **Integrated / Bench-tested** only with evidence |
| G5 — Field validation | Approved protocol, representative field evidence, independent review and limitations | **Validated** only after completion |

A document, architecture diagram, candidate list or proposed target is not implementation evidence. Never upgrade status based on intention.

## 10. Immediate work order

1. **Owner review:** approve or amend task scope, operating domain, exclusions and provisional PRS thresholds.
2. **Rights-first discovery:** build candidate register only; do not download assets or weights until G1.
3. **Dataset schema:** define asset metadata, annotation handbook and split groups per product.
4. **Baseline selection:** select one transparent baseline per task after licence/origin screening; record alternatives.
5. **Evaluation harness:** standardise experiment records, metrics, calibration, leakage audit and hardware profiling.
6. **Small pilot:** use only owner-approved, rights-cleared assets; keep pilot separate from locked test set.
7. **Review:** report failures and decide whether to proceed, revise requirements or stop.

**Next decision needed:** Product-owner review of the matrix and permission to begin rights-first candidate screening. This document alone does not authorise asset acquisition, model installation, spending or physical tests.

---
**PUI89 — Independent AI & Robotics Initiative**  
**Build the Core. Prove the Products. Scale Globally.**


## 11. Non-China free/open model watch — 20 December 2026

The current Hugging Face and official model-card screen is recorded in [PUI89 Non-China Free/Open Model Watch — 12-Topic Mapping](research/PUI89_NON_CHINA_FREE_MODEL_WATCH_12_TOPICS_20261220.md). It maps screened candidates to all 12 canonical research topics without changing topic scope.

Priority candidates: DINOv3 small variants for visual feature extraction; MOMENT-1, Chronos-2 and TimesFM 2.5 for time-series baselines; SmolVLM2 and Florence-2 for optional grounded visual-language support. FoundationStereo remains HOLD due pseudo-label pretraining provenance. Apple DepthPro2 and Microsoft MoGe-3 weights are excluded from commercial PUI89 use due non-commercial terms.

All entries remain candidates until exact revision, code/weight/data licences, origin/control, dependencies, SHA-256, free-compute feasibility and task metrics pass. Hugging Face hosted inference is not free on the Free plan; use only local or actually available free compute. No model download, training or integration is authorised by this update.
