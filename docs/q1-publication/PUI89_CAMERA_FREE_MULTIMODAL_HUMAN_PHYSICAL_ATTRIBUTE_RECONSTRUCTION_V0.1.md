# Camera-Free Multimodal Human Physical Attribute Reconstruction

**PUI89 research proposal and synthetic prototype specification**  
**Version:** 0.2 · **Date:** 20 December 2026  
**Status:** PROPOSED / DOCUMENTED; synthetic generator implementation follows in a separate file. No training, sensor capture, physical validation, novelty clearance or publication readiness is claimed. A separate prior-art review (PUI89-XP-03) has identified direct 2026 mmWave body-shape, anthropometric and body-composition work; broad novelty claims are therefore rejected.

## 1. Research objective

Study whether synchronized, non-image radio-frequency observations can support estimates of anonymous human geometry and motion:

- 3D body surface/shape descriptors and articulated pose;
- height and selected body-dimension estimates;
- movement trajectory, velocity and temporal event reconstruction;
- exploratory mass/weight estimation, reported only as a low-confidence research target until independently validated.

The system must not ingest RGB, depth-camera images, video, face data, voice, identity labels or persistent cross-session identifiers. It must not infer sex, gender identity, ethnicity, health diagnosis or other sensitive identity attributes. The output is an anonymous geometric/physical estimate with uncertainty, not identification.

## 2. Sensor modalities

1. **Wi-Fi CSI:** complex channel observations (amplitude/phase by subcarrier and time); sensitive to multipath, environment, device placement and hardware.
2. **mmWave FMCW radar:** range-angle-Doppler observations or point clouds; supports spatial/motion evidence but has sparsity, multipath and occlusion limitations.
3. **UWB radar/ranging:** range/time-of-flight or impulse-response features; supports distance and motion evidence, with resolution and hardware constraints.

Sensor timestamps, coordinate frames, calibration, missingness and hardware provenance must be explicit. Fusion must be compared against each modality alone; no modality is assumed universally superior.

## 3. Strict no-image / no-human-annotation policy

- No camera, RGB, depth-camera image, video or image-derived pseudo-label is permitted as model input or ground truth.
- No human annotation, manual label correction, expert-drawn skeletons, manual segmentation, pseudo-labels, or AI-generated labels.
- Synthetic ground truth may come only from deterministic procedural geometry, simulator state, physics equations, sensor transforms, known trajectories and versioned rules.
- Real-world physical measurements, if ever approved, must be a separate evidence track, instrument-derived, consented, rights-cleared and never silently mixed with synthetic GT.
- Unsupported or unobservable attributes must be UNKNOWN / abstain.

## 4. Ground-truth definitions and limitations

| Target | Synthetic ground truth | Important limitation |
|---|---|---|
| Height | Known procedural body geometry in metres | Synthetic geometry does not prove real-person height accuracy |
| Body shape | Parametric segment dimensions, surface/volume descriptors | Does not imply biological or medical interpretation |
| Pose / motion | Known joint transforms, trajectory, velocity and time | Simulator dynamics may not represent natural human motion |
| Weight / mass | Declared synthetic mass parameter and density assumptions | RF does not directly weigh a person; this is an exploratory, potentially non-identifiable inverse problem |
| Sex / gender | **Not a target** | Not inferred from RF/body shape |

Mass estimation must be gated behind identifiability experiments: compare models with and without height/body-shape priors, vary density and clothing/payload assumptions, test multiple people with near-identical geometry but different mass, and quantify when the signal cannot distinguish them. If the signal does not support mass, report UNKNOWN rather than a fabricated value.

## 5. Research questions

- RQ1: Which attributes are observable from Wi-Fi CSI, mmWave and UWB individually and jointly under controlled synthetic multipath, occlusion, orientation and sensor-placement changes?
- RQ2: Does multimodal fusion improve height, shape and pose estimates over each single-modality baseline under identical splits?
- RQ3: How does performance degrade under sensor dropout, clock drift, calibration error, multipath and out-of-distribution body geometry?
- RQ4: Can the system detect non-identifiability and abstain, especially for mass estimation?
- RQ5: Can synthetic-only training/evaluation support reproducible method development without image data or human annotation?

## 6. Proposed pipeline

Procedural body geometry + motion state → deterministic sensor-scene simulator → Wi-Fi CSI proxy / mmWave range-angle-Doppler proxy / UWB range proxy → timestamp and coordinate-frame validation → modality-specific baselines → late-fusion baseline → uncertainty and abstention → grouped evaluation → SHA-256 manifest.

The first software tranche is a **toy analytic signal proxy**, not a validated electromagnetic solver, ray tracer, standards-compliant radar simulator or hardware driver. It is useful for schema, deterministic labels, leakage-safe splits and pipeline tests only. It must not be described as realistic RF physics.

## 7. Baselines and evaluation

**Baselines:** per-modality ridge/Random-Forest or nearest-centroid regressors/classifiers where dependencies are approved; geometry-only analytic baseline; late concatenation; modality ablations; constant/mean predictor.

**Metrics:** height MAE/RMSE (cm), body-dimension MAE (cm), pose MPJPE (mm), trajectory error (m), velocity MAE (m/s), mass MAE/RMSE (kg) only after identifiability gate, calibration error, interval coverage, risk–coverage, abstention precision, and performance by orientation/range/occlusion/environment.

**Splits:** primary split is subject-disjoint (all frames/scenes for a generated subject remain in one split); a separate scene-held-out robustness protocol should be added for environmental generalization. Never split adjacent frames independently. Keep a locked test split. Report all random seeds and generator versions.

**Ablations:** Wi-Fi only; mmWave only; UWB only; Wi-Fi+mmWave; Wi-Fi+UWB; mmWave+UWB; all modalities; no temporal context; no uncertainty/abstention; sensor dropout; multipath; calibration and clock perturbations.

## 8. Existing research and novelty boundary

Relevant prior art includes MM-Fi (NeurIPS 2023; multimodal wireless human sensing), mmFree-Pose (visual-free mmWave pose), 2026 mmWave anthropometric body measurement, MICCAI 2026 mmWave body-composition assessment using synthetic mmWave-like point clouds, 2026 full-body mmWave meshing, and synthetic Wi-Fi CSI generation. The broader claims of camera-free sensing, mmWave pose/mesh/shape reconstruction, anthropometric measurement, body-composition estimation and synthetic RF generation are already represented in prior art. See the separate PUI89-XP-03 Prior-Art Review and Novelty Risk Register.

Selected references:
- Yang et al., **MM-Fi: Multi-Modal Non-Intrusive 4D Human Dataset for Versatile Wireless Sensing**, NeurIPS 2023 Datasets and Benchmarks: https://proceedings.neurips.cc/paper_files/paper/2023/hash/3baf7a39d07e9f4f1e258a412df94521-Abstract-Datasets_and_Benchmarks.html
- **A High-Fidelity mmWave Radar Dataset for Privacy-Sensitive Human Pose Estimation (mmFree-Pose)**, Bioengineering 2025: https://www.mdpi.com/2306-5354/12/8/891
- Fan et al., **M4Human: A Large-Scale Multimodal mmWave Radar Benchmark for Human Mesh Reconstruction**, CVPR 2026 accepted paper/project: https://fanjunqiao.github.io/M4Human-site/
- Su et al., **PoseGraphNet: Pose prior and graph structure for 3D human pose estimation using mmWave radar**, Measurement, available 15 January 2026: https://doi.org/10.1016/j.measurement.2025.118851
- Liu et al., **Human Pose Estimation Using Millimeter-Wave Radar: Prototype, Dataset, and Method**, Engineering, available online 7 October 2026: https://doi.org/10.1016/j.eng.2026.10.001

Therefore, novelty is **not** claimed for camera-free sensing, mmWave pose/mesh/shape reconstruction, anthropometric measurement, body-composition estimation, synthetic RF generation, or sensor fusion alone. The current candidate is narrowed to uncertainty-calibrated multimodal RF sensing under cross-modal failure and domain shift, with a synthetic-only identifiability study. This remains a hypothesis requiring systematic claim-level literature and patent review. Direct body-weight estimation is not promised and may be non-identifiable.

## 9. Relationship to PUI89 portfolio

This is a **cross-product capability exploration**, not a seventh product and not an automatically approved thirteenth research topic. It must not silently change the canonical scope of any of the 12 topics.

- **H01 — Privacy-Preserving Identity-Free Occupancy Estimation:** potential integration point for anonymous presence/occupancy only. Body-shape/height/mass reconstruction is outside H01's current canonical scope.
- **H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment:** potential reuse of sensor-fault, contradiction and abstention methods; human attribute reconstruction is outside H02's current scope.
- **S01/S02, V01/V02, M01/M02:** possible downstream use of anonymous presence, motion or risk evidence only after separate scope review and founder approval.
- **C01/C02 and N01:** no direct scope fit established.

A separate research workstream should be added to the registry only after explicit founder approval, novelty screening, privacy/legal review and an updated canonical scope decision.

## 10. Data, hardware and rights gates

- Zero-cost/local-first only; no paid APIs, paid cloud/GPU, paid services, purchases or Kaggle.
- No China-origin or China-controlled hardware, sensors, compute, AI models/weights, cloud or platform dependencies under PUI89's current restrictions.
- Third-party datasets, code and models require file-level commercial-use and AI-training rights, provenance, privacy review and SHA-256 verification before use.
- No hardware procurement is authorized by this document.
- No person-level data collection without informed consent, purpose limitation, data minimization, retention controls and applicable privacy review.

## 11. Acceptance gates

1. **G0 scope:** this document is proposal only; canonical 12-topic registry unchanged.
2. **G1 literature/novelty:** claim-level prior-art and patent screening; currently HOLD.
3. **G2 synthetic pipeline:** deterministic generator, schema, split leakage checks, manifest and unit tests.
4. **G3 baseline:** modality-specific and fusion baselines; reproducible results.
5. **G4 robustness:** multipath, occlusion, orientation, dropout, clock drift, calibration and OOD ablations.
6. **G5 physical validation:** only with independently measured, consented, rights-cleared reference data and approved hardware.
7. **G6 publication:** complete methods, results, limitations, reproducibility and journal/fee verification.

**Current evidence status:** PROPOSED / DOCUMENTED + toy synthetic prototype IMPLEMENTED. Unit tests NOT YET RUN. Novelty HOLD; broad body-shape/mesh/anthropometric/body-composition novelty claims REJECTED. No trained model, measured accuracy, physical prototype, hardware test, novelty clearance or validated capability is claimed.
