# C02 — Preliminary Novelty and Prior-Art Screening

**Status: G1 HOLD — preliminary screen only, not a legal opinion.**  
**Repository commit reviewed:** `70de17572b98f8442ed4ab84b2572e2c69580de9`  
**Current C02 method:** deterministic least-squares triangulation on structured synthetic four-view pinhole projections, known correspondences, fixed calibration; 5-seed synthetic evaluation.

## Prior-art matrix

| Prior work | Established contribution | Overlap with C02 | Distinction / implication |
|---|---|---|---|
| Divyanth et al. (2022), *Foods* 11(23), 3903, DOI 10.3390/foods11233903 | Coconut cluster detection by occlusion class using 900 plantation images; mAP 0.886 | Coconut occlusion perception and harvesting context | Image detection rather than 3D multi-view triangulation; demonstrates the coconut occlusion problem is established |
| Fu et al. (2025), *Computers and Electronics in Agriculture* 231, 109979, DOI 10.1016/j.compag.2025.109979 | Integrated coconut cluster and oriented-leaf detection under occlusion | Coconut-specific occlusion-aware vision for robotic harvesting | Does not establish C02's specific four-view geometry, but weakens broad novelty claims around occlusion-aware coconut vision |
| Mehta & Burks (2016), *IFAC-PapersOnLine* 49(16), 90–95, DOI 10.1016/j.ifacol.2016.10.017 | Multi-camera fruit matching, camera subset selection, depth from reprojection-error minimization, Monte Carlo simulation | Direct methodological overlap: multi-camera localization, triangulation/reprojection error, Monte Carlo | Strong prior art against novelty of multi-camera triangulation or Monte Carlo evaluation alone |
| Liu et al. (2025), *Computers and Electronics in Agriculture* 237, 110634, DOI 10.1016/j.compag.2025.110634 | Occlusion-avoidance measurement point selection and local/global dual-view fruit localization; 95% measurement-point identification under occlusion | Occlusion-aware multi-view fruit localization | Physical orchard/6-DoF manipulator context, dynamic transforms and view matching differ from C02's fixed synthetic geometry |
| Hu et al. (2026), *Computers and Electronics in Agriculture* 241, 111221, DOI 10.1016/j.compag.2025.111221 | Calibration-enhanced dual-RGB-D multi-view fusion and matching under occlusion, physically validated in greenhouse | Multi-view calibration, occlusion, matching, 3D localization | Strong contemporary comparator; C02 lacks RGB-D, calibration estimation and physical validation |
| Dong & Li (2026), *Pattern Recognition* 180(C), 114249, DOI 10.1016/j.patcog.2026.114249 | Post-hoc split-conformal calibration for multi-view 3D reconstruction; visibility-aware residual scores and scene/group-wise calibration for dependent views | Direct overlap with C02's uncertainty-coverage and scenario-group calibration framing | Makes a generic group-wise multi-view uncertainty benchmark harder to defend as novel; C02 must identify a materially distinct coconut/occlusion-specific contribution and compare against conformal calibration, not only empirical bootstrap intervals |
| Yu et al. (2026), *Smart Agricultural Technology* 15, 102673, DOI 10.1016/j.atech.2026.102673 | Review of fruit detection, 3D localization, pose, picking-point localization and system integration | Broad field landscape | Requires claim-level positioning against the review's cited primary works |
| EP4273655B1 (Dogtooth Technologies Ltd.) | Specification describes triangulation from two or more calibrated views, multi-view pose fusion and active viewpoint selection | Directly relevant to multi-view fruit geometry | Multi-view disclosure is in the patent specification; do not assert it is verbatim in claim 1. Patent claim scope requires counsel-quality analysis |
| US20250081892A1 / US12721275B2 (USDA / Michigan State University) | Claims RGB-D + movable line-scan laser and laser triangulation for XYZ fruit centroid localization | Fruit 3D localization and triangulation | Different active laser/RGB-D apparatus; relevant patent landscape, not identical to C02 |

## Preliminary novelty finding

The present C02 implementation does **not** establish novelty for:
- multi-camera fruit localization;
- triangulation from calibrated views;
- reprojection-error-based geometric estimation;
- Monte Carlo analysis of multi-camera localization;
- occlusion-aware fruit localization as a broad concept.

The only plausible candidate is a narrowly defined, reproducible uncertainty-coverage benchmark for a four-view coconut projection model with deterministic geometry ground truth, scenario-group-disjoint splits and explicit failure/abstention analysis. This remains a hypothesis, not a cleared research gap. Existing multi-camera Monte Carlo work and recent calibration-enhanced multi-view RGB-D studies create a high bar.

## Required work before G1

1. Obtain and compare the full text of the closest primary papers, especially Mehta & Burks (2016), Liu et al. (2025) and Hu et al. (2026).
2. Build a claim-by-claim matrix covering algorithm, camera model, correspondence assumptions, calibration, occlusion model, uncertainty propagation, coverage calibration, abstention, benchmark/data release and physical validation.
3. Search relevant patent families and official registers; verify family members, legal status and independent claims. This screen is not a freedom-to-operate opinion.
4. Decide whether the benchmark contribution is sufficiently novel and useful; if not, preserve the canonical C02 scope and obtain Founder authorization before any scope change.
5. Do not mark G1 PASS, G6, professor-ready or journal-ready until the novelty claim is independently defensible.

## Sources

1. https://www.mdpi.com/2304-8158/11/23/3903
2. https://www.sciencedirect.com/science/article/pii/S0168169925000857
3. https://www.sciencedirect.com/science/article/abs/pii/S2405896316315798
4. https://www.sciencedirect.com/science/article/abs/pii/S0168169925007409
5. https://www.sciencedirect.com/science/article/abs/pii/S0168169925013274
6. https://escholarship.org/uc/item/8b06g6jx
7. https://patents.google.com/patent/EP4273655B1/en
8. https://patents.google.com/patent/US20250081892A1/en


## Additional prior-art update — 1 January 2027

A December 2026 *Pattern Recognition* article by Dong and Li (180, Part C, Article 114249; DOI 10.1016/j.patcog.2026.114249) proposes split-conformal confidence calibration for multi-view 3D reconstruction. It uses visibility-aware geometric/photometric residuals and group-wise calibration to account for cross-view and within-scene dependence, and evaluates on DTU, ETH3D and Tanks and Temples. This is directly relevant to C02's uncertainty-coverage framing. It does not duplicate C02's coconut-specific synthetic geometry task, but it weakens any claim that scenario-group calibration or uncertainty coverage alone is a novel contribution. C02 must compare its empirical validation-scale selector and group-bootstrap reporting against conformal calibration, explain why its method is scientifically distinct, and report the limits of marginal versus group-conditional coverage. **G1 remains HOLD.**

Source: https://doi.org/10.1016/j.patcog.2026.114249 (Mianqi Dong and Yi Li, *Conformalized confidence calibration for multi-view 3D reconstruction*, *Pattern Recognition*, December 2026, 180(C), 114249).

## Additional orchard prior-art update — 1 January 2027

Two December/September 2026 papers directly expand the collision zone:

9. Zhao, K., Kang, C., Rogiers, S., Ghannoum, O., and Guo, Y. (2026). “Adapting SAM3 for 3D fruit counting with cross-view contrastive learning and Hough voting.” *Computers and Electronics in Agriculture*, 251, 112325. DOI: 10.1016/j.compag.2026.112325. The method fuses multi-view evidence to count and localize occluded fruit in 3D, with synthetic orchard and real apple/greenhouse fruit datasets. It is a close collision for the broad multi-view occluded-fruit localization claim.
10. Liu, W., Chen, M., Wei, H., Xiao, H., Wang, J., Zou, X., and Luo, L. (2026). “Surface reconstruction of orchard crops under weak covisibility enhanced by iterative semantic cues and geometric priors.” *Computers and Electronics in Agriculture*, 251, 111989. DOI: 10.1016/j.compag.2026.111989. It addresses multi-view crop reconstruction under weak view overlap, semantic correspondence and geometric priors with real-orchard evidence.

**Updated interpretation:** Alongside the 2025 dual-view fruit localization paper and Dong & Li's 2026 group-wise conformal calibration, these studies establish that multi-view, occlusion-aware 3D fruit/crop localization and reconstruction are active, directly overlapping areas. C02's remaining candidate is a narrowly specified four-view coconut pinhole-projection uncertainty benchmark, not a novel triangulation or fruit-localization algorithm. The usefulness and novelty of that benchmark are still unproven. **G1 HOLD remains.**

Sources:
- https://doi.org/10.1016/j.compag.2026.112325
- https://doi.org/10.1016/j.compag.2026.111989


## Comparative baseline update — group-max conformal experiment

A local deterministic reanalysis was run over the five archived C02 datasets using the same 64-draw Monte Carlo position-radius score family as the existing selector. A finite-sample group-max split-conformal quantile was calibrated on validation scenario groups and evaluated on held-out test groups. Mean all-records-in-group coverage increased from 84.44% (existing scale 1.25) to 95.56%, while mean radius increased 24.4% (0.2031 m to 0.2528 m). Per-seed group coverage for the comparator was 100.00%, 94.44%, 94.44%, 91.67% and 97.22%; calibration groups numbered only 19–20, and the quantile was the maximum calibration-group score in every seed.

This is a synthetic comparative baseline, not a reproduction of Dong and Li (2026). It demonstrates that the existing selector does not attain 95% all-records-in-group test coverage in this experiment, and that group-max calibration trades tighter intervals for higher observed group coverage. It does not establish group exchangeability, physical calibration or novelty. The comparator and evidence are recorded in C02_GROUP_CONFORMAL_COMPARISON_20270101.md; reproducible code is research_tools/c02_group_conformal_baseline.py. G1 remains HOLD.
