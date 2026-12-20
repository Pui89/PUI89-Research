#!/usr/bin/env python3
"""Run PUI89 regression tests locally without network access or GitHub Actions.

Usage:
  python tools/run_regression_tests.py
  python tools/run_regression_tests.py --full

This script never installs packages, accesses the network, triggers CI, or changes files.
It requires Python 3.10+ and pytest to already be installed in the active environment.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

TARGETED_TESTS = [
    "tests/test_p01_p12_annotation_schema.py",
    "tests/test_validate_q1_submission_dossiers.py",
    "tests/test_canonical_12_topic_portfolio_registry.py",
    "tools/shared_ai_core/test_portfolio_orchestrator.py",
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--full",
        action="store_true",
        help="Run the complete pytest suite instead of the targeted regression set.",
    )
    args = parser.parse_args()

    if sys.version_info < (3, 10):
        print("ERROR: Python 3.10 or newer is required.", file=sys.stderr)
        return 2

    try:
        import pytest  # noqa: F401
    except ImportError:
        print(
            "ERROR: pytest is not installed in this environment. "
            "No packages were installed. Activate an environment with pytest, "
            "then rerun this script.",
            file=sys.stderr,
        )
        return 2

    command = [sys.executable, "-m", "pytest"]
    if args.full:
        command.extend(["-q"])
        print("Running the FULL test suite.")
    else:
        missing = [p for p in TARGETED_TESTS if not (ROOT / p).is_file()]
        if missing:
            print("ERROR: Expected regression test file(s) are missing:", file=sys.stderr)
            for path in missing:
                print(f"  - {path}", file=sys.stderr)
            return 2
        command.extend(["-q", *TARGETED_TESTS])
        print("Running targeted PUI89 regression tests.")

    print("Command:", " ".join(command), flush=True)
    result = subprocess.run(command, cwd=ROOT, check=False)
    if result.returncode == 0:
        print("RESULT: PASS")
    else:
        print(f"RESULT: FAIL (pytest exit code {result.returncode})")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
