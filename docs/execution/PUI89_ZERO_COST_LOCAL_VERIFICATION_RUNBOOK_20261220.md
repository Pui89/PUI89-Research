# PUI89 zero-cost local verification runbook

**Purpose:** Execute the repository test suite without GitHub Actions, paid compute, or automatic dependency installation, and retain evidence tied to the exact commit tested.

## 1. Preconditions

- Use a local Python 3.10+ environment.
- Work from a clean checkout of the intended branch/commit.
- Install project/test dependencies only through an already-approved free/local route. This runner does not install packages.
- Do not add private datasets, credentials, access tokens, or personal data to the evidence bundle.

## 2. Run

From the repository root:

```bash
python scripts/run_q1_verification.py
```

The runner executes:

```bash
python -m pytest -q
```

It writes two files under `reports/local_verification/run-<UTC timestamp>/`:

- `summary.json` — commit, branch, working-tree state, Python/platform, pytest version, exact command, exit code, status and duration.
- `test_output.txt` — captured stdout/stderr and exit code.

To choose an output directory:

```bash
python scripts/run_q1_verification.py --output-dir reports/local_verification/manual-run-01
```

## 3. Interpret the result

- `PASS`: the invoked pytest suite exited with code 0 for the recorded commit. This does not prove scientific validity, novelty, dataset rights, model quality, or physical validation.
- `FAIL`: pytest ran and one or more tests failed. Preserve the output; do not relabel as pass.
- `NOT_RUN_PYTEST_UNAVAILABLE`: pytest could not be invoked. No test result exists.
- A dirty working tree is recorded in `git_status_porcelain`; do not describe the result as testing an unchanged commit unless the tree was clean.

## 4. Evidence handoff

For each run, attach or link:

1. `summary.json`
2. `test_output.txt`
3. The Git commit SHA and branch.
4. Any failure triage and subsequent fix commit.

Do not overwrite an earlier run bundle. Re-run after code changes and retain both records.

## 5. PUI89 safeguards

- No GitHub Actions are started by this script.
- No package installation, API call, dataset download, model download, or cloud/GPU job is started.
- No human annotations, manual label corrections, or pseudo-labels are created.
- Synthetic/deterministic ground truth must remain distinct from physical measurements.
- A test PASS advances only the software-verification evidence. Novelty, rights, experimental, statistical, independent-review, journal-fit and submission gates remain separate.
