# PUI89 — Run 36 Independent Scientific Audit and Latest-Head Status

**Date:** 2026-12-31  
**Repository:** `Pui89/PUI89-Research`  
**PR:** #446 — Draft / Open / Unmerged  
**Audited head:** `2086147484d938dafdf0032ade6bd2894067583c`  
**Workflow run:** https://github.com/Pui89/PUI89-Research/actions/runs/52818433261  
**Artifact:** `pui89-five-seed-all-12-synthetic-evidence` (ID `18267998733`)  
**Artifact SHA-256:** `ba12ded0011a20fe835a770cf446f69366977c153ddab423447fac63531c6dfd`

## 1. Execution and integrity

- GitHub Actions workflow conclusion: **SUCCESS** on the audited head.
- Test groups: 5 + 5 + 2 + 9 + 7 + 7 = **35/35 tests passed**.
- Five deterministic seeds completed; 12 topics × 1,200 records × 5 seeds = **72,000 synthetic records**.
- Artifact contains 60 topic JSONL datasets and 181 files overall.
- Workflow summary: artifact integrity **PASS**; experiment portfolio **PARTIAL**.
- Per-seed outcome: nine topic experiments passed and H01/N02/M02 remained blocked in each seed.
- The downloaded artifact ZIP SHA-256 matches the digest reported by the upload step.

This verifies the workflow and artifact packaging. It does not establish scientific validity, real-world generalization, or physical performance.

## 2. Independent GPT audit of the three blocked topics

The artifact was downloaded and inspected independently. The following checks were performed directly against all five seeds (6,000 records per topic).

### H01 — identity-free occupancy

**Finding: still a synthetic shortcut; keep BLOCKED.**

Observed input ranges remain completely separated by class:

| Input | Occupied (n=3,078) | Unoccupied (n=2,922) |
|---|---:|---:|
| Motion energy | 0.60004–0.83996 | 0.00000–0.19985 |
| Thermal presence | 0.54008–0.81991 | 0.00000–0.23994 |

The generator still assigns narrow high ranges to occupied and narrow low ranges to unoccupied. Noise within each range does not create overlap. A classifier can distinguish occupancy from either channel without learning robust occupancy reasoning.

**Required remediation before any training:** generate overlapping class-conditional distributions; add non-occupant motion and heat confounders (pets, fans, moving curtains, sunlight/heaters); add occupied-but-motionless and thermally occluded cases; include sensor drift, missing/stale channels and explicit UNKNOWN; evaluate by held-out room/layout/device/scenario groups. Preserve the identity-free policy: no face, voice, biometric or persistent identity data.

### N02 — thermal degradation

**Finding: current simulator still does not identify all four degradation classes; keep BLOCKED.**

Across the artifact, mean final fan RPM is approximately 0.68 for fan-efficiency loss and 0.00 for airflow obstruction; mean fan power is approximately 0.001 W and 0.000 W respectively. This reflects a fan control regime that is mostly off in the current short, low-load scenarios, not a meaningful calibrated fan-response experiment.

More fundamentally, the generator applies fan-efficiency loss and airflow obstruction as the same multiplicative factor to fan heat-transfer gain (`fan_efficiency * airflow_factor`). With only this thermal response, those two injected causes are structurally confounded. The model inputs also expose healthy-reference temperature and healthy thermal resistance, while the current target includes degradation classes that are not independently observable from the supplied measurements.

**Required remediation before any training:** implement a multi-node thermal model and longer controlled operating profiles; ensure the fan is exercised across its operating envelope; add independently measurable fan RPM/current and airflow or differential-pressure response; make fan-efficiency and airflow obstruction produce distinguishable, physically justified observations; hide simulator-only reference states from model inputs; include sensor drift, stale data, workload/ambient confounders and UNKNOWN; verify class-conditional observability and negative controls before opening the training gate.

### M02 — two-wheel stability

**Finding: target remains directly reconstructable from exposed reference and IMU yaw fields; keep BLOCKED.**

The current input schema still exposes `imu_yaw_rate_rad_s` and `reference_yaw_rate_rad_s`. Ground truth `yaw_residual_rad_s` is generated from the absolute difference of those values, with rounding. Across 4,511 KNOWN records, the residual reconstructed from exposed fields is within 0.0002 rad/s of the target for all records (maximum absolute difference approximately 0.0001 rad/s). The target is therefore not an independent hidden stability outcome.

**Required remediation before any training:** implement time-evolving two-wheel roll/yaw/contact dynamics with explicit mass, inertia, tire/road forces and steering response; define stability GT from hidden physical state and validated constraints, not an exposed residual; expose only noisy timestamped IMU, wheel-speed, steering and contact observations; add stable-road disturbances, genuine instability episodes, sensor-only and mixed faults, missing/stale channels and UNKNOWN; test whether the target can be reconstructed from any single exposed field or simple algebraic combination.

## 3. Topics eligible for exploratory baselines

The other nine topics passed this workflow's configured synthetic holdout gate. Their status remains **exploratory synthetic-only baselines**, not independently validated research results. Their scene splits are not substitutes for site, device, route, environment or physical holdouts. Continue leakage checks, per-class error analysis, uncertainty/abstention, ablations, robustness, confidence intervals, effect sizes and independent reproduction.

## 4. Decision and change control

- H01 / N02 / M02: **BLOCKED** — no training or performance claim.
- Other nine topics: **EXPLORATORY SYNTHETIC BASELINES** — not validated.
- Artifact integrity: **PASS**.
- Workflow tests: **35/35 PASS**.
- Portfolio experiment: **PARTIAL**.
- Real-world / physical validation: **NOT DONE**.
- Q1 submission readiness: **HOLD**.
- Novelty / patent clearance: **NOT CLEARED**.
- PR #446: Draft / Open / Unmerged. No merge, rebase, force-push or main-branch write was performed.

This audit records the remaining scientific blockers rather than changing their gate labels. A future generator redesign must be independently inspected and tested before any blocked topic can be admitted to training.
