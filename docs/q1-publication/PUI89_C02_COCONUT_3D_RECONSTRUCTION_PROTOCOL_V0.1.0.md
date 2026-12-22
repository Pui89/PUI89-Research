# C02 — Coconut 3D Localization and Geometric Reconstruction Protocol

**Protocol:** v0.1.0  
**Date:** 20 December 2026  
**Canonical topic:** C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction  
**Product:** Coconut Harvest AI  
**Status:** DOCUMENTED / PROPOSED. This protocol is an executable research specification, not evidence that the generator, models, experiments, or results exist. Novelty remains HOLD.  
**Naming authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`

## 1. Research objective

Measure how target-fruit occlusion, camera-view geometry, depth quality, and calibration error affect 3D coconut localization and geometric reconstruction. Establish whether multi-view evidence improves localization and whether reported uncertainty is statistically calibrated when the target is only partly visible.

The study stops at perception and reconstruction. It does **not** claim harvesting readiness, biological maturity, stem localization, collision-free reachability, manipulation safety, or physical harvester performance.

### Research questions

- **RQ1:** How does visible-surface fraction affect 3D localization error and reconstruction completeness?
- **RQ2:** Under what camera-baseline and view-count conditions does multi-view fusion improve over the best single-view baseline?
- **RQ3:** Does propagating image/depth and camera-calibration uncertainty produce calibrated 3D confidence regions under controlled perturbations?
- **RQ4:** Can the system abstain when evidence is insufficient, especially under near-total or total occlusion?

### Falsifiable hypotheses

- **H1:** Multi-view fusion reduces median 3D centre error versus single-view RGB-D under partial occlusion, but the benefit decreases when views are geometrically redundant or calibration error is high.
- **H2:** Calibration-aware uncertainty propagation yields better empirical confidence-region coverage than a point-estimate-only or fixed-noise baseline.
- **H3:** An evidence-thresholded abstention rule reduces high-error accepted localizations at the cost of lower coverage.
- **H4:** Performance degrades materially at high occlusion; a method that reports confident estimates in unsupported cases fails the reliability objective.

No hypothesis is treated as supported until the preregistered experiments are run and independently reproduced.

## 2. Closest prior-art collision register (initial, non-exhaustive)

The generic ingredients are already established and cannot themselves be claimed as novel:

1. Multi-camera fruit localization and particle-filter fusion, including clustered-fruit overlap and motion/noise modelling: Mehta et al., *Multiple camera fruit localization using a particle filter*, Computers and Electronics in Agriculture (2017), DOI: [10.1016/j.compag.2017.08.007](https://doi.org/10.1016/j.compag.2017.08.007).
2. Multi-camera visibility gains in orchard canopies: Villacrés & Vougioukas, *Assessing a multi-camera system to enhance fruit visibility for robotic harvesting in a V-trellised apple orchard*, Computers and Electronics in Agriculture (2024), DOI: [10.1016/j.compag.2024.109164](https://doi.org/10.1016/j.compag.2024.109164).
3. Coconut cluster and oriented-leaf detection for robotic harvesting: Fu et al. (2025), *Integrated detection of coconut clusters and oriented leaves using improved YOLOv8n-obb for robotic harvesting*, DOI: [10.1016/j.compag.2025.109979](https://doi.org/10.1016/j.compag.2025.109979).
4. Calibration-enhanced multi-view RGB-D localization of occluded strawberries: Hu et al. (2026), *Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions*, Computers and Electronics in Agriculture 241, article 111221, DOI: [10.1016/j.compag.2025.111221](https://doi.org/10.1016/j.compag.2025.111221).
5. Camera-calibration uncertainty propagation into visual positioning: IEEE/ION PLANS (2023), DOI: [10.1109/PLANS53410.2023.10140034](https://doi.org/10.1109/PLANS53410.2023.10140034).
6. Patent collision requiring claim-level review: [US20250204343A1 — System and method for harvesting fruit](https://patents.google.com/patent/US20250204343A1/en), which describes RGB-D multi-camera fruit 3D information, occlusion estimates, camera correction and aggregation into a world frame.
7. Additional patent collision requiring claim-level review: [US20260083061A1 — Multi-Arm Robotic Harvesting Apparatus](https://patents.google.com/patent/US20260083061A1/en), which describes multi-position scanning to mitigate fruit occlusion and triangulation-based 3D location candidates.

**Initial conclusion:** The broad combination “multi-view + occlusion + fruit 3D localization + calibration/uncertainty” is crowded. This protocol does not assert a novel method. A defensible contribution, if any, must emerge from a precise, experimentally verified distinction in the coconut-cluster geometry, uncertainty calibration, failure/abstention behaviour, or another claim that survives a full literature and patent review. No novelty PASS is granted here.

## 3. Synthetic scene and ground-truth specification

### 3.1 Procedural scene components

Build a deterministic, parameterized generator using original geometry or assets with verified commercial-use and AI-training rights:

- Individual coconut meshes represented by parameterized, non-spherical forms; record each mesh's source and geometry parameters.
- Multi-fruit clusters with controllable fruit count, relative pose, contact and overlap.
- Occluders: leaf/frond surfaces, branch-like members and trunk/background geometry. Their distributions are experimental variables, not claims of botanical realism.
- Camera rigs with known intrinsic matrix, distortion parameters, extrinsic transforms, baseline, elevation and azimuth.
- Rendered RGB, metric depth, per-instance visible masks, object-coordinate maps and camera metadata.
- Optional sensor corruptions: depth dropout, range-dependent noise, image blur, illumination shifts and calibration perturbations. Keep clean and corrupted outputs paired by scene seed.

The first implementation must disclose renderer limitations. A simple orthographic box renderer is not an acceptable C02 benchmark. Use a perspective camera model and a geometry renderer capable of producing per-pixel depth and instance identity. If a physically realistic renderer is not available at zero cost, begin with a transparent geometric renderer and label the benchmark **controlled synthetic geometry**, not photorealistic orchard data.

### 3.2 Automatic ground truth — no human annotation

Generate labels directly from the scene graph and known transforms:

- Coconut instance ID and exact mesh identity.
- 3D geometric centre and object-to-world transform.
- Surface mesh/point cloud and bounding dimensions.
- Per-view projected mask and visible-surface fraction.
- Per-pixel metric depth and camera-coordinate point.
- Camera intrinsics, extrinsics, distortion and perturbation values.
- Occlusion relationships computed from z-buffer visibility and instance IDs.
- Ground-truth uncertainty inputs from explicitly sampled noise distributions; these are simulation parameters, not learned labels.

Allowed sources: synthetic scene geometry, deterministic renderer state, calibrated camera geometry, physics/geometric rules and traceable metadata. Do not use human-drawn masks, manual correction, model predictions or pseudo-labels. Where a target is fully invisible in all views, preserve its existence in scene metadata but mark image-grounded localization as **UNKNOWN / ABSTAIN**; do not score a fabricated visual estimate as an observed target.

### 3.3 Occlusion strata

Define visible-surface fraction as visible target surface area divided by total target surface area, computed from the known mesh and view set. Pre-register bins:

- O0: 0.75–1.00
- O1: 0.50–<0.75
- O2: 0.25–<0.50
- O3: >0–<0.25
- O4: 0.00 (fully occluded; abstention case)

Also record projected 2D overlap ratio separately. Do not conflate 2D bounding-box overlap with true 3D visible-surface fraction.

## 4. Dataset design and leakage control

Use a deterministic, versioned manifest. Split by **procedural scene family and geometry seed**, not by image or camera view:

- Train: 70% of scene families.
- Validation: 15%.
- Test: 15%.

Freeze the split manifest before model selection. All views, augmentations, renders and derived files from one scene family must remain in one partition. Keep geometry families and camera configurations in the test set that are not duplicated in training. Report the number of independent scene families, not only the number of rendered images.

A pilot target is at least 100 independent scene families and 4 camera views per family, but the final sample size must be justified by a power/precision analysis after pilot variance is measured. Do not represent this target as already generated.

For each asset/file, record SHA-256, source/provenance, rights holder, exact license/evidence URL, lawful access/download, commercial-use permission, AI-training permission, derivative permission, privacy review and technology dependencies. China-origin images/videos/raw media are eligible if each file passes these checks. China-origin or China-controlled models/weights, hardware, sensors, robotics, components, compute/cloud/infrastructure and platform dependencies remain excluded. No Kaggle or paid resource.

## 5. Methods and baselines

Implement in increasing complexity; preserve all baseline outputs:

- **B0 — Oracle geometry ceiling:** ground-truth visible depth and known camera calibration, with deterministic geometric centre/surface reconstruction. This is an upper-bound diagnostic, not a deployable model.
- **B1 — Single-view RGB-D:** estimate centre/surface from one view using a declared segmentation or instance-mask input and measured depth. Initially use ground-truth masks to isolate geometric error; later replace with a separately evaluated AI segmentation model.
- **B2 — Naive multi-view fusion:** transform per-view 3D observations into a common frame and combine them without uncertainty weighting.
- **B3 — Calibration/depth-weighted fusion:** weight observations using declared depth and calibration covariance.
- **B4 — Robust fusion with abstention:** reject inconsistent observations and abstain when predicted uncertainty, visible fraction or cross-view disagreement exceeds preregistered limits.

B1 with ground-truth masks is an oracle-input geometry baseline, not end-to-end AI performance. Report segmentation/detection errors separately when an AI model is added. Do not use an AI model's predictions as ground truth.

### 5.1 Uncertainty propagation

Represent each view's measurement as a function of image coordinates, depth and camera parameters:

`X_w = T_{wc} \, \Pi^{-1}(u,v,d; K, D)`

where `K` is the intrinsic matrix, `D` the distortion model and `T_wc` the camera-to-world transform. Propagate covariance from pixel/depth measurements and camera parameters using a declared Jacobian approximation; compare with Monte Carlo propagation under the same sampled distributions. Record assumptions and correlations. Do not assume calibration errors are independent if the generator introduces shared rig errors.

Report the 3D estimate and covariance (or a clearly defined non-Gaussian uncertainty representation). Test calibration empirically; a covariance value alone is not evidence of calibrated uncertainty.

## 6. Experimental matrix

Use a factorial or balanced fractional-factorial design, with seeds and factors fixed before final testing:

| Factor | Pilot levels |
|---|---|
| Visible-surface fraction | O0, O1, O2, O3, O4 |
| Number of views | 1, 2, 3, 4 |
| Camera baseline | narrow, medium, wide (numerically specified in the manifest) |
| View arrangement | same-side, opposing-side, elevation-diverse |
| Depth noise | clean, low, medium, high |
| Depth dropout | 0%, 10%, 30%, 50% |
| Calibration perturbation | zero, low, medium, high |
| Cluster density | sparse, medium, dense |
| Shape variation | held-out geometry families |

Do not choose numeric noise magnitudes after observing test performance. Define them from a documented sensor model or state clearly that they are synthetic stress-test levels.

### Primary outcomes

- 3D centre Euclidean error (mm and normalized by target diameter).
- Median, mean, 90th/95th percentile and failure rate, grouped by occlusion stratum.
- Surface reconstruction Chamfer distance and F-score at explicitly stated thresholds.
- Visible-surface reconstruction completeness and precision.
- Accepted-localization coverage and selective risk under abstention.
- Empirical coverage of 50%, 80% and 95% 3D confidence regions.
- Negative log-likelihood or another justified probabilistic score where distributional assumptions are valid.
- Runtime and memory on a documented CPU-only environment.

Report per-scene-family distributions and confidence intervals; do not treat multiple views of the same family as independent samples. Compare paired methods on identical scene seeds. Use a hierarchical or cluster-bootstrap analysis by scene family. State the multiple-comparison correction for secondary outcomes.

## 7. Ablations and falsification tests

1. Remove multi-view fusion (B1 vs B2/B3/B4).
2. Remove calibration covariance (B2 vs B3).
3. Replace uncertainty weights with uniform weights.
4. Remove robust outlier rejection.
5. Disable abstention and measure catastrophic accepted errors.
6. Hold out camera baselines and view arrangements.
7. Hold out coconut geometry families and cluster configurations.
8. Increase shared extrinsic calibration bias while preserving per-frame noise.
9. Introduce missing/contradictory depth and confirm UNKNOWN/ABSTAIN behaviour.
10. Test O4 fully occluded targets; any confident image-only location is a failure.

A proposed contribution is falsified if it does not improve the preregistered primary metric over the strongest relevant baseline, if confidence regions are miscalibrated, if gains disappear on held-out geometry/camera configurations, or if the method reports confident locations without supporting observations.

## 8. AI model integration gate

Only after B0–B4 are implemented and the benchmark passes integrity checks:

1. Select a model whose exact code, weights, license, commercial-use rights, training rights and origin/control satisfy PUI89 policy.
2. Run detection/segmentation as a separately measured perception stage.
3. Evaluate segmentation and geometric reconstruction separately and end-to-end.
4. Freeze model/version/configuration and log SHA-256 for weights and code.
5. Compare against a simple non-learned baseline.
6. Run CPU-only feasibility tests before considering any free GPU runtime.

No model is selected, downloaded, trained or validated by this protocol.

## 9. Reproducibility and evidence gates

Every run must record: protocol version, code commit, environment, random seeds, generator version, geometry-family IDs, split-manifest hash, asset hashes, camera parameters, noise parameters, model/weight hashes (if applicable), command, stdout/stderr, metrics and output hashes.

| Gate | Required evidence | Current status |
|---|---|---|
| G0 — Scope lock | Canonical title and boundary | DOCUMENTED |
| G1 — Literature/patent review | Full-text appraisal and claim-level patent chart | HOLD / INCOMPLETE |
| G2 — Protocol | This preregisterable protocol | DOCUMENTED / PROPOSED |
| G3 — Generator | Perspective scene renderer + tests + deterministic labels | NOT YET IMPLEMENTED |
| G4 — Dataset | Generated files, hashes, frozen family splits, leakage audit | NOT YET GENERATED |
| G5 — Baselines | B0–B4 executable implementations | NOT YET IMPLEMENTED |
| G6 — Experiments | Frozen test results and statistical analysis | NOT YET RUN |
| G7 — Independent reproduction | Re-run from clean environment | NOT YET VERIFIED |
| G8 — Physical validation | Independent metrology / physical reference | NOT YET AVAILABLE |

## 10. Immediate implementation order

1. Create the perspective geometric scene generator and deterministic renderer.
2. Unit-test projection, inverse projection, z-buffer visibility, instance masks, coordinate transforms and SHA-256 manifests.
3. Generate a small pilot and independently verify every label against scene parameters.
4. Freeze family-level splits and run leakage checks.
5. Implement B0–B2 first; add B3–B4 only after baseline correctness is established.
6. Run pilot variance analysis to size the final experiment.
7. Complete claim-level literature and patent review before any novelty decision.

**Decision:** C02 remains PROPOSED / DOCUMENTED; novelty HOLD. This protocol defines what must be built and measured. It does not report completed implementation, data acquisition, model training, experimental results, Q1 acceptance, or product validation.
