# PUI89 Zero-Cost Physical AI Research Stack
**Date:** 2026-12-16  
**Status:** DOCUMENTED / PROPOSED INSTALLATION PLAN — NOT INSTALLED, NOT TESTED  
**Scope:** Shared AI Core supporting the six PUI89 products and all 12 research topics.

## 1. Objective

Establish a modular, offline-capable, zero-cost-first research environment for:

- synthetic and physics-grounded automatic ground truth;
- visual, temporal, depth, point-cloud and multimodal research;
- robotics and product-environment simulation;
- world-state prediction, uncertainty and counterfactual evaluation;
- automated software, data and security verification;
- reproducible experiments and resource-aware model evaluation.

This is research infrastructure, not a seventh product and not a claim that any physical product is built or validated.

## 2. Non-negotiable resource policy

1. No paid API, subscription, cloud GPU, hosted compute, paid dataset or purchase.
2. Prefer local/offline execution and genuinely free software.
3. A free download is not automatically approved for commercial use or AI training.
4. Dataset files require item-level license and AI-training-rights review, provenance, privacy screening, source/origin records and SHA-256 before use.
5. Worldwide-origin images, videos and datasets, including China-origin data, may be discovered and considered only after those file-level checks.
6. Exclude China-origin or China-controlled AI models/weights, hardware, sensors, robotics components, compute, cloud, infrastructure and platform dependencies under the current PUI89 policy.
7. No human annotation and no pseudo-labels. Ground truth may come only from synthetic scene geometry, simulator state, physics, measured sensors, deterministic rules and verified metadata. Unsupported values remain UNKNOWN. AI predictions are never ground truth.
8. No automatic installation, download of model weights, training, Actions execution, deployment, merge or hardware actuation is authorized by this document.
9. Preserve licenses, versions, hashes, provenance, environment manifests and test evidence.
10. Mark each item PROPOSED, DISCOVERED, SCREENED, APPROVED, IMPLEMENTED, TESTED or VALIDATED accurately. Do not promote status without evidence.

## 3. Proposed stack

| Layer | Candidate | Purpose | Decision |
|---|---|---|---|
| Core runtime | Python 3.11 (64-bit) | Reproducible research environment | CHECK existing first |
| Numerics | NumPy, SciPy | Geometry, signal processing, physics calculations | ADD to project venv |
| Vision | OpenCV | Image/video processing | ADD to project venv |
| 3D | Open3D | Depth, point clouds, geometry and LiDAR workflows | ADD to project venv |
| Physics | MuJoCo | Rigid-body/contact/dynamics simulation | ADD to project venv |
| Robotics simulator | Webots | Robot and sensor simulation on Windows | SCREEN then optional desktop install |
| ML baselines | scikit-learn | Classical baselines and metrics | ADD to project venv |
| Deep learning | PyTorch | Model research where hardware permits | SEPARATE compatibility gate |
| Tests | pytest | Automated unit/integration tests | ADD to project venv |
| Code quality | Ruff | Linting and formatting | ADD to project venv |
| Dependency security | pip-audit | Python dependency vulnerability audit | ADD to project venv |
| General security scanner | Trivy | Repository/container/filesystem security scanning | OPTIONAL, separate install |
| Dataset versioning | DVC | Dataset metadata and reproducibility | SCREEN; no paid remote |
| Robotics middleware | ROS 2 | Robot messaging and integration | LATER; WSL2/Linux environment decision required |
| 3D authoring | Blender | Synthetic scene assets | OPTIONAL, later |
| Vehicle simulator | CARLA | Road/vehicle scenarios | RESEARCH ONLY for current laptop; do not install now |
| Large robotics simulation | NVIDIA Isaac Sim | Advanced robotics simulation | DO NOT INSTALL on current 4 GB VRAM laptop |

Candidate software is not automatically approved: review each release, license, dependencies, supported OS, origin/control and resource footprint before approval. Use official upstream sources only.

## 4. Windows 11 installation sequence

### Stage A — inspect before changing the machine

Run in PowerShell:

```powershell
Write-Host "=== PUI89 SYSTEM INVENTORY ==="
py -0p
python --version
git --version
nvidia-smi
Get-PSDrive -PSProvider FileSystem |
  Select-Object Name,@{Name="FreeGB";Expression={[math]::Round($_.Free/1GB,1)}}
```

If a command is unavailable, record NOT INSTALLED rather than installing automatically. Check available disk space and existing Python environments first.

### Stage B — create an isolated environment

From the PUI89-Research repository root, after confirming Python 3.11 is installed:

```powershell
py -3.11 -m venv .venv-pui89
.\.venv-pui89\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

If PowerShell blocks activation, use the venv interpreter directly:
`\.venv-pui89\Scripts\python.exe`.

### Stage C — install lightweight research foundations

Only after Stage A confirms Python 3.11 and the user chooses to proceed:

```powershell
python -m pip install numpy scipy opencv-python open3d mujoco scikit-learn
python -m pip install pytest ruff pip-audit
```

Do not install these globally. Keep them in the isolated project environment. Capture the actual installed versions and a dependency lock/freeze after successful installation.

### Stage D — optional desktop simulator

Webots is a separate desktop application, not a pip dependency. Download only from the official Cyberbotics website or official Cyberbotics GitHub release. Check the release version, installer signature/hash when published, Windows compatibility and license before running the installer. Installation requires the user's own action and may require administrator permission. Start with a small sample world and low rendering settings.

### Stage E — separate compatibility gates

- PyTorch: inspect GPU driver/CUDA compatibility first. The previously recorded laptop GPU has 4 GB VRAM, so start with CPU or small models and avoid assuming large-model training is feasible.
- ROS 2: do not mix a Linux-targeted ROS 2 installation into native Windows Python. Evaluate a supported WSL2/Linux setup separately.
- Trivy, DVC and Blender: optional tools; add only when a specific workflow requires them.
- CARLA and Isaac Sim: do not install on the currently recorded laptop configuration.

## 5. Twelve-topic coverage

| Topic | Product | Stack capabilities |
|---|---|---|
| C01 | Coconut Harvest AI | OpenCV, temporal analysis, synthetic appearance GT, uncertainty |
| C02 | Coconut Harvest AI | Open3D, multi-view geometry, 3D localization |
| S01 | PUI89 Sentinel | Webots/MuJoCo, terrain geometry, traversability simulation |
| S02 | PUI89 Sentinel | SciPy signal processing, sensor fusion, anomaly evaluation |
| H01 | AI HOME | OpenCV, privacy-aware processing, temporal event evaluation |
| H02 | AI HOME | Sensor time-series, SciPy, predictive risk baselines |
| N01 | AI NOMAD | Webots, localization, trajectory and collision simulation |
| N02 | AI NOMAD | Privacy-aware event processing, anomaly baselines |
| V01 | PUI89 AI Global SUV | Synthetic road/flood scenarios, geometry, risk estimation |
| V02 | PUI89 AI Global SUV | Sensor fusion, constrained decision and safety tests |
| M01 | AI Step-Through Scooter | Physics simulation, energy-model experiments |
| M02 | AI Step-Through Scooter | Water/surface scenario simulation, uncertainty and risk |

## 6. Shared research capabilities to implement

1. Synthetic scenario generator with deterministic seeds and reproducible manifests.
2. Automatic ground-truth generator from simulator state, geometry, physics and measurements.
3. Explicit label provenance and UNKNOWN handling.
4. Counterfactual scenario generation and controlled perturbation tests.
5. Multimodal timestamp alignment, calibration metadata and coordinate-frame checks.
6. World-state and temporal prediction baselines.
7. Uncertainty calibration, abstention and out-of-distribution evaluation.
8. Cross-modal ablation and sensor-failure evaluation.
9. Sim-to-real gap measurement when independently collected physical data becomes available.
10. Model benchmark reporting for quality, latency, memory and energy where measurable.
11. Software bill of materials, license review and vulnerability scanning.
12. Independent evaluation and evidence-based release gates.

## 7. Model and data origin controls

Maintain an origin/license record for each dataset, software package, model architecture, model weight, simulator asset, hardware component and external service. Separate architecture study from weight adoption. China-origin papers and dataset records may be studied; China-origin/control models and weights, hardware, sensors, robotics, compute, cloud and infrastructure remain excluded under the current policy. Do not infer origin from a model name alone: record developer, controlling organization, hosting, supply chain and provenance evidence.

## 8. Acceptance tests and evidence

A setup is not complete merely because installation commands were written.

- [ ] Python version and architecture verified.
- [ ] Isolated environment created.
- [ ] Package installation completed without unresolved errors.
- [ ] Actual package versions captured.
- [ ] `pytest` smoke test passed.
- [ ] `ruff` check executed and result recorded.
- [ ] `pip-audit` executed and findings triaged.
- [ ] Open3D point-cloud smoke test executed.
- [ ] MuJoCo sample simulation executed.
- [ ] Webots sample world executed, if installed.
- [ ] GPU/CPU memory and runtime measured for each experiment.
- [ ] Dataset and model rights/origin checks completed before any training.

Until the relevant evidence exists, status remains NOT YET VERIFIED. No training, physical validation, deployment or product readiness is implied.

## 9. Immediate next action

Run only the read-only Stage A system inventory first. Use its output to avoid duplicate installs, identify Python/GPU compatibility and select a safe installation subset. Do not execute the package installation block until that check is reviewed.
