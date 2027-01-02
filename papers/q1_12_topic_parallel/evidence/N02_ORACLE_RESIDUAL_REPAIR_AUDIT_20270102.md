# N02 — Nominal Thermal Residual Oracle-Leakage Repair

**Date:** 2027-01-02  
**Branch:** `gpt/q1-first-H02-N01-full-execution-20270102`  
**Disposition:** SOFTWARE PROTOTYPE REPAIR — SYNTHETIC ONLY; NOT SCIENTIFIC VALIDATION; NOT Q1-READY.

## Defect identified

The previous simulator computed `residual = observed - t_hot`, where `t_hot` is the simulator's hidden plant state / ground truth. This is an oracle residual: it is not available to a deployed detector and cannot support a model-residual-based degradation claim.

A direct local reproduction showed the previous residual was exactly zero for fan degradation and airflow blockage, and nonzero only for injected sensor bias. That behavior did not test cooling-degradation detection.

## Repair implemented

The simulator now computes a separate nominal healthy thermal trajectory from declared exogenous inputs (ambient temperature, workload and battery heat) using the nominal healthy cooling parameters. The residual is computed as:

`r(t) = T_observed(t) - T_nominal,healthy(t)`

The residual calculation no longer subtracts hidden plant ground truth. Output metadata records:
- `residual_reference = nominal_healthy_model_prediction`
- `residual_uses_hidden_ground_truth = false`
- mean absolute, mean signed and peak absolute nominal-model residuals.

Two regression tests were added:
1. Healthy operation has approximately zero nominal-model residual while fan degradation produces a nonzero residual.
2. Healthy operation has approximately zero nominal-model residual while airflow blockage produces a nonzero residual.

The legacy `mean_abs_sensor_residual_c` output key is retained for compatibility, but now aliases the nominal-model residual. New analyses should use `mean_abs_nominal_model_residual_c`.

## Local execution evidence

On the available extracted release source tree, after applying the same patch:
- Focused N02 + governance tests: **17 passed**.
- Full pytest suite: **147 passed**, 14 multiprocessing deprecation warnings, 3 subtests passed.
- `python -m compileall -q src research_tools tests`: **PASS**.
- Deterministic smoke cases:
  - healthy: mean absolute model residual 0.0000 °C
  - 50% fan degradation: 0.7782 °C
  - 50% airflow blockage: 0.7782 °C
  - 4 °C sensor bias: 4.0000 °C
  - stale sensor: UNKNOWN; residual computed only over valid samples.

These are software-level results from a deterministic synthetic simulator. They do not establish parameter identification, real sensor performance, physical thermal behavior, fault classification, energy-aware control, hardware validation or novelty.

## Remaining N02 blockers

- No instrumented thermal bench data.
- Thermal parameters are assumed, not identified from physical step responses.
- No uncertainty intervals for parameter estimates.
- No held-out hardware or independently implemented simulator validation.
- No validated cooling degradation classifier or energy-aware control experiment.
- No broad systematic literature/patent novelty clearance.
- Canonical N02 scope remains PROPOSED / DOCUMENTED ONLY; this repair does not change its registry status or authorize accepting N02 portfolio metrics as paper results.

## Repository changes

- `research_tools/n02_thermal_sim.py`
- `research_tools/test_n02_thermal_sim.py`
- `research_tools/test_pui89_governance_guard.py` (stale assertion corrected to explicitly declare a Canonical Title column).

Three sequential branch commits were created. After the code updates, the following branch CI workflows completed successfully on commit `4654d6919de95659d8bc3cb6a233b6694a59f484`:
- Manuscript document build run [#53324342040](https://github.com/Pui89/PUI89-Research/actions/runs/53324342040): success; 12 DOCX/PDF outputs and ZIP generated.
- H02 priority workflow run [#53324342063](https://github.com/Pui89/PUI89-Research/actions/runs/53324342063): success; compilation and H02-only ten-seed pipeline passed.
- The CI workflows did not explicitly run the N02-specific thermal simulator test module. N02-specific and full-suite verification remains the local result reported above (149 passed).
No merge, main-branch update, release publication or journal submission was performed.
