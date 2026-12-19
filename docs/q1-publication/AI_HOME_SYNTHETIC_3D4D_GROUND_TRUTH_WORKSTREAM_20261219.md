# AI HOME — Synthetic Image/Video, 3D/4D and Automatic Ground-Truth Workstream

**Record date:** 2026-12-19  
**Parent topic:** H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment  
**Workstream status:** DOCUMENTED / DESIGN IMPLEMENTED IN RESEARCH REPOSITORY  
**Research status:** PROPOSED / DISCOVERY SCREEN — NOT NOVELTY-PASSED  
**Execution status:** NOT RUN — no renderer, model, dataset, training or benchmark execution is claimed  
**Budget:** Zero-cost/local-first; no paid API, cloud/GPU rental, subscription or procurement  
**Label policy:** No human annotation, no manual correction, no AI pseudo-labels. Ground truth must come from deterministic scene state, geometry, physics, sensor simulation or renderer metadata.

## 1. Objective

Create a reproducible synthetic benchmark for residential condition-change monitoring using:

1. Synthetic still images and temporally ordered video frames.
2. 3D scene geometry and registered spatial coordinates.
3. 4D observations, defined as a consistent 3D scene tracked through time.
4. Deterministic automatic ground truth generated from the simulator and renderer.
5. Comparative evaluation of candidate models for geometry, video segmentation, visual anomaly detection and sensor time series.

The benchmark is intended to study visible surface changes and simulated environmental events. It does not certify building safety, diagnose biological mould, or establish real-world structural integrity.

## 2. Scope and target separation

Keep these targets as distinct fields; do not collapse them into a single "home hazard" label.

| Target family | Synthetic target | What it does NOT prove |
|---|---|---|
| Crack geometry | Exact simulated crack mask, centreline, length, width, depth (only if represented in geometry), surface coordinates and change over time | Real structural damage or load-bearing capacity |
| Mould-like appearance | Procedurally generated visual texture mask, coverage and appearance parameters | Biological mould species, viability or actual mould presence |
| Moisture / condensation | Simulated wet-region mask, moisture field, humidity and temperature state | Mould presence or hidden water damage |
| Water leak | Leak source, onset time, flow parameters, wet-region extent and progression | Real plumbing integrity |
| Vibration | Simulated excitation source, frequency, amplitude, structural response, sensor noise and timestamp | Actual building fault or structural failure |
| New / unknown change | Withheld scene changes and unseen combinations with known simulator event IDs | General detection of every possible real-world threat |

Odour and gas are not inferred from rendered pixels. If included later, they require a separate sensor-simulation track with known synthetic gas concentration, sensor response, drift, cross-sensitivity and fault states. AI classification must never replace certified LPG/CO alarms.

## 3. Synthetic image and video generation

### 3.1 Scene factors

Generate parameterized residential scenes with controlled variation in:
- Room layout, wall/floor/ceiling geometry and surface material.
- Camera intrinsics, pose, distance, viewing angle and motion.
- Lighting direction, intensity, colour temperature, shadows and exposure.
- Surface texture, paint finish, roughness, reflectance and occlusion.
- Crack-like geometry, stains, mould-like texture, condensation and water spread.
- Environmental conditions and sensor perturbations where simulated.

Use scene-level identifiers and deterministic random seeds. Store generator version and all scene parameters.

### 3.2 Temporal sequences

A sequence must preserve a stable world coordinate frame or provide explicit camera/world transforms. Each frame records:
- sequence_id, scene_id, frame_index, timestamp and simulation_step;
- camera intrinsics and camera_to_world / world_to_camera transform;
- renderer version, scene seed and parameter manifest;
- RGB image and any generated depth, normal, instance/semantic mask and optical-flow outputs;
- event IDs and the exact simulator state for that frame.

Create both static-control sequences and controlled-change sequences. Include camera motion, lighting changes and occlusion as confounders so the benchmark can distinguish scene change from viewpoint or illumination change.

## 4. 3D and 4D definition

**3D:** Geometry and observations represented in a common coordinate system, including mesh/point representation, depth, surface normals, camera poses and object/surface identifiers.

**4D:** A time-indexed sequence of 3D states. The same physical surface region must be associated across frames. A change event is measured against a registered baseline, not by raw pixel subtraction alone.

Required checks:
- camera calibration and pose consistency;
- world-coordinate registration and surface identity continuity;
- visibility/occlusion masks;
- uncertainty or invalidity flags for unobserved surfaces;
- separation of true simulated surface change from camera motion, lighting and sensor noise.

A 4D reconstruction model is not itself the ground-truth source. Ground truth comes from the known simulator state and geometry; model reconstructions are predictions evaluated against it.

## 5. Automatic ground-truth specification

Ground truth is generated from deterministic simulator objects, material parameters, geometry, physics and renderer outputs. It must not be generated by SAM, DINO, an anomaly detector, a vision-language model or any other AI prediction.

### 5.1 Required per-frame fields

| Field | Meaning |
|---|---|
| sample_id / sequence_id / scene_id | Stable sample identifiers |
| frame_index / timestamp | Temporal ordering |
| camera_intrinsics / camera_pose | Known camera state |
| depth_gt | Renderer/simulator depth, with invalid-pixel mask |
| normal_gt | Surface normals where available |
| semantic_mask_gt | Deterministic class mask |
| instance_mask_gt | Stable object/surface instance IDs |
| surface_id_map | Persistent surface identity across frames |
| world_coordinates_gt | Known 3D coordinates where defined |
| visibility_mask_gt | Visible / occluded / outside-view state |
| crack_geometry_gt | Crack mask, centreline, length, width and geometry parameters |
| moisture_state_gt | Simulated moisture/condensation state, separate from appearance |
| mould_appearance_gt | Synthetic appearance mask and parameters only |
| water_event_gt | Leak source, onset, flow and wet-area progression |
| vibration_gt | Excitation, response, sensor channels and fault/noise state |
| change_event_gt | Event class, start/end time, affected surface IDs and magnitude |
| unknown_split_tag | Indicates held-out event/class/combination for open-set testing |

Store continuous values with units and coordinate-frame declarations. Use explicit null/invalid masks instead of silently filling missing or occluded values.

### 5.2 Temporal ground truth

For each event, record:
- event_id and event_type;
- event_start and event_end simulation times;
- affected persistent surface/object IDs;
- pre-event and post-event geometry/state;
- change magnitude and units;
- whether the event is visible, occluded or only sensor-observable;
- confounder flags (camera motion, lighting, reflection, noise, drift, dropout).

### 5.3 No-pseudo-label rule

- Model outputs may be stored in prediction folders only.
- Model predictions must never be copied into *_gt fields.
- No human-created or human-corrected masks are allowed in this benchmark.
- Unsupported states are UNKNOWN, not normal/safe.
- Synthetic ground truth and any later physical ground truth must be stored in separate namespaces and reported separately.

## 6. Candidate tools and model screen

The following is a discovery and license-screen record, not model adoption.

| Candidate | Role | Preliminary decision | Important gate |
|---|---|---|---|
| BlenderProc — https://github.com/DLR-RM/BlenderProc | Procedural rendering of RGB, stereo, depth, normals, segmentation and sequences | DISCOVERED / CONDITIONAL TOOL | Repository identifies GPL-3.0. Isolate as a research data-generation tool; review distribution and dependency obligations before adoption. |
| VGGT-1B-Commercial — https://huggingface.co/facebook/VGGT-1B-Commercial | Multi-view 3D geometry, camera parameters, point maps, depth and 3D tracks | DISCOVERED / CONDITIONAL MODEL CANDIDATE | Only the specifically named commercial checkpoint is identified for commercial use (military exclusion applies); original VGGT checkpoint is non-commercial. Access and full license terms must be reviewed. Large model; local resource fit unknown. |
| Nerfstudio — https://github.com/nerfstudio-project/nerfstudio | NeRF / 3D reconstruction research framework and static-scene baseline | DISCOVERED / CANDIDATE TOOL | Apache-2.0 repository; audit all optional plugins, datasets and checkpoints separately. Static reconstruction is not automatically 4D change detection. |
| gsplat — https://github.com/nerfstudio-project/gsplat | Gaussian-splatting rasterization component | DISCOVERED / CANDIDATE COMPONENT | Apache-2.0 repository; verify exact pinned version and dependency chain. Not a complete residential 4D system by itself. |
| 4D Gaussian Splatting — https://github.com/hustvl/4DGaussians | Dynamic-scene 4D representation/rendering comparator | DISCOVERED / CONDITIONAL RESEARCH COMPARATOR | Main repository shows Apache-2.0, but inspect all submodules, inherited 3D Gaussian Splatting components, datasets and checkpoints before any use. No commercial clearance inferred from top-level license alone. |
| SAM 2.1 — https://github.com/facebookresearch/sam2 | Promptable image/video segmentation and temporal mask propagation | EXISTING CANDIDATE — RETAIN | Apache-2.0 code/checkpoints per official repo. Predictions are not ground truth; prompts must be generated deterministically for this no-human-label benchmark. |
| DUSt3R — https://github.com/naver/dust3r | Multi-view 3D reconstruction comparator | REJECT FOR COMMERCIAL CANDIDATE STACK | Official repository states CC BY-NC-SA 4.0 (non-commercial). Research citation only unless rights change or separate legal clearance is obtained. |
| MASt3R — https://github.com/naver/mast3r | Dense local-feature matching / 3D reconstruction comparator | REJECT FOR COMMERCIAL CANDIDATE STACK | Official project notices include CC BY-NC-SA 4.0 components and checkpoint training-data restrictions. Do not treat as commercially cleared. |

### Selection notes

1. Prioritize a rights-cleared, resource-feasible 3D baseline. VGGT-1B-Commercial is conditional on its exact checkpoint terms and local resource availability; do not substitute the original non-commercial checkpoint.
2. Keep Nerfstudio/gsplat as tools for controlled reconstruction experiments, not as proof of temporal change detection.
3. Treat 4D Gaussian Splatting as a research comparator only until submodule and checkpoint audits are complete.
4. Exclude DUSt3R and MASt3R from the current commercial-use candidate stack because their published license conditions are non-commercial.
5. BlenderProc may be useful for deterministic labels, but GPL-3.0 obligations need review. A future alternative is a small original procedural scene generator with a separately audited renderer.
6. No candidate has been downloaded, installed, run or benchmarked by this documentation update.

## 7. Evaluation plan

### 7.1 Task groups

- Image: segmentation, geometry estimation and visual anomaly localization.
- Video: temporal mask consistency, event onset/offset and change localization.
- 3D: depth error, point/mesh geometry error, camera pose error and surface correspondence.
- 4D: registered surface-change precision/recall, temporal localization error, change-magnitude error and identity continuity.
- Multimodal: sensor-event attribution, fault awareness and calibrated abstention.

### 7.2 Metrics

Report metrics by scene, material, camera path, lighting, event type and severity:
- pixel IoU / Dice and boundary F-score;
- depth MAE/RMSE and valid-pixel coverage;
- point-to-surface distance and pose error;
- temporal mask consistency and ID switches;
- event precision/recall, false alarms per simulated hour and onset delay;
- change-magnitude error;
- calibration, UNKNOWN/abstention coverage and risk-coverage curves;
- runtime, peak RAM/VRAM and model/checkpoint size.

Do not report one pooled score without per-condition breakdowns.

### 7.3 Data splits and leakage controls

Split by complete scene/building instance and generator seed, not by individual frames. Hold out material families, camera trajectories, lighting conditions and combinations of events. For open-set tests, withhold selected event types or event combinations from training and validation; keep their deterministic ground truth for test-only scoring.

## 8. Minimum reproducibility manifest

Every generated dataset release must contain:
- generator source revision and dependency lock;
- renderer and simulator versions;
- scene seed and parameter JSON;
- scene/event IDs and coordinate-frame conventions;
- image/video encoding settings and frame rate;
- ground-truth schema version and units;
- train/validation/test split manifest;
- file-level SHA-256 hashes;
- provenance and license records for all assets, textures, HDRIs, meshes and third-party components;
- generation command and environment details;
- known limitations and invalid/UNKNOWN rules.

No third-party asset may enter the benchmark until commercial-use and AI-training rights are verified. Prefer original procedural geometry and materials to avoid inherited asset restrictions.

## 9. Stage gates

| Stage | Required evidence | Current status |
|---|---|---|
| Scope and protocol | This protocol committed to a review branch | DOCUMENTED |
| Tool/model discovery | Official sources and preliminary license distinctions recorded | DISCOVERED / PRELIMINARY |
| Full license and provenance approval | Exact revisions, checkpoints, dependencies, data and asset rights | NOT YET VERIFIED |
| Generator implementation | Reproducible scene generator and schema validator | NOT IMPLEMENTED |
| Dataset generation | Actual image/video files, manifests and SHA-256 | NOT GENERATED |
| Ground-truth QA | Deterministic consistency checks and geometry/temporal invariants | NOT TESTED |
| Model integration | Pinned code/checkpoints and reproducible inference | NOT IMPLEMENTED |
| Training | Logged run, fixed splits, seed and checkpoint hashes | NOT STARTED |
| Testing | Independent test results and error analysis | NOT STARTED |
| Validation | External/physical evidence and independent review | NOT STARTED |
| Novelty Gate H02 | Claim-level prior-art/patent review and defensible contribution | HOLD |
| Q1 paper | Only after novelty and evidence gates pass | NOT STARTED |

## 10. Immediate implementation sequence

1. Approve the schema and deterministic scene factors.
2. Build a minimal original synthetic scene generator and renderer adapter; do not download models or datasets yet.
3. Generate a tiny smoke-test scene set only after runtime and license checks, with exact output files and hashes.
4. Validate label invariants: mask-to-geometry agreement, coordinate transforms, event-time consistency, surface-ID persistence and split isolation.
5. Only then evaluate a small model set: SAM 2.1 for video masks; one rights-cleared 3D model/checkpoint; one visual anomaly baseline; classical signal baselines.
6. Expand scenes and events only after the smoke test passes.

## 11. Explicit non-claims

This document does not claim:
- Novelty PASS or approval of a new canonical H02 title;
- an implemented or executed generator;
- any generated dataset, image or video file;
- a downloaded or approved model/checkpoint;
- training, test metrics, performance improvement or validation;
- detection of real biological mould, structural damage or building safety.

H02 remains at HIGH COLLISION / HOLD. This workstream is a research-design artifact and does not alter the canonical 12-topic registry.
