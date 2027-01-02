# C02 Supplementary Materials

This file contains material moved from the Main Paper to preserve the eight-page main-article limit without deleting the underlying technical record. It is supplementary, not additional empirical evidence.

## Extended figure set

![Figure 2. Shared 12-topic experimental design](../figures/PUI89_Fig2_Experimental_Design.svg)

![Figure 3. Simulator, sensor model and independent ground-truth separation](../figures/PUI89_Fig3_Simulator_GroundTruth_Separation.svg)

![Figure 4. C02 localization error across five synthetic seeds](../figures/C02_Fig4_Seedwise_Localization_Error.svg)

![Figure 5. C02 nominal 95% uncertainty coverage across five synthetic seeds](../figures/C02_Fig5_Uncertainty_Coverage.svg)

---

## Appendix A — Multi-view geometry and uncertainty estimands

For view (v), a world point (Xinmathbb{R}^3) projects to homogeneous image coordinates (u_vsim K_v[R_vmid t_v]	ilde X), where (K_v) is the intrinsic calibration matrix and ((R_v,t_v)) is the camera pose. With known cross-view correspondences, the geometric estimate is obtained by minimizing reprojection error:
[
hat X=argmin_Xsum_{vinmathcal V_{mathrm{visible}}}w_vleft|u_v-pi(K_v[R_vmid t_v]	ilde X)ight|_2^2.
]
This formulation presupposes correct correspondences and calibrated poses. It does not include the detection/matching problem and therefore must not be described as a complete perception pipeline.

Let (Sigma_u) denote the covariance of image-point and calibration perturbations. A local first-order covariance approximation is (Sigma_Xapprox(J^	op WJ)^{-1}), where (J) is the Jacobian of the stacked reprojection residual with respect to (X) and (W) is the residual precision matrix. This approximation is meaningful only where the geometry is locally observable and the linearization is adequate. Poor triangulation angles, low visibility and near-singular (J^	op WJ) should produce a flagged or UNKNOWN estimate rather than an artificially precise point.

For each independent orchard/scenario group (g), define the maximum localization error (E_g=max_{iin g}|hat X_i-X_i^{GT}|_2). Group-level coverage at nominal level (1-alpha) is (Pr(E_gle q_{1-alpha})), evaluated on held-out groups. Report mean, median and P95 3D error, reprojection error, coverage, interval width and error stratified by range and occlusion. Calibration perturbation, RGB-only/RGB-D, single-/multi-view and occlusion ablations must be separated.

The current study's known-correspondence synthetic geometry does not establish detector performance, real-camera calibration quality, fruit reachability or manipulation safety. C02-R reachability and C02-S safety/recovery require their own ground truth and acceptance tests and cannot inherit C02 localization metrics.

---

## Reviewer-round refinement — geometry, uncertainty and localization boundary
A reproducible reconstruction study must declare world/camera/object frames, handedness, transform direction, units, camera intrinsics, distortion and calibration provenance. For world point X and camera pose (R,t), ideal projection is u ~ K(RX+t); the reported 3D error is meaningful only when prediction and ground truth share the same frame and units. Uncertainty should include correspondence, calibration and pose components. A first-order approximation Sigma_X ≈ J Sigma_z J^T should be checked against Monte Carlo perturbation in occluded or near-degenerate geometry. Report median, P90/P95, axis-wise bias and prediction-region coverage together with region size; large regions can trivially achieve coverage without useful localization. Freeze calibration on a disjoint partition and bootstrap independent scene/geometry groups, not correlated views. The existing group-bootstrap result—nominal lower-bound coverage achieved in only three of ten seeds—must remain prominent. Negative controls should break correspondence identity or perturb calibration beyond the declared envelope. Most importantly, 3D localization does not prove manipulator reachability, collision-free motion or safe harvesting. C02-R and C02-S remain subordinate studies with separate kinematic, swept-volume, force-limit and physical evidence gates.

**Reviewer decision:** Major revision. The synthetic triangulation result is a controlled geometry study, not a complete orchard perception system; uncertainty instability is a substantive finding.

---

### 7.9 Ten-seed portfolio geometry replication

The all-12 portfolio run independently generated ten C02 synthetic replicates (1,200 records per seed). Mean 3D position error was 0.06933 ± 0.00395 m; P95 error was 0.21954 ± 0.02405 m; range MAE was 0.06911 ± 0.00395 m; and reprojection RMSE was 0.19666 ± 0.00646 px. Nominal 95% position and range point coverage averaged 96.98% and 97.12%, respectively. Although group-bootstrap intervals were estimable in all ten seeds, the position-coverage lower bound reached 95% in only 3/10 seeds. The result therefore does not establish robust group-level nominal calibration. The 4.50 m single-view comparator is a weak sanity check, not a state-of-the-art benchmark. All measurements remain synthetic pinhole-projection results with known calibration and correspondences. See the [portfolio evidence audit](../evidence/ALL12_TEN_SEED_SYNTHETIC_EVIDENCE_AUDIT_20270102.md).

![Figure C02. Empirical 95% position coverage and within-seed scenario-group bootstrap intervals across ten seeds.](../figures/C02_group_bootstrap_coverage.svg)


---

### 7.8 Group-max conformal comparison

To test the closest recent uncertainty-calibration direction, a group-max split-conformal comparator was implemented locally on the same five archived C02 seeds. For each KNOWN record, the nonconformity score was the 3D position error divided by its deterministic 64-draw Monte Carlo 95% position radius. The calibration score for each validation scenario group was the maximum record score in that group. A finite-sample 95% quantile was fitted on validation groups only and evaluated on the held-out test groups. The comparator and current scale selector use the same Monte Carlo score family; the calibration rule is the changed factor. This is not a reproduction of Dong and Li (2026).

| Seed | Calibration groups | Test groups | Group-max conformal group coverage | Existing scale-1.25 group coverage | Mean conformal radius (m) | Existing mean radius (m) |
|---:|---:|---:|---:|---:|---:|---:|
| 18901 | 19 | 36 | 100.00% | 83.33% | 0.2979 | 0.1973 |
| 28901 | 20 | 36 | 94.44% | 83.33% | 0.2470 | 0.1989 |
| 38901 | 20 | 36 | 94.44% | 86.11% | 0.2422 | 0.2031 |
| 48901 | 20 | 36 | 91.67% | 86.11% | 0.2274 | 0.2022 |
| 8901 | 19 | 36 | 97.22% | 83.33% | 0.2493 | 0.2141 |
| **Mean** | **19.6** | **36** | **95.56%** | **84.44%** | **0.2528** | **0.2031** |

Mean record-level coverage was 99.24% for the group-max comparator versus 97.20% for the current selector. The conformal comparator's mean radius was 24.4% larger. In all five seeds, the finite-sample quantile was the maximum validation-group score because only 19–20 calibration groups were available. The test group coverage was below 95% in one seed (91.67%) and therefore does not support a claim of consistently attained 95% group coverage. Wilson intervals are wide with only 36 test groups per seed.

This is a negative result for the existing scale selector's group-level coverage, and a conservative improvement for the simple group-max comparator. Group exchangeability remains an assumption; the comparator is not a faithful reproduction of Dong and Li's visibility-aware geometric/photometric method. Full per-seed outputs and limitations are in [the group-conformal evidence record](../evidence/C02_GROUP_CONFORMAL_COMPARISON_20270101.md). The reproducible implementation is [c02_group_conformal_baseline.py](../../../research_tools/c02_group_conformal_baseline.py).
