# PUI89-XP-03 — Prior-Art Review and Novelty Risk Register

**Working title:** Camera-Free Multimodal Human Physical Attribute Reconstruction  
**Review date:** 20 December 2026  
**Status:** PRELIMINARY SEARCH / NOVELTY HOLD  
**Purpose:** Correct the research boundary before any novelty or Q1 claim.

## 1. Executive finding

Substantial prior art already exists for camera-free mmWave human pose estimation, 3D body-shape/mesh reconstruction, anthropometric measurement and even body-composition assessment. Synthetic mmWave-like data has also been used in published 2026 work. Therefore, PUI89 must not claim that camera-free body reconstruction, mmWave-based body measurement, synthetic RF data, or privacy-preserving body sensing is new.

The combination of Wi-Fi CSI + mmWave + UWB for a tightly defined task may still warrant investigation, but this search does **not** establish that the combination is novel. A systematic review, citation chaining and patent search remain necessary.

## 2. High-relevance prior art

| Work | Year / venue | Relevance and overlap | PUI89 implication |
|---|---|---|---|
| MM-Fi: Multi-Modal Non-Intrusive 4D Human Dataset for Versatile Wireless Sensing | NeurIPS 2023 Datasets & Benchmarks | Wi-Fi, mmWave and LiDAR with synchronized human-sensing data; 27 actions and 40 subjects. | Multimodal wireless human sensing is established. Dataset modalities include visual/depth modalities; PUI89 must enforce its own no-image input/GT rule. |
| mmFree-Pose: A High-Fidelity mmWave Radar Dataset for Privacy-Sensitive Human Pose Estimation | Bioengineering 2025 | Visual-free mmWave capture with instrument-derived motion-capture skeleton annotations. | Camera-free mmWave pose estimation is established. Motion-capture annotations are prior-art evidence, not automatically admissible under PUI89's synthetic-only training policy. |
| Millimeter-wave Imaging for Anthropometric Body Measurement | arXiv preprint, May 2026 | mmWave volumetric data used to recover 3D human shape and anthropometric measurements using parametric-body fitting. | Direct overlap with body-shape and measurement reconstruction; novelty cannot be claimed at that level. |
| Non-intrusive Body Composition Assessment from Full-body mmWave Scans | MICCAI 2026 | Synthetic mmWave-like point clouds derived from clinical imaging and parametric human models; pilot real scans used to estimate visceral adipose tissue and body-fat percentage. | Directly weakens broad claims around mmWave physical/body-composition estimation and synthetic RF-to-body inference. It does not establish direct body-weight measurement. |
| Privacy-Preserving Full-Body Meshing from mmWave Radar via Mesh Foundation Model Supervision | arXiv preprint, September 2026 | Radar-only inference for full-body mesh; reported training supervision uses a visual foundation model and RGB-derived teacher labels. | Full-body mmWave meshing is already explored. Its visual supervision conflicts with PUI89's no-image/no-pseudo-label methodology and is not a compliant template for PUI89. |
| Human Pose Estimation Using Millimeter-Wave Radar: Prototype, Dataset, and Method | Engineering, online 7 October 2026 | mmWave 3D human pose estimation, prototype and dataset. | Further evidence that mmWave pose estimation is established. |
| Parameterized synthetic WiFi CSI data generation for trustworthy human activity recognition: A Sim2Real approach | Internet of Things, 2026 | Parameterized synthetic CSI generation and simulation-to-reality research. | Synthetic Wi-Fi CSI generation alone is not a novelty claim. |

## 3. Source links

1. MM-Fi, NeurIPS 2023: https://arxiv.org/abs/2305.10345
2. mmFree-Pose, Bioengineering 2025: https://www.mdpi.com/2306-5354/12/8/891
3. Millimeter-wave Imaging for Anthropometric Body Measurement: https://arxiv.org/abs/2605.23064
4. Non-intrusive Body Composition Assessment from Full-body mmWave Scans, MICCAI 2026: https://papers.miccai.org/miccai-2026/0715-Paper5425.html
5. Privacy-Preserving Full-Body Meshing from mmWave Radar: https://arxiv.org/abs/2609.34768
6. Human Pose Estimation Using Millimeter-Wave Radar: https://doi.org/10.1016/j.eng.2026.10.001
7. Synthetic Wi-Fi CSI generation, Internet of Things 2026: https://doi.org/10.1016/j.iot.2026.101910

## 4. Claim-by-claim novelty disposition

| Proposed claim | Disposition | Reason |
|---|---|---|
| Camera-free human sensing | REJECT as a novelty claim | Established by multiple prior works. |
| mmWave human pose estimation | REJECT as a novelty claim | Established by mmFree-Pose and other work. |
| mmWave 3D body mesh / shape reconstruction | REJECT as a novelty claim | Direct prior art in 2026. |
| mmWave anthropometric body measurements | REJECT as a novelty claim | Direct 2026 preprint. |
| mmWave body-composition estimation | REJECT as a novelty claim | MICCAI 2026 paper. |
| Synthetic-only RF data generation | REJECT as a standalone novelty claim | Synthetic Wi-Fi CSI and synthetic mmWave-like point clouds already appear in 2026 literature. |
| Joint Wi-Fi CSI + mmWave + UWB for a narrowly defined, camera-free target | HOLD | Search has not established novelty or absence of prior art; requires systematic review and patent search. |
| Cross-modal robustness under controlled RF domain shifts with explicit non-identifiability and calibrated abstention | HOLD / candidate research gap | Potentially defensible only if operationalized, compared against strong baselines and shown to add value beyond prior art. |
| Reliable direct body-mass/weight estimation from RF alone | HOLD / likely non-identifiable | Geometry and RF returns do not directly measure mass; density, clothing, payload and body composition are confounders. Do not promise a numeric estimate. |

## 5. Required research-scope correction

Retain the working project as a **research question**, but narrow the primary contribution away from the already established claim of body reconstruction:

**Candidate revised focus:** *Uncertainty-Calibrated Multimodal RF Human Sensing Under Cross-Modal Failure and Domain Shift: A Synthetic-Only Identifiability Study.*

This title is a candidate for review, not an approved novelty claim. The first study should test observability and failure boundaries across Wi-Fi CSI, mmWave and UWB, using deterministic synthetic scenes and explicit UNKNOWN/abstention. Body shape and height may remain secondary measured targets in the synthetic study. Direct real-world mass/weight estimation is excluded until a credible independent measurement and identifiability design exist.

## 6. Methodological constraints

- No RGB, depth-camera images, video, image-derived labels, human annotation, manual correction or AI pseudo-labels.
- Ground truth only from deterministic geometry, simulator state, physics, sensor transforms, known trajectories and versioned rules.
- Do not use the 2026 visual-teacher mesh work as a training recipe; its RGB-derived supervision conflicts with PUI89 policy.
- Do not use the MICCAI paper's imaging-derived synthetic inputs unless the PUI89 policy and file-level rights explicitly allow that data path; current PUI89 policy requires lawful commercial and AI-training rights, provenance, privacy review and approval.
- Synthetic toy proxy code is not an RF simulator. Physical claims require an approved, non-restricted hardware and independently measured reference protocol.
- Do not infer sex, gender, ethnicity, identity, health diagnosis or other sensitive attributes.

## 7. Required next gates

1. Complete systematic literature search across IEEE Xplore, ACM DL, Scopus, Web of Science, arXiv, MICCAI/CVPR/NeurIPS proceedings and Google Patents / WIPO / Espacenet.
2. Build a claim-feature matrix for exact sensor combinations, target attributes, training supervision, input modality, and uncertainty methods.
3. Verify publication status, DOI, venue and full text for every key reference.
4. Define one measurable primary task that is not already solved by a direct prior-art baseline.
5. Implement subject- and scene-held-out synthetic experiments and run tests locally.
6. Only then reconsider novelty status.

**Current decision:** NOVELTY = HOLD. The broad body-shape/mesh/anthropometric/body-composition claims are already represented in prior art. No novelty clearance, training, test pass, physical validation or publication readiness is claimed.
