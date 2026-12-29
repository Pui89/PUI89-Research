# PUI89 Q1 GitHub Actions execution

## Workflow

- Workflow: `.github/workflows/q1-research-validation.yml`
- Triggers: manual (`workflow_dispatch`) plus a narrowly scoped push trigger for changes to this workflow file on the implementation branch. The implementation-branch push runs validation and the full ten-seed portfolio once when this workflow is first installed; ordinary source/documentation pushes do not start expensive runs.
- Branch: runs against the branch selected in the GitHub Actions UI.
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
3. Select **Run workflow** and choose the intended branch.
4. Leave **Run full portfolio** unchecked for validation-only, or check it to run all ten seeds after validation passes.
5. Open the run and download the artifacts. Preserve the run URL, commit SHA, logs, and artifact archive as the evidence record.

## Cost and repository visibility

The repository was confirmed public at implementation time. GitHub documents standard GitHub-hosted runners for public repositories as free. This workflow uses standard `ubuntu-latest`, not larger runners. GitHub billing policy can change; check current repository billing/usage before repeated full runs. Do not make the repository public solely to obtain free minutes if its data classification changes.

## Current limitations

The workflow file is committed to the implementation branch. The workflow is configured to start on the workflow-file installation push; actual execution and results must be checked in the Actions run and artifacts. The `workflow_dispatch` control becomes available once the workflow is present on the repository's default branch.
