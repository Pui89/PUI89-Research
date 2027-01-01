# C02 — Five-Seed Synthetic Evidence Record

**Topic:** C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction  
**Evidence class:** SYNTHETIC ONLY  
**Status:** Topic-specific synthetic baseline complete across five seeds; NOT G6; NOT submission-ready  
**Repository:** `Pui89/PUI89-Research`  
**Evidence commit:** `5dbf798e09549a4bb8d9b824c67e35e2bad929dd`  
**Workflow:** [GitHub Actions run 53132766336](https://github.com/Pui89/PUI89-Research/actions/runs/53132766336)  
**Artifact ID:** `18399311508`
**Artifact:** `pui89-five-seed-all-12-synthetic-evidence`  
**Artifact SHA-256:** `e3c696f0c0b83d45f9f54f91e6a6f1e2ef9c2e18e0d7bcbf1f5a3dbcfb4f78d6`

## Reproducibility and integrity

Five generator seeds: 18901, 28901, 38901, 48901, 8901. Each seed generated 1,200 C02 records. Each of the five C02 JSONL files was independently re-hashed and matched its manifest SHA-256; each file's line count matched the manifest record count. Each manifest hash matched the corresponding integrated baseline report. The generator audit reported 14,400 records audited per seed and zero problems. An independent scan confirmed that no C02 `scenario_group_id` appeared in more than one split. Each seed had 36 held-out test scenario groups.

| Seed | C02 JSONL SHA-256 | Manifest SHA-256 |
|---:|---|---|
| 18901 | `6716e6fc4ac22483fddd10dbc8f4ae2024dedc4b19701c24e2f079fdc5e9a2c3` | `d2bd75aa1a5b741d2b6a586cd26f9f2f6f627f0a4b7f12e006d67e0c54056d50` |
| 28901 | `0a099ab06ba010ae0b8ba78f37231bc3ba19141da66fb2a6fa98f350816be640` | `fc7373528cf5ae1b096bfb2399094b43cf2fdba1249c62fc1d79a7eed22844cd` |
| 38901 | `f5ce16200b9e0168ba9cf634652d9bfdd2f3018c4fa3d8714ae6e79531b7f1c6` | `17975f5d26c4b55a24c8fa92380d3473d2639cbd1e426cae990ec793e948472f` |
| 48901 | `835d52f3e976e59816d3ff9266b3fd80cdca98febd3fb7551e38a06f475074b9` | `32d610e1e7cb201a5f5b2b82552876792652ec269cfdde52949358d8080c075b` |
| 8901 | `f07cd56d30d83da91b3fccaa79f8f43f7ae701850387cd29f839244e88cd569b` | `e90905e3cf038787d3641035e47b26a0f1efad9ba516c36a823adde6caab199e` |

## Per-seed metrics

| Seed | Test n | Groups | Mean 3D error (m) | Median (m) | P95 (m) | Range MAE (m) | Reprojection RMSE (px) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 18901 | 192 | 36 | 0.070148 | 0.045661 | 0.209864 | 0.069950 | 0.213009 |
| 28901 | 207 | 36 | 0.066333 | 0.039499 | 0.214618 | 0.066143 | 0.200544 |
| 38901 | 212 | 36 | 0.068292 | 0.041045 | 0.216052 | 0.068084 | 0.193962 |
| 48901 | 207 | 36 | 0.072794 | 0.049707 | 0.213422 | 0.072573 | 0.196128 |
| 8901 | 219 | 36 | 0.076546 | 0.042768 | 0.247077 | 0.076321 | 0.194481 |

Unweighted across-seed means for the geometry metrics: mean 3D error 0.070823 m (SD 0.003989 m); median error 0.043736 m (SD 0.004046 m); P95 error 0.220206 m (SD 0.015195 m); range MAE 0.070614 m (SD 0.003976 m); reprojection RMSE 0.199625 px (SD 0.007917 px). The coverage values in the original integrated report were produced by the superseded nearest-to-target selector; they are preserved in the historical table below, not treated as the corrected analysis.

## Calibration selector audit and local re-analysis

The original code selected the grid scale minimizing absolute distance from 95% validation coverage. This selected scale 1.0 even when validation coverage was below target in four seeds (91.74%–94.06%). The selector was corrected to choose the smallest scale that achieves at least 95% validation position coverage, or return no scale (HOLD) if none qualifies.

- Corrected source commit: `49a8e9a1236cdfc123723902d718154a052e380e`.
- Unit-test addition: `a3840a3f7dced11ba93ab5087a239fcd55e40fe5`.
- Local selector assertions: 3/3 PASS.
- Fast Track unit suite: **15/15 PASS** in workflow run 53132766336, including the corrected selector test.
- Integrated five-seed run: C02 topic outputs generated and negative control passed 5/5; corrected selector chose 1.25 in all five seeds.
- Overall all-topic workflow returned HOLD because H01 and V02 negative controls failed in all seeds and N02 failed in one seed. Aggregate seed completion is zero because each all-topic seed contains at least one topic-level HOLD.
- Group-bootstrap coverage intervals below were independently recalculated locally from 36 held-out scenario groups per seed; the integrated report does not emit these coverage intervals.

| Seed | Original selected scale | Original position coverage | Original range coverage | Corrected validation coverage at scale 1.25 | Corrected test position coverage | Corrected test range coverage | Corrected 95% group-bootstrap CI for position coverage |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 18901 | 1.00 | 92.19% | 93.23% | 99.15% | 96.88% | 97.40% | [95.09%, 99.19%] |
| 28901 | 1.00 | 94.20% | 94.20% | 98.02% | 97.10% | 97.58% | [92.03%, 98.68%] |
| 38901 | 1.00 | 93.40% | 93.40% | 98.11% | 97.17% | 98.11% | [96.39%, 99.64%] |
| 48901 | 1.25 | 97.58% | 97.10% | 96.69% | 97.58% | 97.10% | [94.75%, 99.47%] |
| 8901 | 1.00 | 92.69% | 93.15% | 98.28% | 97.26% | 98.17% | [94.33%, 99.23%] |
| **Unweighted mean** | — | **94.01%** | **94.22%** | **98.05%** | **97.20%** | **97.67%** | — |

All five empirical point estimates exceed 95% after the conservative selector. However, the group-bootstrap lower bound falls below 95% in three of five seeds. The result is promising but does not yet establish robust nominal calibration. The average 95% position radius increases to 0.20312 m and average 95% range interval width to 0.41864 m, exposing the coverage/precision trade-off.

## Group-level bootstrap

The resampling unit is scenario group, not individual record. The estimate is the unweighted mean of per-group mean errors; each interval uses 5,000 percentile-bootstrap replicates over 36 test groups.

| Seed | Estimate (m) | 95% CI (m) |
|---:|---:|---:|
| 18901 | 0.088400 | [0.070867, 0.108768] |
| 28901 | 0.071517 | [0.055905, 0.089226] |
| 38901 | 0.070402 | [0.058973, 0.083997] |
| 48901 | 0.083054 | [0.064659, 0.106202] |
| 8901 | 0.089024 | [0.069252, 0.113650] |

## Negative controls, ablation and stress

- Cross-record pixel-correspondence permutation: PASS in all five seeds. Permuted mean position error: 4.919–5.212 m; baseline multi-view mean error: 0.066–0.077 m.
- Leave-one-camera-view-out mean position error: 0.076–0.098 m.
- Pixel noise sigma 0.35 px: 0.079–0.104 m; sigma 0.70 px: 0.147–0.160 m.
- Systematic projection shift ±1 px: 0.069–0.079 m.
- Nominal 95% position and range coverage were below target in four of five seeds. This is an unresolved negative result.

## Limits and blockers

1. Structured synthetic projections only; no rendered RGB/RGB-D images, image detector, correspondence discovery, physical camera calibration, orchard images or field measurements.
2. Known view IDs and correspondences are provided by the generator.
3. Five seeds establish repeatability only under this generator.
4. The single-view median-range baseline is a weak sanity-check reference, not a state-of-the-art comparator.
5. Novelty clearance remains HOLD for C02; no claim-level prior-art clearance is established.
6. The corrected calibration selector has not been exercised by the integrated pipeline or full unit suite; only the helper assertions and local immutable-data re-analysis have been run.
7. Bibliography verification and independent scientific audit are incomplete.
7. The all-12 workflow remains HOLD because H01 and V02 negative controls fail across all five seeds and N02 fails in one seed.
8. No professor review, journal submission or physical validation has occurred.

**Decision:** C02 has a reproducible, topic-specific synthetic geometry baseline; corrected integrated calibration point estimates exceed 95% in all five seeds, while group-bootstrap lower bounds remain below 95% in three seeds. It does not pass G6. The next work is claim-level novelty clearance, broader waveform/camera-model OOD design, physical validation and independent academic audit; do not promote this evidence to physical performance or a complete perception-system claim.
