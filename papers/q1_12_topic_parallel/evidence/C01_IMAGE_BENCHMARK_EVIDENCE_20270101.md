# C01 Synthetic Image Benchmark Evidence — 2027-01-01

## Dataset

- Renderer: pui89-c01-balanced-procedural-renderer-1.2.
- Images: 6,000; 96 × 96 RGB.
- Seeds: 18901, 28901, 38901, 48901, 8901.
- Classes: four operational appearance groups, 1,500 images per class.
- Object groups: 1,200; five views per group.
- Group-disjoint splits: 3,600 train / 1,200 validation / 1,200 test.
- Measured occlusion overlap: mean 0.1110; maximum 0.26927.
- Manifest SHA-256: 7eb6e47ca0b0979b0e11dee77caf08642906f6368fe4b544f4996ffbaf7d9ff3.
- Evidence class: synthetic only; no real coconut photographs.
- Independent validation: PASS — 6,000 images decoded; all per-image SHA-256 values and unique IDs verified; 1,200 groups × 5 views; 1,500 images per class; group-disjoint train/validation/test; deterministic label recomputation matched all rows; OOD group holdouts were disjoint from non-target training groups.
- Validation report: C01_v12_independent_validation.json; validation script: validate_c01_v12.py.

## In-distribution image-only model

HSV histogram (8 hue + 4 saturation + 4 value bins) with RBF-SVM; C selected on validation macro-F1 from {0.1, 1, 10, 100}; class-balanced weights.

| Seed | Accuracy | Macro-F1 | Selected C |
|---:|---:|---:|---:|
| 18901 | 0.6583 | 0.6565 | 100 |
| 28901 | 0.6625 | 0.6548 | 1 |
| 38901 | 0.7042 | 0.6944 | 10 |
| 48901 | 0.7167 | 0.7069 | 10 |
| 8901 | 0.7042 | 0.6933 | 1 |
| Pooled | 0.6892 | 0.6821 | — |

Pooled 95% group-bootstrap CI: accuracy 0.6467–0.7300; macro-F1 0.6421–0.7191. Bootstrap: 5,000 resamples of scenario-group IDs, preserving all five views.

## Structured-parameter references

Across five seeds: tabular Linear-SVM accuracy 0.8583 ± 0.0771; tabular RBF-SVM 0.9250 ± 0.0349; Gaussian Naïve Bayes 0.8667 ± 0.0238; exact generator-rule reference 1.0000. These models receive the latent parameters used by the label rule and are not image-only deployment baselines.

## Nuisance-specific group-disjoint synthetic holdouts

| Condition | Images | Groups | Accuracy | 95% group-bootstrap CI | Macro-F1 |
|---|---:|---:|---:|---:|---:|
| Unseen background ID 4 | 1,190 | 803 | 0.5151 | 0.4816–0.5486 | 0.5057 |
| Occlusion ≥0.15 | 1,851 | 1,014 | 0.5543 | 0.5280–0.5816 | 0.5512 |
| Absolute yaw ≥55° | 958 | 692 | 0.6399 | 0.6045–0.6723 | 0.6337 |
| Light intensity ≥1.15 | 1,408 | 892 | 0.6115 | 0.5802–0.6410 | 0.6148 |

Bootstrap replicates: 2,000 for background, occlusion and viewpoint; 1,000 for illumination. In each condition, any group containing a target-condition view is excluded from train/validation, and only target-condition views from held-out groups are scored.

## Occlusion overlay ablation

v1.1 thin-line overlay: accuracy 0.6983, macro-F1 0.6912.  
v1.2 leaf-shaped overlay: accuracy 0.6892, macro-F1 0.6821.  
Paired difference (v1.2 − v1.1): accuracy −0.0092, 95% group-bootstrap CI −0.0267 to 0.0083; macro-F1 −0.0091, CI −0.0277 to 0.0088. Both include zero.

## Status and interpretation

C01 now has a balanced synthetic image benchmark, image-only baseline, structured-parameter references, group-bootstrap uncertainty and four nuisance-specific synthetic holdouts. This advances the evidence package, but does not establish physical validity, real-world performance or novelty. G1 remains HOLD; the paper remains a working draft and is not G6.
