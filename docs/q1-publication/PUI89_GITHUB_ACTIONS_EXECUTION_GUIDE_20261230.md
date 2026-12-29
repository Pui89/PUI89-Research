# PUI89 Q1 GitHub Actions execution

## Workflow

- Workflow: `.github/workflows/q1-research-validation.yml`
- Triggers: manual (`workflow_dispatch`) plus a narrowly scoped push trigger for changes to this workflow file on the implementation branch. The implementation-branch push runs validation and the full ten-seed portfolio once when this workflow is first installed; ordinary source/documentation pushes do not start expensive runs.
- Source revision: checkout is pinned to the exact event commit SHA (`github.sha`) for reproducible evidence.
- Permissions: read-only repository contents; no secrets, deployments, commits, or external services.
- Runtime: GitHub-hosted `ubuntu-latest`; Python 3.12.
- Dependencies: project editable install and pytest only.

## Run modes

1. **Validation only (default):** governance guard, dossier structure validator, experiment-config validator, and the complete pytest suite.
2. **Full portfolio:** after validation passes, also runs the existing fail-closed `research_tools/run_q1_portfolio.py` orchestrator. It runs the workstream plan/screen and the configured ten-seed synthetic execution. The orchestrator repeats its own preflight checks before execution.

The full portfolio is deliberately opt-in because it is substantially more compute-intensive. Choose the records-per-topic-per-seed input deliberately. The default is 1,200; the lower settings are useful for smoke/debug runs and do **not** replace the planned full run.

## Evidence and interpretation

- Validation logs are uploaded as a 14-day artifact.
- Full-run output, reports, manifests, and hashes are uploaded as a 30-day artifact.
- A green workflow means only that the configured software checks/execution completed successfully. It does not establish independent physical ground truth, simulator fidelity, real-world performance, safety, patent clearance, novelty, or Q1 acceptance.
- Synthetic results remain `SYNTHETIC_ONLY`; no physical validation or real-world dataset is implied.
- If any fail-closed preflight fails, the portfolio orchestrator must block downstream generation.
- No classical baseline fitting is authorized by this workflow; the orchestrator default keeps it disabled.

## How to start

1. Open the repository's **Actions** tab.
2. Select **PUI89 Q1 Research Validation and 10-Seed Execution**.
3. Select **Run workflow** and choose the intended branch when the workflow is available for manual dispatch; alternatively, use a deliberate commit message prefix `[pui89-fast-track]` for full execution.
4. Leave **Run full portfolio** unchecked for validation-only, or check it to run all ten seeds after validation passes.
5. Open the run and download the artifacts. Preserve the run URL, checked-out commit SHA, logs, and artifact archive as the evidence record.

## Cost and repository visibility

The repository was confirmed public at implementation time. GitHub documents standard GitHub-hosted runners for public repositories as free. This workflow uses standard `ubuntu-latest`, not larger runners. GitHub billing policy can change; check current repository billing/usage before repeated full runs. Do not make the repository public solely to obtain free minutes if its data classification changes.

## Current limitations

The workflow file is committed to the implementation branch. The workflow is configured to start on the workflow-file installation push; actual execution and results must be checked in the Actions run and artifacts. The `workflow_dispatch` control becomes available once the workflow is present on the repository's default branch.


## Completed full fast-track evidence — 2026-12-30

Run: [52590042649](https://github.com/Pui89/PUI89-Research/actions/runs/52590042649)

- Workflow conclusion: `success`.
- Trigger event head SHA: `547124572068137272b55503352acab4fbbd9865`.
- Exact source revision checked out by that run: `6fae92ebb499d5f15e15ddbc7021c1d276a137ad` (the branch had advanced before checkout; later workflow revision pins checkout to `github.sha`).
- Governance, dossier structure and experiment-config validators: PASS.
- Pytest: 402 passed, 34 subtests passed.
- 72-workstream plan and screening: completed with 72 workers; 12 primary lanes and 60 adaptation-review lanes. Screening statuses: 12 blocked for missing evidence, 60 require adaptation review. No evidence download or model training started in the planning/screening stage.
- Ten-seed synthetic execution: PASS for seeds 8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901 and 98901. Each seed contains 1,200 records × 12 topics = 14,400 records; all ten manifests total 144,000 records. All 120 topic-seed semantic audits and all ten seed-level artifact audits passed.
- Total plan/screen worker setting: 72. Synthetic pipeline worker budget: 12 CPU workers allocated across seeds. Classical baseline fitting was not authorized; deep-learning training was not performed.
- Evidence artifact: 165 files, 68,659,752 bytes, SHA-256 `edb0476ace4bb453cae6575ff3188bfbf805713facb226c5a9d19f1c3a6dc6f0`; retained until 2027-01-28. [Download run artifact](https://github.com/Pui89/PUI89-Research/actions/runs/52590042649/artifacts/18173003109).
- Portfolio status: `TEN_SEED_SYNTHETIC_EVIDENCE_GENERATED_DOSSIER_STRUCTURE_PASS_NOT_Q1_READY`.

This is reproducible synthetic-generation and software-integrity evidence only. It does not establish independent physical ground truth, simulator fidelity, real-world performance, safety, novelty, patent clearance, completed rights review, locked-test statistical conclusions, Q1 journal status or acceptance.
