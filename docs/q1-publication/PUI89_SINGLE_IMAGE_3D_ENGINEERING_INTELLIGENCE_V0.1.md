# PUI89 Single-Image-to-3D Engineering Intelligence
**Shared AI Core capability specification | v0.1 | 17 December 2026**

> Status: **DOCUMENTED / PROPOSED**. This document defines a research and engineering capability. It does not claim that PUI89 has implemented, trained, benchmarked, physically validated, or commercialized this capability.

## 1. Purpose and portfolio boundary

Develop a resource-aware pipeline that evaluates whether an image contains sufficient geometric evidence, estimates reconstruction reliability, produces a 3D representation, and compares measurable geometry with a trusted reference.

This is a reusable **Shared AI Core capability**, not a seventh product and not a new research topic. It supports the existing six products and their 12 research topics where a geometric inspection task is justified.

Primary objective: **engineering-relevant geometry with explicit uncertainty**, not visually attractive 3D assets.

## 2. Research basis and important distinction

Kabir et al., “Deep learning enables 3D manufacturing inspection from a single image,” *npj Advanced Manufacturing* (published 20 November 2026), DOI: https://doi.org/10.1038/s44334-026-00123-7.

The paper reports a learned image selector trained with 488,400 synthetic images rendered from 3,700 CAD models and evaluated on 50 physical parts. It reports mean measurement errors of 71 μm for small parts imaged with a digital camera and 164 μm for larger parts imaged with a smartphone or video. The reported pipeline predicts reconstruction error from depth/normal information, ranks candidate views, and passes the selected image to a 2D-to-3D reconstruction model.

**Do not interpret these figures as PUI89 targets already achieved.** They are paper-specific results under its experimental conditions. The paper reports measurements on visible regions; hidden geometry remains unobserved. Its authors also disclose a pending US patent application relating to the image-selection approach (application 19/815,225). PUI89 must not copy protected implementation details, code, weights, or patent claims. Any use of supplementary code or third-party assets requires separate licence, provenance, patent/FTO and origin review.

The paper's comparison also indicates that generic image-to-3D models can look plausible while having millimetre-to-centimetre geometric deviations. Therefore, visual quality scores must never substitute for dimensional validation.

## 3. Capability pipeline

1. **Input and provenance gate** — record image/video frame hash, source, rights, capture device, timestamp, operator/source authority and privacy status.
2. **Image adequacy assessment** — check blur, clipping, occlusion, resolution, glare, transparency, texture, perspective and visible geometric features.
3. **Scale and camera evidence** — record a calibrated camera or an independently measured scale/reference where required. If absolute scale cannot be established, output relative geometry only and mark absolute dimensions UNKNOWN.
4. **Geometry representation** — obtain depth and surface-normal inputs from an approved model or deterministic synthetic renderer; preserve model version and uncertainty.
5. **Reconstruction reliability estimation** — predict expected geometric error or a calibrated confidence interval; support abstention.
6. **View selection** — rank candidate frames only when multiple frames exist. For a true single-image input, report the image's estimated adequacy; do not imply that a better unseen view was selected.
7. **3D reconstruction** — generate mesh/point cloud using a rights-cleared, non-prohibited model or a transparent classical baseline.
8. **Registration and dimensional comparison** — align reconstruction to a trusted CAD/measurement reference; compute feature-level deviations and surface/volume metrics with units and alignment method recorded.
9. **Uncertainty and failure report** — separate observed, inferred, occluded and unsupported regions; emit UNKNOWN/ABSTAIN when evidence is insufficient.
10. **Independent validation gate** — compare selected dimensions with a reference measurement method independent of the AI pipeline.

## 4. Automatic ground truth policy

No human annotation, manual correction, expert-created labels, model-generated pseudo-labels, or clustering-derived pseudo-labels.

Permitted sources:
- CAD-native geometry and deterministic CAD render metadata;
- synthetic camera pose, depth, surface normals, segmentation and visibility generated directly from known scene geometry;
- calibrated sensor measurements and independently recorded metrology references;
- deterministic geometry calculations and versioned physics/rule-based calculations;
- verified source metadata with provenance.

Each label must carry source type, source asset hash, CAD/model version, coordinate frame, units, calibration, transformation chain, formula/rule version, timestamp and uncertainty. Predictions from the model under test are never ground truth. If an independent reference is unavailable, report reconstruction consistency or synthetic benchmark results only; do not claim physical accuracy.

## 5. Proposed research questions and evaluation

**RQ1 — Reliability prediction:** Can an image-quality/geometry model predict dimensional reconstruction error on held-out CAD families and unseen physical parts?

**RQ2 — Evidence-aware abstention:** Does calibrated uncertainty reduce false acceptance of geometrically unreliable reconstructions?

**RQ3 — Domain robustness:** How does performance change across camera types, object scales, materials, lighting, backgrounds, occlusion and geometric complexity?

**RQ4 — Engineering utility:** Which feature classes (holes, slots, planar faces, cylinders, edges and freeform surfaces) can be measured reliably, and where does the system fail?

Required baselines:
- known CAD geometry rendered from controlled synthetic viewpoints (oracle reference, not a real-world result);
- image-to-3D baseline without reliability-based selection;
- reliability ranking/selection model;
- classical multi-view photogrammetry only when multiple images are available;
- direct reference measurements for physical validation.

Metrics:
- dimensional MAE/RMSE and signed bias in mm or μm, per feature type;
- surface distance (e.g., symmetric Chamfer) and mesh/volume error, with limitations stated;
- calibration error, prediction interval coverage and risk–coverage/abstention curves;
- false-accept rate for parts exceeding a predeclared tolerance;
- reconstruction success/coverage, runtime, peak RAM/VRAM and CPU/GPU requirements;
- robustness by material, scale, lighting, camera and occlusion subgroup.

Use grouped CAD-family splits to prevent near-duplicate geometry leakage. Keep physical validation parts and their views out of training/model selection. Pre-register primary endpoints, tolerance bands, exclusions and statistical analysis before opening the test set.

## 6. Six-product integration map

| Product | Relevant use | Boundary |
|---|---|---|
| Coconut Harvest AI | Synthetic coconut geometry; visible size/shape features; inspect gripper and cutter components | Do not infer biological maturity, harvest readiness, hidden defects or cultivar from geometry alone |
| PUI89 Sentinel | Inspect visible robot components; geometry-aware terrain/obstacle representation | Single image cannot establish traversability, structural integrity or hidden terrain geometry |
| AI HOME | Identity-free object geometry/change cues where needed | No resident identification or sensitive profiling; avoid storing unnecessary imagery |
| AI NOMAD | Inspect visible chassis/wheel components; geometric obstacle cues | No autonomous movement decision from unverified reconstructed geometry |
| PUI89 AI Global SUV | Research inspection of visible vehicle components and CAD deviations | No safety-critical release decision; no autonomous steering, throttle or braking |
| AI Step-Through Scooter | Research inspection of visible body/mechanical components | No safety-critical release decision or autonomous vehicle control |

## 7. Mapping to the existing 12 research topics

This capability is an optional method layer, not a replacement for the 12-topic portfolio.

- **C01/C02:** synthetic appearance geometry and object localization only where geometry is a valid measured variable; do not substitute shape for biological maturity ground truth.
- **S01/S02:** geometric scene representations may support synthetic terrain and robot-component studies; real traversability and balance require independent sensor/physics evidence.
- **H01/H02:** optional identity-free object/obstacle geometry; privacy and safe-navigation validation remain separate.
- **N01/N02:** wheel/chassis geometry and synthetic obstacle geometry; wheel–terrain dynamics require calibrated telemetry and physical/simulation ground truth.
- **V01/V02:** optional visible-component inspection; road-hazard world modelling remains temporal and multimodal.
- **M01/M02:** optional scooter-component inspection; flood depth and vehicle dynamics require independent measurement/telemetry, not single-image shape inference.

## 8. Free-first implementation stack (candidates, not installed)

- Python and PyTorch for research models; verify exact versions, licence and dependency provenance.
- Open3D and trimesh for point-cloud/mesh handling and geometric metrics.
- FreeCAD and Blender for controlled CAD/synthetic scene preparation and rendering.
- NumPy/SciPy and scikit-image for deterministic geometry and baseline processing.
- CPU-first smoke tests and small synthetic subsets; use available free local compute only. No paid API, cloud, GPU or dataset purchase.
- Candidate pretrained models are **HOLD** until exact model card, licence (including commercial use and training/derivative terms), weights provenance, dependency chain and PUI89 non-China origin/control policy pass. Do not assume a permissive code licence covers model weights or datasets.

No dependency should be installed automatically by this specification. Pin versions and record hashes in a separate implementation PR after licence review.

## 9. Data rights, origin and security gates

- Media (images/video) may be discovered globally, including China-origin media, but every asset must pass file-level commercial-use and AI-training rights, provenance, privacy and SHA-256 checks.
- Models/weights, software/tooling, compute, cloud, hardware, sensors, suppliers and platform dependencies must pass PUI89's non-China-origin/control restriction.
- The ABC CAD dataset cited by the paper is a candidate source only; verify its current licence, source terms, redistribution and permitted commercial ML use before download or training.
- Quarantine before extraction; no data enters training until approved.
- Treat research code, model checkpoints, CAD files and uploaded imagery as untrusted inputs; isolate parsers and avoid executing supplied scripts.

## 10. Stage gates and acceptance criteria

| Stage | Required evidence | Status |
|---|---|---|
| Discover | Paper, related work, patent notice and candidate tools recorded | DOCUMENTED |
| Screen | Research gap, licences, origin/control and privacy reviewed | PENDING |
| Approve | Dataset/model hashes and rights approved | NOT YET APPROVED |
| Implement | Reproducible pipeline and tests committed | NOT IMPLEMENTED |
| Synthetic test | Deterministic CAD labels, leakage checks, baseline metrics | NOT TESTED |
| Physical validation | Independent reference measurements and uncertainty analysis | NOT VALIDATED |
| Product integration | Product-specific safety and engineering review | NOT APPROVED |

Minimum synthetic acceptance before physical work:
- deterministic rerun reproduces labels and metrics from pinned inputs;
- train/validation/test separation is CAD-family grouped;
- no AI-generated labels are used as truth;
- unsupported/occluded geometry is explicitly masked or UNKNOWN;
- unit tests cover coordinate transforms, units, registration, scale handling and error calculations;
- resource use is recorded on available free hardware.

Physical acceptance requires a predeclared tolerance, calibrated reference instrument, repeated measurements, uncertainty budget, independent test set and review by a competent metrology practitioner. Do not use the system as the sole basis for safety-critical acceptance.

## 11. Immediate execution plan

1. Literature and patent/FTO screening; identify what is genuinely reproducible without copying the patented selector.
2. Review licences and provenance for CAD data, reconstruction model, depth/normal models and all dependencies.
3. Build a tiny deterministic synthetic CAD benchmark using self-created or rights-cleared geometry.
4. Implement geometry/metric utilities and tests before training any model.
5. Add reliability prediction only after a valid target error can be computed from CAD ground truth.
6. Run ablations, grouped splits, calibration and robustness tests.
7. Seek independent physical metrology validation only after synthetic gates pass.

## 12. References

- Kabir, H. et al. (2026). “Deep learning enables 3D manufacturing inspection from a single image.” *npj Advanced Manufacturing*. https://doi.org/10.1038/s44334-026-00123-7
- University of Illinois Grainger College of Engineering (8 December 2026). “A pocket-sized paradigm: AI model generates 3D measurements with smartphone camera...” https://mechse.illinois.edu/news/stories/pocket-sized-paradigm

## 13. Implementation status — 17 December 2026

A dependency-free synthetic-first prototype has now been added:
- `research_tools/single_image_3d.py` — analytic box-CAD ground truth, deterministic orthographic PPM renderer, visible/occluded-axis handling, dimensional metrics, coplanar reference-scale estimation, conservative metadata/scale gate, grouped leakage audit, empirical error-bound coverage and rights-gated evidence records.
- `research_tools/generate_synthetic_box_dataset.py` — deterministic synthetic dataset generator with family-level train/validation/test splits and SHA-256 manifests.
- `research_tools/test_single_image_3d.py` — 11 standard-library unit tests.
- `research_tools/single_image_3d_demo.py` — reproducible synthetic-only demonstration.

**Local test evidence:** 14/14 tests passed in an isolated Python runtime on 17 December 2026. A smoke dataset of 30 parametric CAD families × 3 orthographic views (90 ASCII PPM images and 90 JSON labels) was generated in a temporary directory. The grouped manifest audit passed with zero detected cross-split CAD-family/hash/source conflicts. See [the run record](PUI89_SINGLE_IMAGE_3D_SYNTHETIC_BENCHMARK_RUN_2026-12-17.md). This is synthetic software evidence only; it is not a GitHub Actions/CI result, trained-model benchmark, real-image reconstruction result or physical metrology validation.

**Still not implemented/verified:** actual image decoding and pixel-quality measurement; camera calibration; CAD import/mesh rendering; learned depth/normal estimation; image-to-3D reconstruction; learned reliability prediction; dataset approval/download; pretrained model adoption; model training; physical reference measurements; product integration.

No third-party packages were installed, no paid service was used, and no dataset or model weights were downloaded. The prototype is synthetic-only and must not be used for manufacturing release or safety-critical decisions.
