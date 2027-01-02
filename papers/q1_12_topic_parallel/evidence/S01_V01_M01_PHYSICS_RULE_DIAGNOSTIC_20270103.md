# S01 / V01 / M01 — Ten-Seed Generator-Aligned Physics-Rule Diagnostic

**Recorded:** 2027-01-03  
**Evidence class:** SYNTHETIC_ONLY  
**Execution status:** PASS_SYNTHETIC_EXECUTION_ONLY  
**Scientific gate:** HOLD  
**Physical / image validation:** NOT PERFORMED

## 1. Execution and provenance

A ten-seed diagnostic run was executed for S01, V01 and M01 using 3,600 records per topic per seed: **36,000 records per topic; 108,000 records total**. All generated records passed the existing structural and semantic audits. Scenario-group-disjoint train/validation/test splits were checked; all seeds passed. Held-out scenario-group counts were 66 per seed for S01, 68 for V01 and 57 for M01 (all exceed the 20-group minimum used by the repository's conditional bootstrap protocol).

Command:

```bash
PYTHONPATH=src:. python research_tools/physics_rule_baselines.py \
  --output-dir runs/physics_rule_baseline_20270103 \
  --count 3600 \
  --authorize-synthetic-baseline
```

Local execution report: `physics_rule_baseline_report.json`  
SHA-256: `443972fc67a656dcb62379a741fee8d3909682fc778b0417496961f02f8d662a`.

Core source files used by the run were verified against the current development branch by Git blob SHA:
- `src/pui89_core/topic_generators.py`: `19b16a4369155c480836a5ab64cb64092419d703`
- `src/pui89_core/synthetic_semantics.py`: `44010a782039e7e8e65ad244a1dc66fc2666493f`
- `research_tools/generate_audit_12topic_dataset.py`: `62b21bc09feb304b8ce5eceddebcc3eb7e34c0da`
- `research_tools/integrated_synthetic_baseline.py`: `5b3576420fc34ecf5082fc55d1040eb0ce5a4ea1`
- `research_tools/statistical_evaluation.py`: `454ed35780d5a90afe547e147fe27f4c28008af9`

The diagnostic script is committed at `research_tools/physics_rule_baselines.py` (branch Git blob `581e40e39cb1ae621acc7a7ac39e313944a0d15b`). Its unit tests are committed at `tests/test_physics_rule_baselines.py` (Git blob `33a170821feed96a823242b8202b8a469e53db30`); **5 tests passed** locally. The run itself was executed from the local source copy; core generator/baseline dependencies match the current branch. This is not a GitHub Actions run.

## 2. Aggregate diagnostic results

All metrics below are conditional on KNOWN test records. Direct-rule coverage was 100% of those KNOWN records. Conservative-rule coverage is the fraction of KNOWN test records on which the interval rule issued a non-UNKNOWN decision. False-safe and false-alarm rates are conditional on accepted records.

| Topic | Direct rule accuracy | Direct macro-F1 | Direct false-safe | Direct false-alarm | Conservative accuracy | Conservative coverage | Conservative false-safe | Nearest-centroid accuracy | Majority accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S01 | 97.59% | 87.21% | 1.064% | 26.725% | 99.973% | 83.659% | 0.000% | 81.26% | 94.80% |
| V01 | 99.13% | 97.59% | 0.413% | 4.890% | 99.936% | 95.710% | 0.017% | 84.74% | 89.92% |
| M01 | 98.38% | 91.96% | 0.663% | 17.934% | 99.980% | 85.927% | 0.000% | 82.94% | 94.47% |

The conservative interval rule's false-alarm rates were 2.679% for S01, 0.603% for V01 and 2.500% for M01. The KNOWN test coverage of the source data was 96.27% for S01, 69.66% for V01 and 70.45% for M01.

## 3. Critical interpretation — not an independent scientific contribution

These are **generator-aligned diagnostic baselines**, not independent validation and not a novel learned method. The direct rules intentionally use the same explicit thresholds that define the deterministic simulator labels:
- S01: slope, roughness, step height, footprint clearance and friction limits.
- V01: TTC, water-depth and road-friction hazard thresholds.
- M01: water-depth, current and visibility hazard thresholds.

The conservative interval rules apply two-sigma margins using declared synthetic measurement-noise assumptions; M01 uses a fixed worst-case 43 mm depth-noise bound rather than sample-specific noise metadata. Because the target rules and reference heuristics share the same generator assumptions, near-perfect conditional scores are expected to expose target reconstructibility. They do **not** show that a real robot, SUV or scooter can infer terrain/water hazards from real sensors or images.

The inputs are structured scalar/geometry measurements. This run contains **no RGB images, rider-view imagery, photorealistic road scenes, calibrated camera projection, physical depth references or real vehicle data**. It therefore does not satisfy the image-based V01/M01 contribution requirements.

## 4. Required next work

- Freeze a second independently implemented label mechanism or reference simulator with different causal assumptions.
- Evaluate on factor-held-out scene families and sensor-noise distributions not used to define the labels.
- Implement actual vehicle-centric and rider-view perspective RGB/depth rendering with independent geometric ground truth; do not substitute the existing top-down schematic renderer.
- Compare image-derived geometry against non-image sensor and analytic baselines on identical group-disjoint splits.
- Report paired group-level effect sizes, false-safe confidence intervals, calibration and risk–coverage after the protocol is frozen.
- For S01, add independent contact/support and gait-conditioned dynamics; validate first against a separate reference implementation, then a controlled physical rig.

## 5. Gate decision

This run resolves part of the baseline diagnostic gap for S01/V01/M01 and demonstrates that the present synthetic labels can be reconstructed by simple threshold rules. It does not repair the missing image-based methods, independent GT, novelty or physical validity.

**S01, V01 and M01 remain C — SCIENTIFIC HOLD.**