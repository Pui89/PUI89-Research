# All-12 Topic Runner — Usage and Evidence Contract

**Status:** SOURCE v0.7.0 IMPLEMENTED on PR #446; NOT EXECUTED/CI-VERIFIED for the current branch head.  
**Canonical scope:** C01–M02 from the 19 December 2026 registry.  
**Dependencies:** Python 3.10+; Python standard library only for the runner. Existing package source is required.  
**No cloud, paid API, GPU, external model, or third-party ML dependency is used.**

## Run locally

From the repository root:

```powershell
$env:PYTHONPATH = "src"
python scripts/run_all_topics.py --count 5000 --seed 8901 --workers 6 --out artifacts/research-run
```

The run creates one JSONL dataset and manifest per topic, plus a portfolio summary. For topics allowed through the research gate, it trains an exploratory nearest-centroid baseline using standardized numeric inputs and one-hot categorical inputs. It writes the fitted centroid model and reports validation/test accuracy, macro-F1, confusion matrix, split counts, and UNKNOWN coverage.

## Parallel portfolio behavior

The runner executes all 12 topics with bounded process-level CPU parallelism (`--workers`, default capped at 8; choose 1–12). Each worker writes to topic-specific files; result collection and summary serialization remain deterministic. Dataset generation and structural/semantic audits are attempted for every topic. Training is fail-closed:

| Topic | Current branch implementation | Baseline policy |
|---|---|---|
| C01 | Source + contract tests added | Eligible for exploratory CPU baseline after noisy camera-feature / audit-only latent-GT separation; procedural features only, no rendered-image validation |
| C02 | Source + semantic/contract tests | Exploratory `localization_valid` classification plus a deterministic calibrated multi-view triangulation reference reporting held-out XYZ/range/reprojection errors; not a learned or physically validated reconstruction system |
| S01 | Source + contract tests added | Eligible for exploratory CPU baseline after noisy terrain-estimate / audit-only latent-GT separation; scalar threshold model only, no contact/terrain-mesh validation |
| S02 | Source + validators | Allowed after structural and semantic validators pass |
| H01 | Source + validators | Allowed after structural and semantic validators pass |
| H02 | Source + semantic/contract tests | Exploratory baseline enabled; latent physical-event GT is separated from noisy continuous sensor readings; sensor response calibration pending |
| N01 | Source + validators | Allowed after structural and semantic validators pass |
| N02 | Source + validators | Eligible for exploratory classification on the simulator's hidden degradation-state GT; residual/energy fields remain diagnostics, not the class target. Thermal simulator fidelity and identifiability remain unvalidated |
| V01 | Source + validators | Allowed after structural and semantic validators pass |
| V02 | Source + validators | Eligible after generator coverage redesign: quality/latency distributions retain asynchronous faults while targeting at least 30% known-label coverage; verify with CI run before interpreting metrics |
| M01 | Source + validators | Allowed after structural and semantic validators pass |
| M02 | Source + validators | Blocked: anomaly residual remains directly derivable from exposed yaw/reference inputs; dynamics are simplified |

The table describes branch source/configuration, not a claim that the current branch runner has executed. The script records per-topic validator outcomes and stops supervised fitting when a validator or holdout gate fails.

## Important limitations

- The runner assigns all records sharing a sequence_id to the same deterministic 70/15/15 split using SHA-256 group hashing (falling back to record_id only when sequence_id is absent). It explicitly checks that groups do not cross train/validation/test. It also fails closed unless the test partition contains at least 30 known labels and at least two classes. The current pilot generator creates one sequence_id per record, so this is only record-level isolation and does not yet provide a meaningful multi-record sequence holdout; it is not an object-, scene-, site-, route-, or physical-device-held-out split. Do not use it as final publication evidence.
- Nearest-centroid is a transparent, low-compute reference baseline, not a state-of-the-art model and not a product model.
- The current generators include simplified/procedural pilot models. Passing schema/semantic checks does not establish simulator fidelity, scientific validity, or real-world performance.
- UNKNOWN records are not converted into negative labels. The runner reports known/unknown counts and evaluates only available known labels.
- No training is authorized for topics explicitly blocked above. C02 additionally reports a transparent geometric triangulation reference on held-out synthetic scenes; this is not a learned method, calibrated uncertainty estimate, rendered-object validation, or physical reconstruction claim. Do not bypass gates by editing the runner's allowlist.
- The outputs are synthetic-only and are not physical ground truth, safety certification, or evidence of product readiness.
- File-level rights checks, claim-level literature/patent review, independent replication, and physical validation remain separate release gates.

## Required run evidence

Archive the complete console output, Python version, operating system, exact Git commit SHA, command line, output directory, all per-topic JSONL/manifest files, and portfolio summary. Re-run with the same seed and compare hashes to verify determinism. Any difference must be investigated before using the results.

## Execution status for this commit

The v0.7.0 source and contract-test edits are present on PR #446. No successful CI run for this exact branch head is visible, so no current-source generator, test, baseline, or training pass is claimed here.


## Mandatory GPT-First execution order

PUI89 uses GPT + Python/local CPU before GitHub Actions. This is mandatory and does not waive scientific gates.

1. Audit all 12 topic source paths, generators, validators, tests, runner behavior, and prior evidence.
2. Run available static checks and standard-library contract tests locally.
3. Generate synthetic records and verify Auto-GT/UNKNOWN semantics.
4. Recompute SHA-256 and deterministic reruns; audit leakage and group isolation.
5. Run five canonical seeds (8901, 18901, 28901, 38901, 48901) where supported, preserving separate per-seed reports.
6. Run eligible classical CPU baselines, followed by feasible robustness, ablation, and statistical analyses.
7. Generate tables, plots, and manuscript text only from executed, hash-identified outputs.
8. Complete a final evidence-to-claim audit.
9. Use GitHub Actions only for necessary independent CI or work that cannot reasonably run locally. The portfolio workflow is manual-dispatch only to avoid spending Actions minutes on every PR update.

### Local preflight commands

PowerShell from the repository root:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -p "test_all_topic_runner.py" -v
python -m unittest discover -s tests -p "test_fast_track_generator_contracts.py" -v
```

The current runner accepts one seed per invocation and parallelizes the 12 topics within that seed. The five-seed wrapper can also run multiple seeds concurrently with `--seed-workers` while bounding each seed's topic pool with `--topic-workers`; its default worker budget is derived from detected CPU count and caps topic workers per seed at four. The product of the two settings is the maximum concurrent topic-worker budget. Use lower values on memory-constrained machines. Do not claim five-seed execution from one invocation. These commands are instructions, not evidence that they have already been executed.

**Evidence status:** documenting this policy does not change current branch execution status. Current-source tests and five-seed experiments remain NOT RUN until runtime outputs are captured and inspected.


## Five-seed orchestration (implemented; execution pending)

`scripts/run_five_seed_portfolio.py` runs `run_all_topics.py` separately for seeds 8901, 18901, 28901, 38901, and 48901. It preserves each seed's datasets, manifests, models, portfolio summary, stdout, and stderr. Before accepting a seed, it checks the exact 12-topic set, requested record count, structural and semantic PASS states, and recomputes each JSONL SHA-256 against both manifest and portfolio summary. Any runner failure or integrity mismatch is recorded as a failed seed and causes a non-zero exit. The wrapper schedules seeds concurrently through a bounded thread pool and forwards a bounded process-worker count to each child runner. The aggregate includes per-topic test accuracy/macro-F1 mean, sample standard deviation, observed seed values, and the effective worker budget; metrics are not pooled across seeds. This code is implemented but has not yet been executed against the current branch source.

Local run after the two test suites:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -p "test_five_seed_orchestrator.py" -v
python scripts/run_five_seed_portfolio.py --count 1200 --seed-workers 4 --topic-workers 2 --out artifacts/pui89-five-seed
```
