# C02 — Deep Literature and Preliminary Patent Claim-Level Screen

**Date:** 19 December 2026  
**Canonical topic:** C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction  
**Product:** Coconut Harvest AI  
**Repository:** `Pui89/PUI89-Research`  
**Branch:** `research/c02-claim-level-screen-20261219`  
**Status:** DOCUMENTED / TARGETED DEEP SCREEN — G1 HOLD; NO NOVELTY PASS; NO LEGAL OPINION.  
**Scope authority:** Canonical 12-topic registry v1.1 dated 19 December 2026. This dossier does not change the topic title or scope.

## 1. Decision

**C02 remains HIGH COLLISION / HOLD. Novelty PASS is not supported.**

A newly surfaced patent application, CN122550671A (published 11 August 2026), claims RGB-D-based 3D center localization of spherical fruit using depth filtering, back-projection, local point-cloud construction, spherical geometric constraints, radius priors, clustering and confidence-weighted fusion. This is a close technical collision with broad C02 formulations involving fruit 3D localization, geometric reconstruction, occlusion handling and confidence/uncertainty.

Other close prior art includes:
- A 2025 journal paper on occlusion-avoidance fruit-center localization and dual-view localization for orchard harvesting.
- A 2026 journal paper on orchard crop surface reconstruction under weak co-visibility using geometric priors and semantic correspondences.
- CN120655820A, a 2025 pending application claiming multi-view RGB-D time series, point-cloud domains and an occlusion reconstruction model for fruit bunch picking.
- CN120937633A, a 2025 pending application claiming multimodal orchard mapping/localization, 3D point clouds and occlusion-level-based harvesting.
- Existing coconut harvesting patents disclose camera/depth-based spatial localization and cutting-point localization, although their claims focus primarily on machine/harvesting arrangements or operational cutting-point methods rather than the full C02 research task.

**No claim is made that any single reference anticipates every element of C02.** This is a claim-element triage chart, not a legal novelty, validity, freedom-to-operate or infringement opinion.

## 2. Canonical scope and boundary

C02 canonical title: **Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction**.

Canonical scope: localize visible coconut targets in 3D and quantify geometric/range uncertainty under occlusion and multi-view changes.

Canonical automatic GT: known 3D object geometry/transforms, camera calibration and rendered depth.

Explicit boundary: localization is not reachability, collision-free manipulation or safe harvesting.

This review must not expand C02 into:
- harvest readiness, biological maturity or internal coconut quality (C01 boundary);
- arm reachability, grasp planning, collision-free manipulation or harvesting safety;
- generic orchard SLAM or generic multi-view reconstruction without a C02-specific outcome;
- temporal 4D mapping as a replacement for the canonical C02 task.

## 3. Closest journal literature — full-text access and appraisal status

### L1. Liu et al. (2025), dual-view fruit localization under occlusion

**Reference:** Z. Liu et al., “A new occlusion-avoidance and dual-view fruit localization method with a 6-DoF manipulator for orchard harvesting,” *Computers and Electronics in Agriculture*, 237 (2025), 110634. DOI: https://doi.org/10.1016/j.compag.2025.110634

**Accessible full-text page sections reviewed:** title, abstract, introduction, research overview/section snippets, discussion/conclusion snippets and references. The web-readable page did not expose all detailed methods and result tables in this review.

**Disclosed elements:**
- HSV segmentation within detected fruit bounding boxes to identify an optimal surface measurement point under occlusion.
- Geometric estimation of fruit centre from the selected surface measurement point.
- Integration of local and global views.
- k-d tree matching of the same fruit across views.
- Dynamic coordinate transformation based on manipulator kinematics.
- Reported 95% success for measurement-point identification under occlusion and centre-position RMSE from 3.13 mm at 30 cm to 24.72 mm at 150 cm.

**C02 overlap:** fruit centre localization, occlusion, geometric inference, multi-view correspondence and coordinate transformation are directly close.

**Potential distinction not established:** coconut-specific non-spherical geometry, calibrated uncertainty/observability output and deterministic geometry-ground-truth stress testing. The paper must be checked in full PDF before concluding these are absent.

**Source:** https://www.sciencedirect.com/science/article/pii/S0168169925007409

### L2. Liu et al. (2026), orchard surface reconstruction under weak co-visibility

**Reference:** W. Liu et al., “Surface reconstruction of orchard crops under weak covisibility enhanced by iterative semantic cues and geometric priors,” *Computers and Electronics in Agriculture*, 251 (2026), 111989. DOI: https://doi.org/10.1016/j.compag.2026.111989

**Accessible text reviewed:** publisher search-result abstract/highlights only; publisher full page could not be opened in this review. Full-text appraisal remains incomplete.

**Disclosed elements:** 3D crop surface reconstruction in occluded/weakly visible orchards; geometric priors to align point clouds with limited viewpoint overlap; semantic correspondences across views; progressive refinement.

**C02 overlap:** weak co-visibility, geometric priors, cross-view association and orchard crop reconstruction.

**Potential distinction not established:** target-level coconut localization and calibrated range uncertainty may be different outputs, but a full-text comparison is required.

**Source:** https://www.sciencedirect.com/science/article/pii/S0168169926005843

### L3. Wang et al. (2025), geometry-aware 3D point-cloud localization

**Reference:** H. Wang et al., “Geometry-Aware 3D Point Cloud Learning for Precise Cutting-Point Detection in Unstructured Field Environments,” *Journal of Field Robotics* 42 (2025), 3063–3076. DOI: https://doi.org/10.1002/rob.22567

**Accessible text reviewed:** publisher abstract/content summary only; full publisher page could not be opened.

**Disclosed elements:** geometry-aware point-cloud learning for fruit picking-point localization; multi-view point-cloud stitching; field evaluation under varying occlusion.

**C02 overlap:** geometry-aware 3D point clouds, fruit localization and occlusion in unstructured orchards.

**Potential distinction not established:** C02 localizes coconut targets rather than cutting points; however, this difference alone does not establish novelty.

**Source:** https://onlinelibrary.wiley.com/doi/10.1002/rob.22567

### L4. Liang et al. (2024), occlusion-aware fruit segmentation under shape prior

**Reference:** J. Liang et al., “Occlusion-aware fruit segmentation in complex natural environments under shape prior,” *Computers and Electronics in Agriculture* (2024), 108620. DOI: https://doi.org/10.1016/j.compag.2024.108620

**Accessible text reviewed:** publisher abstract and highlights.

**Disclosed elements:** shape-prior-based fruit segmentation in complex scenes, including partial occlusion, slice occlusion and self-occlusion; shape priors are described as adjustable across fruit species.

**C02 overlap:** occlusion handling and shape-prior-based fruit geometry. This weakens any broad claim that simply adding a coconut shape prior is novel.

**Source:** https://www.sciencedirect.com/science/article/abs/pii/S0168169924000115

## 4. Preliminary patent claim-element chart

This table compares visible independent claim 1 or the core independent method claim where available. It is not a claim construction and does not assess equivalents, prosecution history, family members or legal status in every jurisdiction.

| Reference / independent claim | 3D fruit localization | RGB-D / depth back-projection | Occlusion handling | Geometric prior / point cloud | Multi-view / sensor fusion | C02 collision assessment |
|---|---|---|---|---|---|---|
| **CN122550671A**, claim 1 (2026; pending application) | Yes — spherical fruit 3D centre | Yes | Yes — depth filtering under foliage occlusion | Yes — point cloud, spherical geometry, radius prior, centre fusion | RGB-D; binocular acquisition described | **Very high** for broad C02 claim; closest direct 3D centre-localization claim found |
| **CN120655820A**, claim 1 (2025; pending application) | Yes — fruit bunch structure/picking target model | Yes — multi-view RGB-D time series | Yes — occlusion reconstruction model | Yes — point-cloud domains, spatial clustering, axes/reference lines | Yes — multi-view IoT vision nodes | **High** for multi-view + occlusion + 3D fruit reconstruction |
| **CN120937633A**, claim 1 (2025; pending application) | Yes — orchard 3D map and target positioning context | Depth camera plus LiDAR/point cloud | Yes — apple occlusion assessment/classification | Yes — 3D point-cloud orchard map | Yes — binocular, LiDAR, IMU, GNSS-RTK, depth camera | **High** for broad multimodal orchard 3D localization/occlusion |
| **CN117501990B**, claim 1 (granted; publication family shown in search) | Yes — 3D target/occluder position used for picking | RGB + X-ray fusion; depth registration appears in dependent claim | Yes — fully/partially shielded fruit | 3D position of shielding object and target | RGB + X-ray | **Medium-high** for occluded fruit position recovery; different sensing and claim details |
| **CN110298914B**, canopy mapping claims (granted) | Indirect — fruit-tree canopy mapping | RGB-D | Semantic tree/environment segmentation | 3D point cloud and octree map | RGB-D + camera motion/IMU | **Medium** for generic orchard 3D mapping; not target coconut-centre localization |
| **CN107102345A**, coconut cutting-point localization | Yes — coconut/cutting point position in operational process | Image recognition; coordinate derived from image geometry | Not the central claim element | Tree/coconut spatial context | Not established in surfaced claim | **Medium** for coconut-specific localization; different task/output |
| **US20260083061A1**, multi-arm robotic harvesting apparatus | Yes — optical fruit localization and laser triangulation described | RGB-D and laser-line triangulation described in specification | Branch/foliage handling and collision avoidance context | 3D localization in specification | Shared perception and dual-laser scanning | **Medium** for localization methods; main independent claim is apparatus/harvesting architecture, not a general C02 localization method |

### Claim evidence notes

**CN122550671A — claim 1:** RGB-D spherical-fruit 3D center localization; extract/filter depth; estimate initial center; back-project filtered depth into 3D point cloud; estimate centre from spherical geometry; fuse estimates. Claims 2–10 further specify median/MAD depth consistency, local depth continuity, surface normals, radius prior, clustering and confidence-weighted fusion.

**CN120655820A — claim 1:** multi-view IoT visual nodes collect 3D fruit-bunch images and RGB-D multimodal time series; fuse color/depth; create 3D outline and spatial domains; construct CNN occlusion reconstruction; determine cut-point candidates and entanglement risk. Claims 2–3 specify synchronized/calibrated multi-view nodes and conversion to point clouds.

**CN120937633A — claim 1:** collect orchard data from a robot-carried multi-sensor system; hierarchical fusion mapping/localization creates a 3D orchard map and robot pose; detect apples and classify occlusion; select harvesting arm category. Dependent claims specify binocular camera, LiDAR, IMU, GPS/GNSS-RTK and arm-end depth camera.

**CN117501990B — claim 1:** synchronized RGB and X-ray images form a complete target image; determine whether fruit is fully shielded; use 3D position of shielding object and fruit position to perform automatic picking. Dependent claims include RGB/depth registration for partially shielded targets.

**CN110298914B:** RGB-D canopy point cloud, camera motion estimated from adjacent frames and IMU fusion, factor-graph camera-pose optimization and octree canopy map. This is general orchard geometry mapping, not a direct C02 claim.

**CN107102345A:** coconut cutting-point localization based on target-tree position, estimated tree height/top region, image-based coconut recognition and relative image position of coconut/cutting point. It is coconut-specific but differs from C02's geometric reconstruction and uncertainty output.

**US20260083061A1:** the independent claim is directed to a multi-arm robotic harvesting apparatus. Its description discloses RGB-D initial localization and dual-laser triangulation. It is relevant prior art but not treated as a direct independent-method claim to C02.

## 5. Candidate differentiation hypotheses — NOT NOVELTY CLAIMS

The following are research hypotheses only. They must not be placed in a manuscript abstract as established novelty before systematic review and experiments.

### H1 — Non-spherical coconut geometry under partial visibility
Test whether an explicit coconut-specific non-spherical surface model (rather than a generic sphere/ellipsoid assumption) reduces 3D centre/range error when only controlled surface patches are visible. The 2026 spherical-fruit patent and 2024 shape-prior paper are close prior art; coconut-specific parameterization alone is not enough.

### H2 — Identifiability/observability limits, not merely a confidence score
Derive geometry-based conditions under which the visible surface patch does or does not uniquely constrain the 3D target centre. Produce calibrated error bounds only when the geometry and camera arrangement support them; otherwise output **UNKNOWN / NOT OBSERVABLE**. Compare against generic confidence-weighted RGB-D localization and conformal uncertainty calibration literature. A confidence score alone is not new.

### H3 — Counterfactual controlled benchmark
Generate paired synthetic scenes with identical coconut geometry but controlled changes in visible surface fraction, occluder placement, camera baseline, camera-pose perturbation, depth noise and calibration error. Use exact scene geometry/transforms as automatic ground truth. Measure localization error, interval coverage/calibration, failure detection and abstention quality. Keep synthetic results separate from any physical evaluation.

**Provisional candidate for the next test:** H2 + H3 together, with H1 as the object-geometry condition. This is not a conclusion that the combination is novel. It is a falsifiable study design to test whether a measurable gap remains after comparison with closest prior art.

## 6. Required experiment design before a novelty decision

1. **Scene factors:** coconut-like target geometry parameterized from documented public measurements or explicitly declared synthetic assumptions; cluster density; occluder geometry; visible surface fraction; camera intrinsics/extrinsics; baseline; range; depth noise and missing-depth patterns.
2. **Ground truth:** exact target mesh/pose, camera calibration, per-pixel visibility/occlusion, depth and target centre computed directly from the renderer. No human annotation, manual correction or pseudo-labels.
3. **Baselines:** (a) bounding-box centre + median depth back-projection; (b) visible-point centroid; (c) generic sphere fit; (d) ellipsoid fit; (e) multi-view triangulation/point-cloud registration; (f) confidence-weighted geometric fusion. Use only methods whose implementation and licences are screened before adoption.
4. **Ablations:** remove coconut-specific geometry; remove multi-view; remove occlusion visibility; remove calibration perturbation; remove uncertainty/abstention; vary visible surface fraction and camera baseline.
5. **Metrics:** 3D centre error (mm), range error (mm), normalized error by target size, success rate by visibility bin, empirical coverage of predicted error intervals, interval width, calibration error, false-confident rate and UNKNOWN/abstention utility.
6. **Counterfactual tests:** hold target pose constant while changing viewpoint/occluder; hold camera fixed while changing target pose; inject calibration/depth perturbations independently and jointly.
7. **Falsification/stop conditions:** if a generic sphere/ellipsoid or established multi-view baseline performs equivalently within predeclared confidence intervals, or if H2's observability/abstention is already disclosed by closest work, reject the proposed contribution. Do not tune thresholds on the test split.

No experiment has been run and no performance result is asserted.

## 7. Patent family and legal-review gaps

Before any Novelty PASS, a qualified patent professional should verify:
- Official publication PDFs and exact original-language claim text for CN122550671A, CN120655820A, CN120937633A, CN117501990B, CN110298914B, CN107102345A and US20260083061A1.
- Priority dates, application/publication/grant numbers, continuations/divisionals, PCT/national-phase family members and current legal status in relevant jurisdictions.
- Whether claim amendments, office actions, prosecution disclaimers or grant status alter the apparent scope.
- Additional international prior art using CPC/IPC groups and citation chaining.
- Any freedom-to-operate questions separately from publication novelty. This dossier is not an FTO opinion.

## 8. Decision record

| Gate | Result |
|---|---|
| Canonical title/scope preserved | PASS |
| Targeted closest-literature search | DOCUMENTED; incomplete |
| Accessible paper full-text appraisal | PARTIAL |
| Patent independent-claim triage | DOCUMENTED; not legal claim construction |
| Patent family/status verification | NOT YET VERIFIED |
| Claim-element distinction established | NO |
| Falsifiable candidate hypotheses | DOCUMENTED; untested |
| Synthetic benchmark implementation | NOT IMPLEMENTED in this dossier |
| Experiments / tests | NOT RUN |
| Novelty decision | **HIGH COLLISION / HOLD** |
| Q1 readiness | NOT READY |

**Final decision:** C02 is not cleared for Novelty PASS. The broad 3D coconut localization claim is crowded by close papers and patent claims. Continue only with a narrowly testable observability/identifiability study if the next full-text and patent-family review fails to find the same contribution. If no defensible claim remains, reject C02 as a first-paper candidate rather than relabel known methods as novel.

## 9. Sources

### Journal literature
- Liu et al. (2025): https://doi.org/10.1016/j.compag.2025.110634
- Liu et al. (2026): https://doi.org/10.1016/j.compag.2026.111989
- Wang et al. (2025): https://doi.org/10.1002/rob.22567
- Liang et al. (2024): https://doi.org/10.1016/j.compag.2024.108620

### Patent records
- CN122550671A (2026): https://eureka.patsnap.com/patent/CN122550671A
- CN120655820A (2025): https://eureka.patsnap.com/patent/CN120655820A
- CN120937633A (2025): https://eureka.patsnap.com/patent/CN120937633A
- CN117501990B: https://patents.google.com/patent/CN117501990B/en
- CN110298914B: https://patents.google.com/patent/CN110298914B/en
- CN107102345A: https://patents.google.com/patent/CN107102345A/en
- US20260083061A1 (2026): https://patents.google.com/patent/US20260083061A1/en

### PUI89 governing artifacts
- `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`
- `docs/q1-publication/PUI89_G1_PRELIMINARY_LITERATURE_SCREEN_12_TOPICS_20261217.md`
- `docs/q1-publication/PUI89_G1_TOPIC_STATUS_20261217.csv`
- `docs/q1-publication/PUI89_CROSS_PRODUCT_3D_OPPORTUNITY_SCREEN_20261219.md`
