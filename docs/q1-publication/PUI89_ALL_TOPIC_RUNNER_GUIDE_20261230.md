# All-12 Topic Runner — Usage and Evidence Contract

**Status:** SOURCE IMPLEMENTED; NOT EXECUTED in this change.  
**Canonical scope:** C01–M02 from the 19 December 2026 registry.  
**Dependencies:** Python 3.10+; Python standard library only for the runner. Existing package source is required.  
**No cloud, paid API, GPU, external model, or third-party ML dependency is used.**

## Run locally

From the repository root:

```powershell
$env:PYTHONPATH = "src"
python scripts/run_all_topics.py --count 5000 --seed 8901 --out artifacts/research-run
```

The run creates one JSONL dataset and manifest per topic, plus a portfolio summary. For topics allowed through the research gate, it trains an exploratory nearest-centroid baseline using standardized numeric inputs and one-hot categorical inputs. It writes the fitted centroid model and reports validation/test accuracy, macro-F1, confusion matrix, split counts, and UNKNOWN coverage.

## Parallel portfolio behavior

The runner iterates through all 12 topics in one reproducible invocation. Dataset generation and structural/semantic audits are attempted for every topic. Training is fail-closed:

| Topic | Dataset generation/audit | Baseline training |
|---|---|---|
| C01 | Attempted | Blocked: known direct appearance-score leakage on default branch; PR #445 unmerged |
| C02 | Attempted | Blocked: current known target examples are positive-only; no valid negative classification class |
| S01 | Attempted | Blocked: known direct terrain-value leakage on default branch; PR #444 unmerged |
| S02 | Attempted | Allowed after structural and semantic validators pass |
| H01 | Attempted | Allowed after structural and semantic validators pass |
| H02 | Attempted | Blocked: current evidence label is a direct rule over exposed hazard flags, not independent physical GT |
| N01 | Attempted | Allowed after structural and semantic validators pass |
| N02 | Attempted | Eligible for exploratory classification on the simulator's hidden degradation-state GT; residual/energy fields remain diagnostics, not the class target. Thermal simulator fidelity and identifiability remain unvalidated |
| V01 | Attempted | Allowed after structural and semantic validators pass |
| V02 | Attempted | Eligible after generator coverage redesign: quality/latency distributions retain asynchronous faults while targeting at least 30% known-label coverage; verify with CI run before interpreting metrics |
| M01 | Attempted | Allowed after structural and semantic validators pass |
| M02 | Attempted | Blocked: anomaly residual is directly computable from exposed yaw/reference inputs; dynamics are simplified |

The table describes the runner's policy, not a claim that a run has occurred. The script itself records per-topic validator outcomes and stops supervised training when a validator fails.

## Important limitations

- The runner assigns all records sharing a sequence_id to the same deterministic 70/15/15 split using SHA-256 group hashing (falling back to record_id only when sequence_id is absent). It explicitly checks that groups do not cross train/validation/test. It also fails closed unless the test partition contains at least 30 known labels and at least two classes. The current pilot generator creates one sequence_id per record, so this is only record-level isolation and does not yet provide a meaningful multi-record sequence holdout; it is not an object-, scene-, site-, route-, or physical-device-held-out split. Do not use it as final publication evidence.
- Nearest-centroid is a transparent, low-compute reference baseline, not a state-of-the-art model and not a product model.
- The current generators include simplified/procedural pilot models. Passing schema/semantic checks does not establish simulator fidelity, scientific validity, or real-world performance.
- UNKNOWN records are not converted into negative labels. The runner reports known/unknown counts and evaluates only available known labels.
- No training is authorized for topics explicitly blocked above. Do not bypass these gates by editing the runner's allowlist.
- The outputs are synthetic-only and are not physical ground truth, safety certification, or evidence of product readiness.
- File-level rights checks, claim-level literature/patent review, independent replication, and physical validation remain separate release gates.

## Required run evidence

Archive the complete console output, Python version, operating system, exact Git commit SHA, command line, output directory, all per-topic JSONL/manifest files, and portfolio summary. Re-run with the same seed and compare hashes to verify determinism. Any difference must be investigated before using the results.

## Execution status for this commit

This repository change adds the runner and this usage contract. No Python interpreter was connected to the GitHub repository during authoring, so no generator, test, baseline, or training run is claimed here.
