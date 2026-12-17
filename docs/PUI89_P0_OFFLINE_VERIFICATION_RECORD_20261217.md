# P0 Offline Verification Record — 2026-12-17

**Scope:** read-only repository audit and zero-cost execution attempt  
**Base commit inspected:** `9d80ade098127f82f7a017ec9b3944618d473d66` (`main`)  
**Branch:** `feat/p0-offline-verification-evidence-20261217`  
**Decision:** no GitHub Actions, dataset downloads, training, paid services, merges or deployments.

## 1. Verified repository facts

| Check | Observed evidence | Result |
|---|---|---|
| Main branch | `main` points to the merge commit for PR #158 | VERIFIED |
| Project test configuration | `pyproject.toml` defines pytest, `pythonpath = ["src"]`, and `testpaths = ["tests"]` | VERIFIED |
| Test inventory | 21 Python test modules are present under `tests/` on `main` | INVENTORIED; NOT EXECUTED |
| Main-branch C01 image colourimetry implementation | `research_tools/coconut_colorimetry.py` is absent from `main` | NOT PRESENT ON MAIN |
| Main-branch C01 test files | `research_tools/test_coconut_colorimetry.py` and `research_tools/test_counterfactual_metamorphic.py` are absent from `main` | NOT PRESENT ON MAIN |
| C01 implementation proposal | PR #134 contains the colourimetry and counterfactual code plus two test files; PR #134 remains open | OPEN PR; NOT INTEGRATED |
| PR #134 head checks | GitHub check-runs endpoint returned zero checks; commit status is pending with zero statuses | NO AUTOMATED EVIDENCE |
| Main merge commit checks | GitHub check-runs endpoint returned zero checks; commit status is pending with zero statuses | NO AUTOMATED EVIDENCE |

## 2. Execution attempt and limitation

A shallow clone of the public repository was attempted so that the existing tests could be run locally without Actions. The environment could not resolve `github.com` (DNS failure), so the clone failed before any repository code was downloaded or executed.

Therefore:

- No pytest or unittest command was executed in this environment.
- No PASS/FAIL result is claimed for the current `main` test suite.
- The nine local synthetic-fixture tests mentioned in the PR #134 description remain a historical PR-reported result, not an independently reproduced result in this verification.
- Remote source inspection is not equivalent to executing tests.

## 3. C01 integration gate

PR #134 currently contains:
- `research_tools/coconut_colorimetry.py`
- `research_tools/counterfactual_metamorphic.py`
- `research_tools/test_coconut_colorimetry.py`
- `research_tools/test_counterfactual_metamorphic.py`

These files are not present on `main` at the inspected base commit. Do not mark the C01 image-colourimetry vertical slice as integrated or tested on `main` until the PR is reconciled and its tests are run from the exact merged commit.

PR #134's own description reports nine local synthetic-fixture unit tests passed. Treat this only as reported evidence. It does not establish real-image performance, calibrated colour accuracy, orchard generalisation, biological maturity, harvest readiness or a validated model.

## 4. Safe next commands (local, no Actions)

From a clean checkout of the approved branch/commit, run:

```bash
python -m pip install -e .
python -m pytest -q
```

For the C01 research-tools tests after PR #134 is integrated or checked out explicitly:

```bash
cd research_tools
python -m unittest test_coconut_colorimetry.py test_counterfactual_metamorphic.py
```

Record the exact commit SHA, Python version, dependency versions, command, exit code, test counts and full failure output. Do not install optional dependencies or fetch datasets unless separately reviewed and approved. If network access remains unavailable, use an existing local checkout and its recorded commit SHA.

## 5. Status updates authorized by this record

- Repository configuration and test inventory: **VERIFIED / INVENTORIED**.
- Test execution on current `main`: **NOT YET VERIFIED**.
- C01 colourimetry and counterfactual implementation on current `main`: **NOT PRESENT**.
- PR #134 code: **OPEN / AWAITING RECONCILIATION**.
- Real-data rights, experiments, model training and physical validation: **UNCHANGED / HOLD as applicable**.

This record documents an audit and a blocked local execution attempt. It does not alter source code, merge PRs, or authorize downstream training.
