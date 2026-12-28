# GPT-Side Static Audit — 12 Topic Experiment Configurations

**Date:** 29 December 2026  
**Source branch inspected:** `main`  
**Audit execution:** GPT-side JavaScript inspection of fetched repository text; no repository Python process was executed.  
**Purpose:** Fast structural triage before a real local governance/config-validator run.

## Result summary

- Canonical registry rows parsed: **12 / 12**.
- Topic configuration files retrieved: **12 / 12**.
- Topic ID matched its file and registry: **12 / 12**.
- Product and canonical title matched registry: **12 / 12**.
- Expected top-level design sections present in this limited audit: **12 / 12**.
- Group-disjoint split declaration present: **12 / 12**.
- Sealed-test declaration present: **12 / 12**.
- Explicit `human_annotation: false`, `pseudo_labels: false`, and `ai_prediction(s)_as_ground_truth: false` declarations detected: **12 / 12**.
- Configs still contain unresolved `TBD` values: **all 12**.

This is a static text audit only. It does not parse YAML according to the YAML specification, import repository modules, execute generators, validate every schema field, inspect dataset assets, run tests, or establish scientific validity.

## Per-topic findings

| ID | Registry identity match | Required section strings | Group-disjoint | Sealed test | Prohibited-label declarations | Remaining TBD tokens |
|---|---|---:|---|---|---|---:|
| C01 | PASS | 12/12 | YES | YES | 3/3 | 21 |
| C02 | PASS | 12/12 | YES | YES | 3/3 | 21 |
| S01 | PASS | 12/12 | YES | YES | 3/3 | 21 |
| S02 | PASS | 12/12 | YES | YES | 3/3 | 21 |
| H01 | PASS | 12/12 | YES | YES | 3/3 | 21 |
| H02 | PASS | 12/12 | YES | YES | 3/3 | 21 |
| N01 | PASS | 12/12 | YES | YES | 3/3 | 21 |
| N02 | PASS | 12/12 | YES | YES | 3/3 | 21 |
| V01 | PASS | 12/12 | YES | YES | 3/3 | 21 |
| V02 | PASS | 12/12 | YES | YES | 3/3 | 21 |
| M01 | PASS | 12/12 | YES | YES | 3/3 | 12 |
| M02 | PASS | 12/12 | YES | YES | 3/3 | 12 |

The 12 section strings checked were: research, data, ground truth, rights, split, baselines, evaluation, statistics, mathematical model, reproducibility, physical validation and release gates. Presence of strings is not proof of semantic correctness.

## Blockers discovered

1. **No frozen primary endpoints or practical significance thresholds.** Configs contain TBD values. Do not run confirmatory test comparisons until these are justified and frozen.
2. **No frozen split fractions/sample-size rationale in the inspected configs.** Group keys and sealed-test flags exist, but exact split manifests and rationale are not verified.
3. **Generator revisions and GT rule revisions are TBD.** No dataset should be promoted to benchmark evidence until versioned implementations and deterministic replay checks exist.
4. **Rights are not approved.** The configs explicitly describe rights/provenance as not yet verified or requiring asset-level review. No asset-level dataset intake is authorized by these configs.
5. **Model families/checkpoints are not admitted.** Keep learned models out until provenance, licence, origin/control and feature-leakage gates pass.
6. **Physical validation is not verified.** Synthetic results must not be represented as field or hardware performance.
7. **Known topic-specific scope reconciliations remain.** S02, H02, N01, V02 and M02 have previously recorded mismatches or concerns; reconcile canonical scope, generator and tests before claiming task fidelity. N02 remains novelty HOLD.

## Next runnable commands — only from an actual repository checkout

```bash
python research_tools/pui89_governance_guard.py --root .
python tools/validate_q1_submission_dossiers.py
python tools/validate_q1_experiment_configs.py
pytest -q tests/test_topic_generators.py
```

After the above preflights pass and the repository's runner safeguards are reviewed, run a fresh output directory with a smoke-sized synthetic baseline first. Do not use a populated output directory; do not treat a smoke run as the full 10-seed evidence package.

## Audit limitations

The GPT-side inspection used repository text returned by the GitHub connector. It did not run `pui89_governance_guard.py`, either validator, pytest, the fast-track plan/screen, or the multiseed runner. No run manifest, dataset, metrics, confidence intervals, figures, model weights, or experimental claims were created. This record must not be cited as an executed test report.

## Change log

- 2026-12-29: Completed static inspection of canonical registry and all twelve YAML configuration files; recorded exact identity/structure checks and unresolved TBD blockers.
