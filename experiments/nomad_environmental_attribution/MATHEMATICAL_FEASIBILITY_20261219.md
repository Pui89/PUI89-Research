# Mathematical Feasibility Probe — 2026-12-19

**Status:** IMPLEMENTED; LOCAL RECONSTRUCTED-MIRROR EXECUTION PASS (4/4 tests); exact branch checkout execution NOT VERIFIED  
**Research gate:** G1 HOLD / HIGH COLLISION RISK  
**Canonical status:** candidate investigation only; no canonical AI NOMAD N02 approval

## Purpose

Test whether two simultaneous latent heat-source amplitudes — an external environmental temperature pulse and internal payload heat generation — can be distinguished from time-series temperature observations under a deliberately small, declared two-node thermal model.

## Model

The state is enclosure/case temperature and payload temperature:

- C_case dT_case/dt = G_ambient (T_ambient - T_case) + G_link (T_payload - T_case)
- C_payload dT_payload/dt = G_link (T_case - T_payload) + Q_payload

A 45-step pulse is applied simultaneously to both unknown source amplitudes. Finite-difference output sensitivities are computed for the two unknowns. Their numerical rank is compared with the required rank of two. The normalized sensitivity-column condition number is also reported as a local measure of source-separation conditioning.

All coefficients are illustrative simulation assumptions, not measured luggage properties or calibrated thermal constants.

## Execution result

Executed with the Python standard library only:

| Observation configuration | Sensitivity rank | Absolute column cosine | Normalized condition number | Result |
|---|---:|---:|---:|---|
| Case sensor only | 2/2 | 0.761461 | 2.717418 | IDENTIFIABLE_IN_TOY_MODEL |
| Case + payload sensors | 2/2 | 0.219844 | 1.250436 | IDENTIFIABLE_IN_TOY_MODEL |
| No available sensor channels | 0/2 | — | Infinite | UNKNOWN_NON_IDENTIFIABLE |

Interpretation: within this exact toy model, time-resolved case temperature alone contains two distinguishable dynamic signatures, while adding a payload channel improves conditioning. With no observations, the two sources are not identifiable and the system must abstain. This does **not** establish that a real luggage enclosure has the assumed dynamics or that a single real sensor is sufficient.

## Local execution evidence\n\nThe reconstructed local mirror ran the module and its four focused unit tests: 4 passed, 0 failed. This confirms the declared calculation and assertions in that mirror. It is not evidence that the exact GitHub branch checkout was executed byte-for-byte; GitHub Actions were not run.\n\n## What this proves — and does not prove

- It proves only that the committed finite-difference calculation executes and returns the stated result for the declared equations and parameters.
- It demonstrates why rank alone is not enough: the paired sensor configuration has better-conditioned source sensitivities in this toy setup.
- It does not test unknown thermal coefficients, unknown initial states, sensor lag, clock offsets, pose-dependent heat transfer, cross-sensitivity, drift, dropout, simultaneous faults, measurement noise or model mismatch.
- It is not structural identifiability analysis of a full physical model, not a statistical confidence interval, and not an energy-aware acquisition policy.
- No real sensor, luggage, hazardous material, external dataset, model training, electrical energy measurement or physical experiment was used.

## Next fastest technical step

Extend the sensitivity analysis to include nuisance parameters (thermal conductances/capacities, sensor lag and clock offset), noise-weighted Fisher information, and deliberate model mismatch. Require the system to output UNKNOWN when the nuisance-augmented sensitivity matrix is rank-deficient or too ill-conditioned. Only then decide whether more sensing or a different experiment is justified.

## Reproducibility

Run from repository root:

```bash
python experiments/nomad_environmental_attribution/src/identifiability.py
python -m unittest experiments.nomad_environmental_attribution.tests.test_identifiability -v
```

No GitHub Actions were invoked.
