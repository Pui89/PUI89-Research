> **FOUNDER DECISION — RETIRED 2027-01-02:** This topic is removed from the active research portfolio and journal-submission plan. This file is preserved as historical research/evidence only. Do not schedule new experiments, advance gates, count it among active topics, or submit it. Existing results and limitations remain part of the audit trail.

# C02 Full-Paper Manuscript Draft v0.1

**Canonical topic:** C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction  
**Product:** Coconut Harvest AI  
**Manuscript status:** ARCHIVED — NOT FOR JOURNAL SUBMISSION (Founder decision 2027-01-02).
**Evidence status:** Topic protocol and preliminary literature leads are DOCUMENTED. Generator, dataset, implementation, training, testing, uncertainty calibration and validation are NOT YET VERIFIED.  
**Version date:** 25 December 2026  
**Author details:** [Author names, affiliations, corresponding-author details and contribution statements to be confirmed by the human author.]  
**Target journal:** NOT SELECTED. Scope, current quartile, fees, licence and submission requirements must be checked at submission time.

> **Research-integrity notice.** This manuscript is a structured research draft and experimental specification. It contains no completed experimental results. All bracketed items are unresolved decisions or evidence slots. No novelty, performance, dataset size, training, physical validation, reachability, manipulation or harvesting-safety claim is made. Do not submit until mandatory evidence gates are closed.

---

## Title

**Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction under Multi-View Imaging: A Synthetic-First, Geometry-Supervised Evaluation Framework**

## Abstract

Three-dimensional localization of coconut targets in orchard scenes is challenged by clustered fruit, partial occlusion from leaves and fronds, incomplete depth observations, camera calibration error and changes in viewpoint. This paper specifies a synthetic-first framework to study 3D target localization and geometric reconstruction while separating observable geometry from downstream manipulation decisions. Procedural scenes are to contain parameterized coconut meshes, clusters, vegetation occluders and calibrated camera trajectories. Automatic reference geometry is obtained from known object transforms, mesh surfaces, camera calibration and renderer depth—not from model predictions or manually corrected annotations. The study is designed to compare single-view RGB, single-view RGB-D, geometric point-cloud baselines and multi-view reconstruction under controlled range, occlusion, depth corruption and calibration perturbations. It also specifies uncertainty evaluation through error distributions, interval coverage and risk–coverage analysis, with an explicit UNKNOWN state when a target is fully occluded or insufficiently constrained. Data partitions must be grouped by object identity, scene and camera trajectory, with held-out geometry and imaging conditions. Existing fruit-localization research already addresses occlusion-aware 3D estimation, dual-view localization and multi-RGB-D fusion; consequently, this draft makes no novelty claim. The proposed contribution remains a falsifiable evaluation question: whether a geometry-supervised uncertainty and observability protocol yields better calibrated localization and more reliable abstention than established geometric baselines under controlled coconut-cluster occlusion. At present, the taxonomy of target geometry, simulator implementation, dataset, trained models, test results and physical measurements are not verified. This manuscript therefore reports a reproducible study design, not empirical findings.

**Keywords:** coconut; agricultural robotics; 3D localization; geometric reconstruction; occlusion; RGB-D; multi-view geometry; uncertainty calibration; synthetic data; automatic ground truth

---

## 1. Introduction

### 1.1 Background

Robotic perception in orchards requires more than detecting a fruit in a two-dimensional image. A downstream system may need a target position in a declared three-dimensional coordinate frame, together with a measure of uncertainty and an indication of whether the available observations support that estimate. Orchard scenes complicate this task through clusters of nearby fruit, overlapping objects, leaves and branches, irregular illumination, limited camera viewpoints and missing or corrupted depth measurements.

Coconut clusters present a specific geometric setting: multiple targets may occupy a compact region, overlap in image space and be partially hidden by surrounding vegetation or other coconuts. A bounding-box centre or a single depth sample is not necessarily an unbiased estimate of a target's 3D centre. Multi-view observations can add geometric constraints, but only when camera poses, coordinate transforms and target correspondence are sufficiently reliable.

### 1.2 Problem definition and scope

This study addresses the following bounded problem:

Given one or more calibrated camera observations of a coconut-cluster scene, estimate the 3D position and declared geometric representation of each sufficiently observable target in a fixed world or camera coordinate frame, quantify localization uncertainty, and return UNKNOWN when the available evidence does not constrain a target adequately.

The target state is geometric localization and reconstruction only. It is not an estimate of arm reachability, collision-free approach, picking-point suitability, detachment probability, harvesting success or safe manipulation. No robotic arm or harvesting controller is evaluated by this topic.

The target representation must be frozen before implementation. Candidate representations include (i) a 3D centre with an equivalent-radius or declared ellipsoid descriptor, or (ii) a centre plus a reconstructed visible surface/mesh. The study must not switch representations after inspecting test results. The chosen representation and its tolerances are unresolved design decisions.

### 1.3 Research questions

- **RQ1:** How do single-view RGB, single-view RGB-D and multi-view observations differ in 3D coconut-centre localization error under controlled cluster occlusion?
- **RQ2:** How do range, visible-surface fraction, inter-target spacing, depth corruption and camera calibration perturbations affect localization error and geometric reconstruction quality?
- **RQ3:** Does multi-view fusion improve localization over the strongest single-view geometric baseline when correspondence and camera-pose uncertainty are explicitly accounted for?
- **RQ4:** Are predicted localization uncertainty intervals calibrated across range and occlusion strata, including held-out scene and camera configurations?
- **RQ5:** Can a predeclared observability/abstention rule reduce high-error or unsupported localizations while reporting the associated coverage loss?

### 1.4 Falsifiable hypotheses

- **H1:** Under at least one predeclared partial-occlusion regime, multi-view geometric fusion will reduce target-centre error relative to a single-view RGB-D centroid baseline.
- **H2:** Increasing occlusion and depth corruption will increase localization error and the frequency of UNKNOWN decisions.
- **H3:** Explicit calibration perturbation and uncertainty propagation will produce better empirical interval coverage than an uncalibrated confidence score.
- **H4:** An observability-based abstention rule will reduce the tail risk of large localization errors among retained predictions, at the cost of lower coverage.
- **H5:** Any benefit observed on synthetic scenes may not transfer to real orchards without separately rights-approved and independently referenced physical evaluation.

These hypotheses are proposed tests, not results. Thresholds, confidence levels, minimum effect sizes and statistical procedures must be preregistered before the locked test is evaluated.

### 1.5 Intended contributions

The contributions intended for evaluation are:

1. A reproducible synthetic orchard-scene protocol with known 3D target geometry, camera calibration and controlled occlusion.
2. A strict separation between geometric ground truth, sensor observations, model estimates and observability decisions.
3. A benchmark design comparing RGB, RGB-D and multi-view geometric localization across controlled nuisance factors.
4. An uncertainty and abstention evaluation that reports coverage and error risk jointly, including fully unobservable targets.
5. A leakage-resistant evaluation design with held-out object identities, scene layouts, camera trajectories and parameter combinations.

These are intended contributions only. Their novelty and empirical value remain unestablished.

---

## 2. Related Work and Prior-Art Position

### 2.1 Occlusion-aware fruit localization

Prior work has already studied 3D fruit localization from incomplete RGB-D point clouds. An occluded-apple localization study used instance segmentation and frustum-based point-cloud processing to estimate positions and sizes of partially occluded fruit, reporting lower localization error than a conventional baseline in its own experimental setting. This is a direct methodological collision for any broad claim that C02 is the first to localize occluded fruit in 3D.

Liu et al. (2025) proposed an occlusion-avoidance and dual-view fruit localization method for orchard harvesting. It estimates fruit centres from visible surface measurements and combines local and global views through coordinate transformations and object matching. The reported experiments include distance-stratified localization error. This is especially close to C02's multi-view and occlusion-aware scope. Any defensible C02 contribution must be narrower and measurable than simply combining two views.

A 2026 study of multi-RGB-D strawberry localization addressed occlusion, camera calibration and multi-view fusion. It reports calibration and localization experiments under different occlusion levels. This further establishes that multi-camera calibration and multi-view fusion are active prior-art areas, not unoccupied gaps.

Other work has examined 3D localization of apples in complex orchards using detection, instance segmentation and point-cloud clustering, and geometry-aware 3D point-cloud learning for lychee cutting-point localization. These adjacent-crop studies matter because novelty screening must compare the underlying geometric method, not only the crop species.

### 2.2 Coconut-specific perception

Coconut-cluster detection under occlusion has been studied using attention-guided object detection and supervised occlusion categories. More recent work has also investigated multi-class coconut-cluster detection for robotic picking under occlusion. These studies establish that coconut-specific cluster perception and occlusion are not new as broad problem statements. The exact 3D localization representation, reference geometry, uncertainty calibration and UNKNOWN policy still require claim-level comparison.

### 2.3 Synthetic geometry and automatic ground truth

A simulator can expose exact object transforms, mesh geometry, camera poses and rendered depth. Those values can serve as automatic reference data for the corresponding geometric quantities if coordinate conventions, visibility and rendering semantics are validated. However, a simulator oracle is not a physical measurement. A model trained on synthetic images may exploit rendering-specific cues, and an exact synthetic target centre does not prove that the centre is observable from a particular image.

This study therefore distinguishes:
- **latent scene truth:** the simulator's known object geometry and transforms;
- **sensor observation:** rendered RGB, depth, masks and camera metadata available to the algorithm;
- **observable reference:** the part of the target state constrained by the sensor configuration under the declared visibility and calibration assumptions;
- **prediction:** the model's estimated target state and uncertainty;
- **decision:** localization accepted, rejected or returned as UNKNOWN.

The algorithm must never receive hidden simulator state that would trivially reveal the target label.

### 2.4 Preliminary gap statement

The preliminary discovery set contains direct prior art for occlusion-aware fruit localization, dual-view localization and multi-RGB-D fusion. It does not yet establish whether an evaluation that jointly controls coconut-cluster geometry, partial/full observability, calibration perturbation, geometric reference provenance and uncertainty coverage has been sufficiently addressed in the closest literature and patent claims.

The gap is therefore a question to investigate, not a novelty assertion. A claim that merely transfers a known detector, point-cloud centroid or multi-view fusion method to coconuts would be insufficient.

---

## 3. Materials and Methods

### 3.1 Study design

The proposed computational experiment has the following stages:

1. Freeze the geometric target representation, coordinate frames, units and tolerances.
2. Implement a parameterized coconut mesh and orchard-cluster scene generator.
3. Generate independent object identities, cluster arrangements, occluders and camera trajectories.
4. Render RGB, depth and geometry-derived reference data while recording full provenance.
5. Validate geometric projection, depth conventions, coordinate transforms and visibility masks.
6. Create grouped training, validation, locked-test and stress-test partitions.
7. Implement simple geometric baselines before any learned detector or segmenter.
8. Train optional compact perception models only if justified by baseline results and the zero-cost compute budget.
9. Calibrate uncertainty and choose abstention thresholds on validation data only.
10. Evaluate once on the locked test set and report all failures, exclusions and resource use.
11. Keep any later physical evaluation separate from synthetic results and ground truth.

### 3.2 Target geometry and coordinate conventions

**Status: DESIGN DECISION REQUIRED.**

The target representation must be fixed before code and data generation. The minimum representation proposed for the primary task is a 3D centre point:

[
mathbf{p}_i^{W} = [x_i^W, y_i^W, z_i^W]^T
]

for target (i) in world frame (W). A secondary geometric descriptor may be included only if it is explicitly selected in advance, for example an equivalent radius (r_i) or a declared ellipsoid parameter vector.

All coordinate frames must be named and documented: world/orchard frame (W), camera frame (C_k) for view (k), and any renderer-specific frame. Units must be SI. Handedness, axis direction, transform convention and pixel-coordinate origin must be fixed and tested.

For a rigid transform from camera (C_k) to world (W),

[
mathbf{p}^{W} = mathbf{T}^{W}_{C_k}mathbf{p}^{C_k},
]

where (mathbf{T}^{W}_{C_k}in SE(3)). The transform chain and its direction must be validated with synthetic landmarks before any dataset is accepted.

The coconut geometry should be parameterized using a mesh family rather than a single perfect sphere. If a sphere or ellipsoid approximation is used for a baseline, it must be labelled as an approximation and its geometric bias measured against the underlying mesh. A target-centre definition must be mathematically unambiguous (e.g., mesh-volume centroid or a declared canonical object-frame origin); these definitions are not interchangeable.

### 3.3 Synthetic orchard-scene generation

The generator should include:

- **Coconut geometry:** parameterized size, aspect ratio, surface irregularity and object-frame origin, with independently sampled object identities.
- **Cluster structure:** variable target count, spacing, overlap, depth ordering and orientation.
- **Occluders:** leaf/frond-like and branch-like meshes, other coconuts, and controlled foreground/background clutter.
- **Camera system:** calibrated pinhole or explicitly declared camera model, image resolution, intrinsics, extrinsics, pose trajectories and inter-view overlap.
- **Imaging conditions:** illumination direction/intensity, shadows, material response, blur, noise and exposure changes.
- **Depth conditions:** quantization, range-dependent noise, missing pixels, flying pixels and invalid-depth regions using a declared sensor forward model.
- **Scene diversity:** different tree/cluster layouts, object geometry seeds and camera trajectories to support independent grouped splits.

The generator must save, for every scene and view: random seed, object and scene IDs, mesh and material versions, transforms, camera intrinsics/extrinsics, depth settings, occluder geometry, renderer/version, configuration hash, and output SHA-256. The generator must not reuse the same object/scene identity across partitions.

No dataset size or parameter range is specified here because no executed generator or approved parameter envelope has been verified. Ranges must be declared in configuration files before generation and must be broad enough to test the stated claims without implying that the simulation represents all real orchards.

### 3.4 Automatic geometric ground truth

The primary synthetic ground truth is derived from:
- known object-frame geometry and object-to-world transforms;
- the declared canonical target-centre definition;
- mesh surface geometry;
- camera calibration and camera-to-world transforms;
- renderer depth and deterministic projection;
- deterministic visibility and occlusion calculations.

For a point in camera coordinates ((X,Y,Z)), the pinhole projection is:

[
u = f_x X/Z + c_x,qquad v = f_y Y/Z + c_y,
]

subject to the declared camera model and valid-depth domain. The inverse projection of a valid depth pixel is:

[
X = (u-c_x)Z/f_x,qquad Y = (v-c_y)Z/f_y.
]

The implementation must account for the renderer's pixel-centre convention, depth definition (axial depth versus ray distance), clipping planes and invalid-value encoding. A unit test must project known 3D landmarks into each camera and back-project them within a predeclared numerical tolerance.

**Critical separation:** the model receives only sensor-available inputs (e.g., RGB, depth, camera calibration when declared available). It must not receive target transforms, hidden mesh vertices, simulator object IDs, occlusion oracle masks or test metadata unless that field is explicitly part of the intended deployed input. Oracle fields are reserved for labels, diagnostics and evaluation.

### 3.5 Observability and UNKNOWN state

A target can exist in the simulator but be unobservable in a particular camera set. The protocol must distinguish:
- **visible and sufficiently constrained:** enough valid sensor evidence exists to estimate the declared target representation;
- **partially visible:** some surface is observed, but centre estimation may be weakly constrained;
- **fully occluded:** no target evidence is visible in the available views;
- **depth-invalid or calibration-invalid:** image evidence exists but cannot support a valid metric 3D estimate;
- **ambiguous correspondence:** multiple targets or views cannot be associated with sufficient confidence.

A deterministic observability rule must be specified before experiments. Candidate variables include visible-surface fraction, number and angular diversity of valid views, depth coverage, triangulation geometry and calibration uncertainty. These variables must be computed from simulator oracle data for reference stratification, but only observable sensor-side diagnostics may be inputs to the deployed abstention rule.

Fully occluded targets must not be scored as ordinary localization failures if the declared task contract says the target is unobservable; they must be reported in a separate detection/observability accounting. Conversely, the system must not silently omit such targets. Report both target-level recall/coverage and localization error conditional on accepted estimates.

### 3.6 Baselines

At minimum, implement and document:

1. **Single-view RGB geometric baseline:** 2D target centre or mask centroid with a declared depth source, if depth is available; otherwise it cannot produce metric depth and must return UNKNOWN rather than invent range.
2. **Single-view RGB-D centroid:** back-project valid target-mask depth pixels and compute a robust 3D centroid, with depth filtering fixed on validation data.
3. **Single-view robust geometric fit:** fit a declared sphere/ellipsoid or local surface model to visible point-cloud samples; report model-fit failure and bias under partial visibility.
4. **Multi-view point-cloud fusion:** transform per-view valid points into the common frame, associate observations using a declared geometric rule and aggregate only when consistency checks pass.
5. **Optional learned detector/segmenter plus geometry:** only after license, model-weight, input/output and commercial-use review. Any pretrained weights require file-level provenance and rights approval. The learned model is not mandatory.

Baselines must share the same camera inputs and calibration assumptions where a fair comparison is claimed. If one baseline receives additional sensors or privileged information, report that difference explicitly.

### 3.7 Proposed uncertainty estimation

The system should produce a location estimate (hat{mathbf{p}}_i^W) and an uncertainty representation. Candidate outputs include a covariance matrix (mathbf{Sigma}_i), axis-aligned prediction intervals or empirical error quantiles. The output format must be frozen before testing.

For a geometric transformation (mathbf{y}=g(mathbf{x})), first-order covariance propagation may be approximated as:

[
mathbf{Sigma}_{y}approx mathbf{J}_{g}mathbf{Sigma}_{x}mathbf{J}_{g}^{T},
]

where (mathbf{J}_{g}) is the Jacobian evaluated at the estimated input state. This approximation is not automatically valid under severe nonlinearity, multimodal correspondence or gross outliers. Calibration uncertainty, depth uncertainty and correspondence uncertainty must not be silently omitted.

Uncertainty calibration is evaluated by empirical coverage of nominal prediction regions, interval width and error-versus-confidence behaviour. Report coverage by range, occlusion, target spacing and calibration perturbation. A scalar confidence score alone is not a calibrated 3D uncertainty estimate.

### 3.8 Data partitioning and leakage prevention

Partition by independent scene, object identity and camera trajectory—not by individual image. All views, crops, depth maps and derived representations from the same base scene must remain in one partition.

- **Training:** object identities, cluster layouts and camera trajectories used for fitting.
- **Validation:** independent identities/scenes used for model selection, uncertainty calibration and abstention thresholds.
- **Locked test:** unseen identities, layouts and predeclared parameter combinations.
- **Stress test:** separate strata for severe occlusion, longer range, depth corruption, calibration drift, low overlap and adverse illumination.

The split manifest must be generated before training, versioned and hashed. Test scenes must not be used to tune thresholds, select model checkpoints, modify the target-centre definition or alter the observability rule.

### 3.9 Metrics

**Detection and association**
- 2D precision/recall and AP at predeclared IoU thresholds, if object detection is included;
- instance association accuracy across views;
- target-level recall, including explicit counts of missed and UNKNOWN targets.

**3D localization**
- Euclidean centre error in metres or millimetres;
- axis-wise bias and RMSE;
- median, 90th and 95th percentile error;
- error stratified by range, visible fraction, cluster spacing and depth quality.

**Geometric reconstruction**
- surface Chamfer distance or another predeclared mesh/point-cloud metric;
- surface completeness and accuracy, with visible-surface and full-object reconstruction reported separately;
- geometric fit failure rate.

**Uncertainty and abstention**
- empirical coverage of nominal 3D prediction regions;
- interval/region size;
- risk–coverage curve and area under the risk–coverage curve, with exact definition;
- accepted-prediction error and high-percentile tail error;
- UNKNOWN rate and observability-stratified recall.

**Robustness and resources**
- performance under calibration perturbation, missing depth and multi-view misalignment;
- runtime, peak memory, CPU/GPU configuration and software versions.

The statistical unit should be the independent scene or object identity, not each correlated image. Confidence intervals should use a predeclared scene-level bootstrap or another justified clustered procedure. Report all seeds and failures.

### 3.10 Ablations and negative controls

Planned ablations:
- RGB only versus RGB-D;
- single-view versus multi-view;
- centroid versus robust geometric fit versus point-cloud fusion;
- calibrated versus perturbed camera extrinsics;
- ideal depth versus range-dependent noise and missing-depth patterns;
- low, medium and high occlusion strata defined before test;
- known versus held-out cluster spacing and target geometry;
- uncertainty output enabled versus disabled;
- abstention enabled versus forced prediction;
- oracle correspondence versus deployable correspondence, reported separately to quantify the correspondence ceiling.

Negative controls:
- shuffle view-to-camera associations;
- perturb coordinate-frame direction or calibration deliberately to confirm that validation catches transform errors;
- randomize target-to-instance correspondence;
- provide background-only or target-absent scenes;
- test whether scene IDs, render seeds, file ordering or other metadata leak labels;
- compare against a trivial constant-centre or mean-depth predictor.

A negative control that unexpectedly performs well is a trigger for leakage investigation, not a result to explain away.

### 3.11 Synthetic-to-real limits and physical evaluation

Synthetic performance does not establish real-world accuracy. A later physical evaluation requires:
- lawfully sourced imagery and depth data with per-file commercial-use and AI-training rights;
- provenance, privacy review, licence records and SHA-256;
- independently calibrated geometric references, with measurement uncertainty;
- documented camera calibration and sensor operating conditions;
- separate reporting from synthetic results.

No human annotation or manual label correction is permitted under the current research policy. If a real dataset lacks independent geometric reference data, it may support qualitative domain inspection only and must not be used to claim quantitative localization accuracy. If the available reference method requires manual labels, it is outside the approved protocol unless the research owner explicitly changes the policy.

### 3.12 Compute and implementation constraints

The intended implementation is zero-cost and local-first. Use CPU-compatible geometric baselines first. Optional learned models must fit the available hardware and must not require paid APIs, hosted GPUs, paid cloud storage, paid software or mandatory online services. Record exact dependency versions and licenses, including transitive dependencies. No training or runtime performance is claimed in this draft.

### 3.13 Reproducibility and data integrity

Every generated sample and experiment must be traceable to:
- source revision and generator version;
- configuration file and configuration hash;
- random seed;
- object/scene/camera identifiers;
- coordinate-frame and unit definitions;
- renderer and dependency versions;
- split manifest;
- model checkpoint and training configuration hashes, if applicable;
- output metrics and logs;
- SHA-256 for source assets and generated artifacts.

A clean local rerun must reproduce the split manifest and deterministic labels. Where rendering is nondeterministic across hardware or software, record the relevant environment and quantify the difference rather than claiming bitwise reproducibility.

---

## 4. Results

**No experiments have been run or verified for this manuscript. No numerical results are available.**

The following tables are mandatory result slots. They must remain marked NOT RUN until supported by traceable experiment outputs.

### 4.1 Dataset and scene-generation audit

| Item | Result | Evidence status |
|---|---:|---|
| Independent object identities | NOT RUN | NOT YET VERIFIED |
| Independent scene layouts | NOT RUN | NOT YET VERIFIED |
| Camera trajectories | NOT RUN | NOT YET VERIFIED |
| Occlusion strata and visible-fraction distribution | NOT RUN | NOT YET VERIFIED |
| Depth-noise and missing-data distributions | NOT RUN | NOT YET VERIFIED |
| Split leakage audit | NOT RUN | NOT YET VERIFIED |
| Label/projection unit tests | NOT RUN | NOT YET VERIFIED |

### 4.2 3D localization performance

| Method | Centre MAE | Centre RMSE | P95 error | Coverage | Status |
|---|---:|---:|---:|---:|---|
| Single-view RGB-D centroid | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT YET VERIFIED |
| Single-view robust geometric fit | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT YET VERIFIED |
| Multi-view point-cloud fusion | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT YET VERIFIED |
| Optional learned perception + geometry | NOT RUN | NOT RUN | NOT RUN | NOT RUN | NOT YET VERIFIED |

### 4.3 Condition-wise analysis

| Condition | Required reporting | Status |
|---|---|---|
| Range | Error and uncertainty by predeclared distance bins | NOT RUN |
| Partial occlusion | Error, recall and coverage by visible fraction | NOT RUN |
| Full occlusion | UNKNOWN handling and target accounting | NOT RUN |
| Cluster overlap | Association and centre error | NOT RUN |
| Depth corruption | Error under noise/dropout/invalid pixels | NOT RUN |
| Calibration perturbation | Error and uncertainty calibration | NOT RUN |
| Multi-view overlap | Error versus view count and angular diversity | NOT RUN |

### 4.4 Uncertainty and abstention

| Metric | Result | Status |
|---|---:|---|
| Nominal interval/region coverage | NOT RUN | NOT YET VERIFIED |
| Mean uncertainty-region size | NOT RUN | NOT YET VERIFIED |
| Accepted-prediction P95 error | NOT RUN | NOT YET VERIFIED |
| Prediction coverage | NOT RUN | NOT YET VERIFIED |
| Risk–coverage curve | NOT RUN | NOT YET VERIFIED |
| UNKNOWN rate by observability stratum | NOT RUN | NOT YET VERIFIED |

No result may be populated from illustrative values, expected performance, literature-reported numbers or model-generated estimates.

---

## 5. Discussion Framework

### 5.1 Interpretation of localization performance

Once experiments are completed, results should be interpreted in relation to the target representation and observability assumptions. Lower mean error alone is insufficient if a method produces rare but very large errors under severe occlusion. Median and tail errors, coverage, failure rates and UNKNOWN decisions must be considered together.

### 5.2 Multi-view benefit and its limits

Multi-view fusion can improve geometric constraints only when camera transforms, view overlap and target correspondence are reliable. Additional views can also introduce mismatches, duplicated points or calibration error. The discussion must distinguish the benefit of additional geometric information from the benefit of privileged oracle correspondence. If multi-view gains disappear under deployable correspondence, the paper must report that negative result.

### 5.3 Uncertainty and observability

A valid system should recognize when its inputs do not constrain the target state. An uncertainty estimate that is narrow but poorly calibrated is not useful evidence. Full occlusion, insufficient depth and ambiguous target identity should trigger explicit UNKNOWN decisions under the frozen task contract. The paper must report how often this occurs and whether abstention meaningfully reduces high-error predictions.

### 5.4 Synthetic-to-real limitations

A procedural orchard may not reproduce the full distribution of coconut geometry, surface appearance, foliage, weather, sensor artifacts or camera mounting conditions. Synthetic results can establish correctness within the declared simulator envelope, but cannot establish physical accuracy. A later real-world study requires lawful data, independent references and separate evaluation.

### 5.5 Safety and downstream boundaries

A 3D centre estimate is not a grasp point, arm-reachability result, collision-free path or permission to actuate a harvesting mechanism. Those are separate engineering and safety problems. C02 outputs must not be used as sole authority for robotic motion without independent downstream sensing, planning, collision checking and safety validation.

---

## 6. Threats to Validity

1. **Geometry validity:** the simulated coconut mesh family may not represent field geometry.
2. **Rendering validity:** synthetic appearance and depth artifacts may differ from real camera behavior.
3. **Ground-truth validity:** incorrect coordinate transforms, depth conventions or centre definitions can corrupt all labels.
4. **Observability circularity:** an oracle-derived visibility rule could make the evaluation unrealistically easy if leaked into model inputs.
5. **Correspondence bias:** oracle multi-view matching can overstate deployable performance.
6. **Split leakage:** shared objects, scenes, camera paths or render seeds across partitions can inflate performance.
7. **Metric bias:** aggregate mean error can hide severe failures in high-occlusion conditions.
8. **Calibration bias:** uncertainty calibrated on validation data may fail under unseen geometry or sensor shifts.
9. **Compute bias:** resource constraints may limit the learned-model comparison; this must be disclosed.
10. **Prior-art incompleteness:** the current literature sample is preliminary and does not support novelty or freedom-to-operate conclusions.

---

## 7. Conclusion

This manuscript defines a synthetic-first research protocol for occlusion-aware 3D coconut localization and geometric reconstruction. Its central requirements are a frozen target geometry, traceable simulator-derived reference data, calibrated coordinate transforms, grouped evaluation splits, comparison of RGB/RGB-D and multi-view geometric baselines, uncertainty calibration and explicit UNKNOWN handling for unobservable targets. The current document is a working study design: no implementation, dataset, training, experiment, novelty clearance or physical validation is verified. The next research gate is to complete the claim-level prior-art review and freeze the geometric target and observability definitions before building the generator. The scope remains limited to localization and geometry; it does not establish reachability, collision-free manipulation or safe harvesting.

---

## 8. Data, Code, Ethics and Declarations

### Data availability
No dataset has been generated or released for this manuscript. Future synthetic data release is conditional on generator validation, asset/dependency licence review, reproducibility checks and repository publication. External real data may be used only after per-file rights, provenance, privacy and SHA-256 checks.

### Code availability
No C02 implementation is verified at this stage. The intended implementation is zero-cost and local-first. Repository path, source revision, dependency manifest and reproducible commands must be added after implementation.

### Funding
[To be completed by the human author. Do not imply funding that has not been received.]

### Conflicts of interest
[To be completed by the human author.]

### Author contributions
[To be completed by the human author using the target journal's taxonomy.]

### Ethics and data protection
No human participants are required for the proposed synthetic experiment. Any later real imagery must undergo privacy, consent/permission and data-rights review appropriate to its source and jurisdiction.

### Use of AI tools
[Disclose any AI-assisted drafting, coding or analysis in accordance with the target journal's current policy. Human authors remain responsible for all claims, citations, code and results.]

---

## 9. References — Preliminary Screening Set

The references below are discovery leads only. Bibliographic metadata, full text, licence, version, corrections/retractions and claim-level relevance must be checked before submission. Do not infer reuse rights from public availability.

1. Liu, Z., Abeyrathna, R. M. R. D., Sampurno, R. M., Nakaguchi, V. M., and Ahamed, T. (2025). “A new occlusion-avoidance and dual-view fruit localization method with a 6-DoF manipulator for orchard harvesting.” *Computers and Electronics in Agriculture*, 237(B), 110634. https://doi.org/10.1016/j.compag.2025.110634
2. “Occluded Apple Fruit Detection and Localization with a Frustum-Based Point-Cloud-Processing Approach for Robotic Harvesting.” *Remote Sensing* (2022), 14(3), 482. https://www.mdpi.com/2072-4292/14/3/482
3. Hu, S., Sun, M., Zhao, C., and Xiong, Y. (2026). “Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions.” *Computers and Electronics in Agriculture*, 241, 111221. https://doi.org/10.1016/j.compag.2025.111221
4. “Detect, segment, cluster: Apple localization for robotic harvesting in complex orchards.” *Smart Agricultural Technology* (2025), 12, 101642. https://doi.org/10.1016/j.atech.2025.101642
5. Wang, H., Zhang, G., Cao, H., Hu, K., Wang, Q., Deng, Y., Gao, J., and Tang, Y. (2025). “Geometry-Aware 3D Point Cloud Learning for Precise Cutting-Point Detection in Unstructured Field Environments.” *Journal of Field Robotics*, 42, 3063–3076. https://doi.org/10.1002/rob.22567
6. Divyanth, et al. (2022). “Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting.” *Foods*, 11(23), 3903. https://doi.org/10.3390/foods11233903
7. “A new multi-class coconut cluster detection method for robotic picking under occlusion.” (2025). Bibliographic metadata and DOI to be verified from the publisher record before citation.

---

## 10. Pre-Submission Evidence Gate

| Gate | Required evidence | Current status |
|---|---|---|
| Canonical scope | Exact C02 title, owner, scope and exclusions match registry | DOCUMENTED |
| Geometric target definition | Frozen centre/surface representation, units and coordinate frames | NOT YET VERIFIED |
| G1 literature review | Search log, screened full texts, closest-work claim chart | HOLD |
| Patent review | Relevant families and claim-level comparison | NOT YET VERIFIED |
| Synthetic GT | Generator state, mesh transforms, camera calibration and depth/projection tests | NOT YET VERIFIED |
| Generator implementation | Versioned code/configuration and deterministic local run | NOT YET VERIFIED |
| Dataset | Provenance, grouped splits, hashes and leakage audit | NOT YET VERIFIED |
| Rights review | Per-file source/asset/dependency licence and commercial-use review | NOT YET VERIFIED |
| Baselines | Reproducible RGB, RGB-D and multi-view geometric implementations | NOT YET VERIFIED |
| Uncertainty | Calibration method and coverage evaluation | NOT YET VERIFIED |
| Experiments | Locked test, ablations, negative controls and statistical analysis | NOT YET VERIFIED |
| Physical validation | Independent calibrated references and separate real-world test | NOT YET VERIFIED |
| Journal selection | Current scope, quartile, licence and zero mandatory fees | NOT YET VERIFIED |
| Manuscript audit | Claim-to-evidence mapping, citation verification and author approval | NOT YET VERIFIED |

**Current decision:** C02 remains a research candidate with novelty HOLD. The manuscript is a working draft only. The next permissible step is to freeze the target geometry and observability contract, then complete claim-level prior-art screening before implementation.
