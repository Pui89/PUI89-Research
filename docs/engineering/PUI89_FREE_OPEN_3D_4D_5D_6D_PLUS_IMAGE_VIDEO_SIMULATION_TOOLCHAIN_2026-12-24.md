# PUI89 Free/Open 3D–6D+ Image, Video & Simulation Toolchain

**Date:** 24 December 2026  
**Scope:** Six active PUI89 products and the canonical 12 research topics.  
**Status:** DOCUMENTED / tool-admission and capability plan. This document does not claim that every tool is installed, every generator is implemented, or any simulation/training/validation has passed.

## 1. Objective and non-negotiable constraints

Build a durable, zero-cost-first, locally runnable toolchain for producing editable 3D assets, synthetic images, synthetic videos, geometry, sensor streams, simulator-derived ground truth and reproducible evaluation across all 12 topics.

- Prefer free/open-source software that can be downloaded and run locally without subscription, API key, hosted GPU, paid cloud or recurring service.
- Prefer official project releases, source repositories, offline workflows, open interchange formats and reproducible environment manifests.
- “Free forever” is a goal for software freedom and local self-hosting, not a warranty that a project, website, binary, dependency, hosting service or future release will remain available forever.
- No cloud service, free-tier quota, Colab, Drive, hosted notebook or online generator is a critical dependency.
- Do not use GitHub Actions or Codespaces as a compute requirement.
- Check the exact version, license, dependency licenses, commercial-use terms, origin/control, security status, hardware requirements and asset/model/data rights before admitting any component.
- Software license does not grant rights to downloaded textures, CAD models, HDRIs, fonts, pretrained weights, datasets or other third-party assets.
- Use synthetic-first data. Ground truth must come from simulator state, known geometry/transforms, physics, deterministic measurements or independently calibrated instruments—not AI predictions, pseudo-labels or manual label correction.
- Keep simulator oracle state separate from model inputs; run leakage audits and preserve UNKNOWN/abstain for unobservable or conflicting evidence.

## 2. PUI89 convention for 3D, 4D, 5D and 6D+

These are PUI89 capability profiles, not universal scientific definitions of dimensionality and not a journal quality score. Papers must define their state variables and axes explicitly.

| Profile | PUI89 meaning | Required outputs |
|---|---|---|
| **3D** | Spatial geometry and object/world coordinates | Editable geometry or point cloud, coordinate frames, units, camera calibration, depth/pose/shape where relevant |
| **4D** | 3D plus time and motion | Time-indexed frames/states, trajectories, event boundaries, velocity/acceleration or temporal labels |
| **5D** | 4D plus physical/environmental state | Relevant material, force/contact, thermal, fluid, energy, terrain or operating-condition variables; explicit model assumptions |
| **6D** | 5D plus multimodal sensing and reliability state | Sensor synchronization/calibration, noise/dropout/fault modes, uncertainty, confidence/abstention and evidence provenance |

**6D is the highest default profile in this media/simulation plan, not a hard ceiling.** Extend to 7D+ only when a research question requires a distinct, measurable state family (for example lifecycle, manufacturing, human factors or cybersecurity). Keep these extra engineering concerns in the extensible D01–D19+ domain registry; do not invent extra axes for appearance.

**Important distinction:** “3D–6D capability profile” is not the same as “D01–D19 engineering-domain count.” The former describes the fidelity/content of a research representation; the latter is the engineering governance taxonomy.

## 3. Free/open-source candidate toolchain

Admission remains conditional on per-version checks. Use local installation and offline operation where possible.

| Tool | Primary role | Image/video/3D capability | Best-fit use |
|---|---|---|---|
| Blender | 3D authoring, procedural scenes, materials, animation, rendering | Editable meshes/assemblies, RGB renders, animation/video, camera and scene metadata | Shared scene and asset backbone for all topics |
| BlenderProc | Procedural synthetic-data pipeline around Blender | RGB, stereo, depth, normals, segmentation, camera poses, annotation exports and sequences | C01/C02 and visual datasets across topics |
| Kubric | Synthetic visual data and video generation | Multi-object video, segmentation/depth/flow-style annotations subject to configured renderer and pipeline | Temporal perception, occlusion, event and motion datasets |
| FreeCAD | Parametric CAD and engineering geometry | Editable parts, assemblies and technical geometry; render/export through supported workflow | Product geometry, fixtures, sensors and CAD-derived GT |
| Open3D | 3D data processing | Point clouds, meshes, registration, reconstruction and geometry metrics | C02, depth/geometry evaluation, 3D validation |
| OpenCV | Computer vision and video processing | Image/video transforms, calibration, tracking, optical flow and evaluation utilities | Shared image/video processing |
| FFmpeg | Media encoding and transformation | Frame sequences, codecs, muxing, metadata and reproducible video assembly | All video pipelines |
| Gazebo | Robot and environment simulation | Time-stepped robot/world simulation, sensor streams and physics plugins | S01/S02, H02, N01, V01/V02, M01/M02 as justified |
| MuJoCo | Multibody/contact dynamics | Joint, contact, force and motion state; scripted trajectories | S01/S02, N01, M02 |
| OpenFOAM | Computational fluid dynamics and heat transfer | Fluid/thermal fields and simulation-derived time series; visualization may use separate tools | N02, V01, M01, conditional S01 |
| Project Chrono | Physics-based dynamics and vehicle/terrain simulation | Multibody, vehicle/terrain and contact simulation | S01, S02, V01, M02 when needed |
| ROS 2 | Robotics middleware and message/time integration | Sensor and state streams, timestamped interfaces, recorded/replayed data | Integration layer, not a renderer or ground-truth authority |

Official entry points:
- Blender: https://www.blender.org/
- BlenderProc: https://github.com/DLR-RM/BlenderProc
- Kubric: https://github.com/google-research/kubric
- FreeCAD: https://www.freecad.org/
- Open3D: https://www.open3d.org/
- OpenCV: https://opencv.org/
- FFmpeg: https://ffmpeg.org/
- Gazebo: https://gazebosim.org/
- MuJoCo: https://mujoco.org/
- OpenFOAM Foundation: https://openfoam.org/
- Project Chrono: https://projectchrono.org/
- ROS 2: https://docs.ros.org/

License examples to verify against the exact release and dependencies: Blender is GPL; BlenderProc is GPL-3.0; Kubric and MuJoCo publish Apache-2.0 licenses; OpenCV 4.5+ is Apache-2.0; OpenFOAM Foundation software is GPL; FFmpeg is primarily LGPL with optional GPL components. Do not combine components or redistribute binaries without reviewing the applicable license obligations. Official license references: Blender https://www.blender.org/about/license/ ; BlenderProc https://github.com/DLR-RM/BlenderProc ; Kubric https://github.com/google-research/kubric ; MuJoCo https://github.com/google-deepmind/mujoco ; OpenCV https://opencv.org/license/ ; OpenFOAM https://openfoam.org/licence/ ; FFmpeg https://ffmpeg.org/legal.html .

## 4. Twelve-topic capability targets and tool assignments

The levels below are target ceilings for the topic's justified research scope, not proof that each pipeline is implemented. Lower levels must remain usable; do not force 6D if it adds no scientific value.

| Topic | 3D–6D target | Primary free/open tools | Synthetic outputs and GT authority |
|---|---|---|---|
| C01 Coconut appearance-group classification | 3D–4D | Blender, BlenderProc, OpenCV, FFmpeg | Controlled 3D fruit/lighting/camera variation; RGB and masks; GT from object/material/class parameters and deterministic scene metadata |
| C02 Occlusion-aware 3D coconut localization | 3D–5D | Blender, BlenderProc, Open3D, OpenCV | Multi-view occlusion, depth, pose, point clouds; GT from known transforms, geometry and camera calibration |
| S01 Robot-conditioned terrain traversability | 3D–5D | Blender, Gazebo, MuJoCo, Project Chrono | Terrain geometry, robot pose/contact/motion and traversability scenarios; GT from terrain map and simulator dynamics, with uncertainty |
| S02 Terrain-induced vibration vs robot anomalies | 4D–6D | Gazebo, MuJoCo, Project Chrono, Blender, Python/OpenCV | Time-series vibration plus synchronized motion and injected fault cases; GT from independently parameterized terrain/robot fault causes and simulator state |
| H01 Privacy-preserving identity-free occupancy | 3D–4D | Blender, BlenderProc, Kubric, OpenCV | Anonymous occupancy shapes/trajectories, occlusion and temporal transitions; no face identity or biometric labels; GT from actor positions and occupancy geometry |
| H02 Sensor-fault-aware multimodal home hazards | 4D–6D | Blender, BlenderProc, Gazebo, OpenCV, FFmpeg | Time-aligned visual/environmental/sensor events, dropout/noise/stuck/bias faults; GT from scenario event schedule and independent simulator channels |
| N01 Luggage handling-event reconstruction | 3D–5D | Blender, Kubric, MuJoCo, OpenCV | Luggage pose, contact, motion, handling event sequences; GT from rigid-body transforms, contact and event state |
| N02 Thermal residual cooling degradation and energy-aware control | 4D–6D | Blender, OpenFOAM, Python, OpenCV/FFmpeg | Thermal/airflow/power time series, controlled degradation and sensor faults; GT from solver state and defined thermal/electrical model; novelty remains separately gated |
| V01 Vehicle-centric road/water hazard perception | 3D–5D | Blender, BlenderProc, Kubric, OpenFOAM, OpenCV | Road/water scenes, depth, vehicle motion and fluid scenarios; GT from scene geometry, water-surface/solver state and camera calibration |
| V02 Asynchronous multimodal vehicle risk with fault-aware abstention | 4D–6D | Blender, Kubric, Gazebo where useful, OpenCV, FFmpeg, Python | Timestamped asynchronous sensor streams, delay/dropout/fault cases, risk and UNKNOWN decisions; GT from scenario state and independent event schedule |
| M01 Rider-view floodwater depth and two-wheel hazard | 3D–5D | Blender, BlenderProc, OpenFOAM, OpenCV | Rider-view camera geometry, water surface/depth, road geometry and flow scenarios; GT from known geometry and solver state |
| M02 Physics-guided two-wheel stability anomaly under sensor faults | 4D–6D | MuJoCo, Gazebo, Project Chrono, Blender, Python | Vehicle/rider dynamics, contact, stability state and injected sensor faults; GT from physics state and fault injection configuration |

## 5. Shared image/video dataset contract

Every generated sample or sequence must include:
- immutable sample/sequence ID, topic ID, scenario ID, scene ID and split group;
- tool and exact version, scene/config hash, source commit, seed and run ID;
- camera intrinsics/extrinsics, coordinate frames, units, timestamps and frame rate;
- image/video hashes, resolution, codec, color space and transformations;
- GT source and field-level provenance, separate from model-input channels;
- rights/license manifest for every third-party asset, texture, HDRI, model, font or source dataset;
- generation parameters, environment conditions, sensor model, noise/fault profile and simulator version;
- split assignment by scene/scenario/group to prevent adjacent frames or near-identical renders leaking across train/validation/test;
- integrity checks, missing/invalid-value checks, plausibility bounds, uncertainty and UNKNOWN cases;
- resource record (CPU/GPU/RAM/VRAM/disk/time) and reproducibility instructions.

Recommended outputs: PNG/EXR for images and depth where appropriate; lossless or explicitly documented video for source sequences; JSON/JSONL metadata; PLY/OBJ/glTF for geometry as appropriate; CSV/Parquet for time series; SHA-256 manifest. Format choice must preserve numeric precision for depth/flow/physics values—do not store scientific GT only as lossy display video.

## 6. Local-first execution strategy

Target the currently documented development laptop class (16 GB RAM, 4 GB VRAM) conservatively:
1. Start CPU-first with tiny scenes, low resolution, short clips and one active simulator.
2. Use Blender headless rendering and procedural generation; do not assume GPU rendering is faster or available.
3. Generate small deterministic smoke datasets first; measure memory, VRAM, disk and runtime.
4. Limit global parallelism; avoid nested worker pools and simultaneous heavy CFD/robotics jobs.
5. Cache immutable assets and intermediate outputs; keep generated datasets outside Git history unless tiny fixtures.
6. Run unit, schema, integrity, leakage and regression tests before increasing scene count.
7. Scale only when measured resource headroom permits. No paid compute is required by this architecture.

## 7. Admission gates and evidence status

A candidate tool moves through: DISCOVERED → LICENSE_SCREENED → SECURITY/ORIGIN_SCREENED → COMPATIBILITY_TESTED → APPROVED → IMPLEMENTED → TESTED. Record rejected or conditional tools and reasons.

A topic's 3D/4D/5D/6D target becomes IMPLEMENTED only after its generator, schema and tests exist. It becomes TESTED only with actual run logs and reproducible artifacts. It becomes VALIDATED only with independent evidence appropriate to the claim. A tool being free or installed does not establish scientific validity.

## 8. Current status

| Item | Status |
|---|---|
| Free/open local-first architecture | DOCUMENTED |
| 3D–6D+ PUI89 capability convention | DOCUMENTED |
| 12-topic tool mapping | DOCUMENTED |
| Exact release/license/dependency admission for every candidate | NOT YET VERIFIED |
| Installation on target laptop | NOT YET VERIFIED |
| 12 image/video generators | NOT YET VERIFIED |
| 3D–6D simulator integration | NOT YET VERIFIED |
| Dataset generation and automatic GT tests | NOT YET VERIFIED |
| Training, benchmark and physical validation | NOT YET VERIFIED |

**Release rule:** Never describe the full 12-topic 3D–6D+ toolchain as implemented until the corresponding per-topic generators, tests and evidence artifacts have actually passed.
