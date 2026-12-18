# PUI89 — Robotics Models, Datasets and Agentic Simulation Resources: 12-Topic Integration Map

**Version:** 0.1  
**Date:** 18 December 2026  
**Status:** DOCUMENTED / SCREENED — resource-to-topic mapping only. No resource is approved for download, installation, training or deployment by this document.  
**Canonical scope authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`  
**Research alignment authority:** `PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md`

## 1. Decision summary

The supplied robotics resources are added as a cross-topic technology and dataset screening layer. They do **not** create a seventh product, a thirteenth topic, or a reason to broaden or rename any canonical research question.

**Main finding:** most supplied VLA models and robot-manipulation datasets are not direct matches for the current 12 topics. The current portfolio is primarily perception, geometric estimation, sensor integrity, uncertainty, physics-guided event detection and hazard evidence—not robot action-policy learning. The resources should therefore be reused selectively as engineering references or secondary comparators, not forced into every topic.

**Highest-value integration:**
1. Use simulator-native geometry, physical state and deterministic sensor models as the primary automatic-GT path for topics where the canonical registry specifies simulation GT.
2. Screen Genesis World and MuJoCo/MuJoCo Playground as candidate simulation backends; choose per task only after checking feature coverage, licence, runtime and free local feasibility.
3. Treat Berkeley Agentic Robotics Toolkit (BART) as an architecture/reference candidate for Real2Sim, simulation-assisted agent workflows and evidence-producing engineering—not as a ready-made backend for all 12 topics. Its current public emphasis is manipulation, not quadruped locomotion, home sensing, luggage telemetry, road/water perception or two-wheel dynamics.
4. Keep SmolVLA as the first small VLA candidate **only if** a later, separately approved PUI89 task actually needs manipulation/action-policy experiments. No current canonical topic requires it as a primary model.
5. Do not download the large datasets or model checkpoints under the current zero-cost/no-purchase policy. File-level rights, provenance, privacy, origin/control, storage and compute feasibility must be screened first.

## 2. Topic-by-topic resource mapping

| Canonical topic | Useful integration from supplied resources | Dataset fit | Model / BART fit | Decision |
|---|---|---|---|---|
| **C01** Automatic Coconut Appearance-Group Classification under Visual Variations | Procedural rendering and controlled appearance/nuisance interventions; deterministic material parameters remain GT. | None of the six supplied robot datasets is a direct coconut-appearance dataset. Build a small procedural coconut scene/asset set instead. | VLA/action models and BART are not needed for this classification question. | **NO DIRECT FIT**; simulation/rendering only. |
| **C02** Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Use a simulator/render pipeline for calibrated camera poses, object transforms, depth/z-buffer, visibility and occlusion counterfactuals. | Supplied manipulation datasets are not direct coconut 3D-localization benchmarks. Do not treat their action demonstrations as localization GT. | BART Real2Sim could be explored only as a later workflow reference; its manipulation policy pipeline is outside the current localization scope. | **CONDITIONAL** simulator geometry; no VLA requirement. |
| **S01** Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | Genesis/MuJoCo candidate simulation for terrain meshes, contact/support state and declared quadruped configuration. | GR00T-X Embodiment Sim is a possible inspection candidate only if its actual robot/terrain/state fields match the declared quadruped experiment. Humanoid Everyday is a different embodiment and is not direct GT. | BART is manipulation-focused; do not assume it supports quadruped terrain locomotion. Supplied VLA models are not primary traversability estimators. | **CONDITIONAL** simulator first; dataset fit unverified. |
| **S02** Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | Simulation must expose synchronized body/IMU/joint/contact signals and controllable terrain excitation, system changes and injected sensor faults. | Humanoid Everyday contains potentially relevant sensor modalities (including IMU/joint-related streams) but is not a quadruped terrain/fault benchmark; inspect schema before any secondary use. Other listed manipulation datasets are weak matches. | BART/VLAs do not supply the required causal GT or fault schedule. | **CONDITIONAL** sensor-schema inspection only; synthetic dynamics GT remains primary. |
| **H01** Privacy-Preserving Identity-Free Occupancy Estimation | Synthetic room occupancy, agent geometry, visibility and sensor state; evaluate privacy leakage with a declared threat model. | No supplied dataset is a direct identity-free home occupancy benchmark. | VLA/action models and BART are not required; do not introduce identity recognition. | **NO DIRECT FIT**. |
| **H02** Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | Simulator event state, sensor response models, delay/drift/dropout/stuck-value injection and deterministic three-way evidence rules. | No supplied robot-manipulation dataset directly represents home hazards or the required fault/event GT. | VLA models and BART are not primary hazard evidence systems. | **NO DIRECT FIT**; create controlled synthetic sensor scenarios. |
| **N01** Luggage Handling-Event Reconstruction from Multimodal Sensor Data | Rigid-body simulation with payload/orientation, contact impulses, inertial signals, sensor transforms and deterministic event rules. | DROID/FineART/folding datasets are manipulation demonstrations, not luggage handling telemetry. Humanoid Everyday is not a luggage dataset. | VLA action policies are unnecessary; BART manipulation workflow is not luggage impact reconstruction. | **NO DIRECT FIT** among supplied datasets/models. |
| **N02** Privacy-Preserving Context-Aware Travel Environment Perception | Synthetic travel layouts, dynamic obstacles, camera motion, free-space geometry, occlusion and identity-leakage probes. | DROID or other indoor manipulation episodes may be considered only as weak visual-scene comparators after schema and rights review; they are not travel-scene GT. | Magma or a compact vision-language model could be an optional qualitative/secondary baseline only after task fit and licence review; not a required core model. | **CONDITIONAL** visual comparator only; no direct travel dataset. |
| **V01** Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | Road/water simulator or procedural geometry with road elevation, water surface, vehicle/camera pose, weather and explicit unobservable regions. | None of the six supplied robot datasets is a road/water hazard dataset. | VLA models and BART are not suitable primary tools for this topic. | **NO DIRECT FIT**. |
| **V02** Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | Generate independent sensor streams with known acquisition times, offsets, latency/jitter/dropout/drift, calibration state and world/vehicle GT. | Humanoid Everyday may offer a signal-processing reference for multimodal timestamps/sensors, but it is not vehicle data and cannot establish vehicle-risk GT. | VLA models/BART are not needed for asynchronous sensor-integrity evaluation. | **CONDITIONAL** methods reference only; synthetic vehicle streams remain primary. |
| **M01** Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | Procedural road profile, water surface, rider-view camera pose, local depth and two-wheel hazard-envelope parameters. | No supplied robot dataset directly matches rider-view floodwater geometry. | No VLA or BART fit. | **NO DIRECT FIT**. |
| **M02** Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | Two-wheel dynamics simulation with pose/velocity/contact state, rider inputs, disturbance schedules, parameter shifts and injected sensor faults. | Supplied humanoid/manipulation datasets are not two-wheel dynamics GT. | VLA models and BART are not primary tools for stability anomaly detection. | **NO DIRECT FIT**. |

### Mapping interpretation

- “No direct fit” is a valid screening outcome; it is not a failure to use a resource.
- A weak or secondary comparator must never replace the topic's independently defined automatic GT.
- A dataset from a different embodiment or domain may support a clearly labelled transfer/generalization experiment only after task schema, rights and split integrity are verified.
- Do not add manipulation/action-policy learning to a topic unless a separate G1/G2 review demonstrates that it is necessary and does not alter the canonical research question.

## 3. Simulation and agentic engineering frameworks

### Genesis World

**Screening status: CONDITIONAL candidate.** Potentially useful for physics-based scene generation, articulated bodies, contact and synthetic state/observation generation. Before selection, verify the exact current revision, supported sensors/robots, physics fidelity for each topic, licence and transitive dependencies, hardware requirements, reproducibility and whether a useful CPU/free-local path exists. No installation or execution is claimed.

### MuJoCo and MuJoCo Playground

**Screening status: CONDITIONAL candidate.** MuJoCo is a candidate for controlled rigid-body and articulated dynamics, especially where contact, robot configuration, terrain and two-wheel dynamics are central. Playground examples may accelerate prototyping, but each example's robot asset, task definition, licence and dependencies must be screened separately. Do not infer that an example's task or robot is validated for PUI89.

### Berkeley Agentic Robotics Toolkit (BART)

**Official resources:**
- Repository: https://github.com/BerkeleyAutomation/Berkeley-Agentic-Robotics-Toolkit
- Project page: https://berkeleyautomation.github.io/agentic-robotics/

**Screening status: CONDITIONAL / REFERENCE ARCHITECTURE.** Publicly described components include RoboSimStudio/Real2Sim, Graph-as-Policy, open-robot-skills, agentic self-learning, ARISE Harness, Agentic Data Curation and VABAR. The public project describes a workflow from demonstration/video to simulation and policy refinement, with ROS 2 export for later physical rollout. This is a useful pattern for an agentic engineering workflow, but it is not equivalent to a validated PUI89 research pipeline.

Important constraints:
- Public project material describes the toolkit as beta/under construction; some components or research work may be incomplete or not publicly released.
- The project is currently manipulation-oriented. Do not claim direct support for S01/S02 quadruped locomotion, H01/H02 home hazards, N01 luggage telemetry, V01/V02 vehicle perception/fusion or M01/M02 two-wheel dynamics without task-specific evidence.
- Module licences differ (public README lists Apache-2.0 for several modules and MIT for ARISE Harness and Agentic Data Curation); check the exact module and revision. Simulator, model, robot asset and dataset licences remain separate.
- Published setup requirements include Linux x86-64/aarch64, NVIDIA Turing-or-newer GPU, driver R580+ and CUDA 13. This is a material feasibility blocker for a zero-cost/free-compute workflow unless an already available compatible environment is independently verified.
- A free/open-source toolkit does not make a third-party coding-agent subscription, API, GPU, cloud runtime or asset free.
- Do not install, download or execute BART until the dependency, origin/control, hardware and zero-cost gates pass.

**PUI89 integration decision:** reuse the architecture ideas—task decomposition, simulator-backed iteration, agent harnesses, structured evidence and explicit approval gates—without adopting its manipulation-specific policy stack as a default dependency.

## 4. Supplied VLA / agent model screening

| Model | Initial screen | Relevance to canonical 12 | Gate / caveat |
|---|---|---|---|
| `lerobot/pi05_base` | **HOLD** | No current topic needs a general manipulation VLA. | Gemma-labelled model terms and checkpoint/implementation constraints require exact review; large checkpoint (~14.5 GB reported). |
| `nvidia/GR00T-N1.7-3B` | **CONDITIONAL / HOLD** | Possible future embodiment/action-policy research, not a primary model for current 12 topics. | NVIDIA Open Model License and all dependencies/assets must be reviewed; checkpoint ~6.93 GB reported. |
| `lerobot/smolvla_base` | **FIRST VLA CANDIDATE, CONDITIONAL** | Only if a separately approved manipulation/action-policy task is added in future; not required by current canonical topics. | Apache-2.0 model card; reported checkpoint ~907 MB. Verify implementation, dependencies and commercial-use scope before use. |
| `openvla/openvla-7b` | **CONDITIONAL / HOLD** | No direct current-topic requirement. | Model card MIT does not remove inherited Llama-2 Community License obligations; large 7B runtime requirements. |
| `allenai/MolmoAct2` | **HOLD — LICENCE CHECK REQUIRED** | No direct current-topic requirement. | Action-reasoning/VLA relevance is future-facing; exact checkpoint, code, data and weight licence must be verified. |
| `PerceptronAI/Isaac-0.5` | **HOLD** | No direct current-topic requirement. | Reported 36B-parameter model is not a realistic first zero-cost trial; inspect full licence and hardware requirements. |
| `microsoft/Magma-8B` | **CONDITIONAL COMPARATOR** | At most an optional vision-language/agent baseline for a future N02 perception study after a precise task definition. | MIT-labelled model; verify all upstream components, weights, runtime and whether it actually addresses the frozen task. Not assumed to be a robot action policy. |
| `openbmb/MiniCPM-RobotManip` | **REJECT under current origin policy** | No current-topic requirement. | China-origin/control model/weights conflict with PUI89's technology-origin exclusion, irrespective of a permissive code licence. |

**Model rule:** no model prediction is ground truth. Model outputs may be evaluated as predictions against simulator/physics/sensor GT only. Model training, fine-tuning and checkpoint download remain NOT APPROVED / NOT EXECUTED.

## 5. Supplied dataset screening

| Dataset | Reported size / licence from initial screen | Best possible topic relation | Initial decision |
|---|---|---|---|
| `lerobot/droid_1.0.1` | ~415 GB; Apache-2.0 | Weak visual/manipulation comparator for C02 or N02 only if schema supports the exact secondary test. | **HOLD** — storage, provenance, privacy, task mismatch and file-level rights review. |
| `lerobot/FineART` | ~1.86 TB; CC-BY-4.0 | Manipulation reference only; no direct canonical topic match. | **HOLD** — size alone conflicts with practical zero-cost constraints; inspect attribution and individual assets. |
| `nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim` | ~66.2 GB; CC-BY-4.0 | Possible S01 inspection candidate if terrain, embodiment and simulator-state fields genuinely match. | **CONDITIONAL / HOLD** — verify robot embodiment, terrain coverage, state fields, assets and per-file terms. |
| `USC-PSI-Lab/humanoid-everyday` | ~935 GB; Apache-2.0 | S02 or V02 sensor-schema/methods reference only; not quadruped or vehicle GT. | **HOLD** — very large; schema and sensor timestamp details must be inspected first. |
| `unitreerobotics/G1_Dex1_Fold_Clothes` | ~65.6 GB; Apache-2.0 | No direct canonical topic match; manipulation benchmark only. | **CONDITIONAL / HOLD** — China-origin raw dataset content may be considered under the data policy, but Unitree hardware, model, SDK and platform dependencies remain excluded. |
| `lerobot/high_quality_folding` | ~90.2 GB; Apache-2.0 | No direct canonical topic match; manipulation benchmark only. | **HOLD** — task mismatch and storage/rights review. |

Dataset metadata and repository-level licence labels are preliminary screening signals, not file-level rights approval. Confirm the exact version, data files, annotations, media rights, privacy, provenance, SHA-256, commercial use and AI-training rights before any file enters an approved dataset manifest.

**Demonstration-data boundary:** human-operated demonstrations and action trajectories are behaviour records, not independent physical ground truth. They must not be converted into PUI89 labels, pseudo-labels or human annotations. If separately approved for a policy-learning experiment, preserve them in a distinct demonstration/action-data category and never mix them with simulator/physics/sensor GT.

## 6. Shared technical architecture for the 12 topics

Use this topic-neutral architecture only where the topic's own protocol requires simulation:

1. **Canonical research question and protocol** — immutable topic ID, frozen scope and explicit stop conditions.
2. **Scene / dynamics generator** — Genesis, MuJoCo or a deterministic procedural generator selected per task.
3. **State and sensor ground truth** — simulator geometry, physical state, contact, timestamps, calibration and deterministic fault/event schedules.
4. **Sensor/render adapters** — RGB, depth, LiDAR, IMU, joint, contact or other modalities only when specified by that topic.
5. **AI candidate adapter** — optional perception or VLA model; never writes GT.
6. **Evaluation harness** — episode/configuration-disjoint splits, baselines, counterfactuals, uncertainty, abstention and worst-condition reporting.
7. **Evidence gate** — provenance, rights, hashes, configuration, code revision, logs, test result and independent validation state.
8. **Human approval gate** — approval for rights, installation, resource use and any physical experiment; no autonomous deployment.

The simulator is a source of synthetic labels only within its declared physics and sensor assumptions. Report simulator limitations and domain gap. Synthetic results are not physical validation.

## 7. Mandatory approval gates

Before a resource can move beyond SCREENED:

- **Rights:** exact model/code/dataset/module/asset licence; commercial-use and AI-training permissions; attribution and redistribution obligations.
- **Provenance:** upstream owner, exact revision, source URL, dependency tree, model lineage and asset origin.
- **Origin/control:** reject China-origin or China-controlled hardware, sensors, robot platforms, compute, model weights, cloud/infrastructure and platform dependencies under PUI89 policy. Raw data/media from China may be considered only under the separate data-rights/privacy gate.
- **Privacy:** personal data, faces, voices, identifiable homes/locations, consent and retention review.
- **Integrity:** SHA-256 for every approved downloaded file; immutable manifest and version pinning.
- **Feasibility:** no paid API, paid cloud/GPU, subscription, purchase or unapproved external compute; verify local/free runtime before selection.
- **Research validity:** task/domain match, no label leakage, no human annotation, no pseudo-labels, and no model-generated GT.
- **Execution evidence:** installation, download, training, tests and validation are each recorded only after actually performed.

## 8. Current status and next permitted work

| Work item | Status |
|---|---|
| Resource-to-topic mapping | **DOCUMENTED** |
| Canonical topic names/scopes changed | **NO — unchanged** |
| BART / Genesis / MuJoCo execution | **NOT YET VERIFIED** |
| Model downloads or training | **NOT APPROVED / NOT EXECUTED** |
| Dataset downloads | **NOT APPROVED / NOT EXECUTED** |
| File-level rights and SHA-256 manifests | **PENDING** |
| Novelty clearance (G1) | **HOLD for all 12**, per canonical registry |
| Physical validation | **NOT YET VERIFIED** |

Next work should be a metadata-only, file-level rights and schema screen of the smallest potentially relevant resources. Do not start with bulk downloads. If none of the listed manipulation resources matches a canonical research question, record NO DIRECT FIT and proceed with procedural/simulator-native synthetic GT instead.

---

**Change-control note:** This document is a companion resource map. It does not override the canonical registry, alignment matrix, topic protocols or novelty review. Any proposed change to a topic's question, GT, method or evaluation requires a separate recorded G1/G2 review.
