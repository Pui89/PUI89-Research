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
