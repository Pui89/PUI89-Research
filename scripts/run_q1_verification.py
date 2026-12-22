#!/usr/bin/env python3
"""Run the PUI89 test suite locally and retain an auditable evidence bundle.

This script uses only the Python standard library to orchestrate pytest.
It never installs packages, downloads data, starts cloud jobs, or calls APIs.
"""
from __future__ import annotations

import argparse
import json
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def run_capture(command: list[str], cwd: Path) -> dict[str, Any]:
    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            text=True,
            capture_output=True,
            check=False,
        )
        return {
            "available": True,
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
        }
    except FileNotFoundError as exc:
        return {
            "available": False,
            "returncode": None,
            "stdout": "",
            "stderr": str(exc),
        }


def git_value(root: Path, *args: str) -> str | None:
    result = run_capture(["git", *args], root)
    if not result["available"] or result["returncode"] != 0:
        return None
    return result["stdout"].strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Evidence output directory (default: reports/local_verification/run-<UTC timestamp>).",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    started = datetime.now(timezone.utc)
    stamp = started.strftime("%Y%m%dT%H%M%SZ")
    output_dir = Path(args.output_dir) if args.output_dir else (
        root / "reports" / "local_verification" / f"run-{stamp}"
    )
    if not output_dir.is_absolute():
        output_dir = root / output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    command = [sys.executable, "-m", "pytest", "-q"]
    pytest_version = run_capture([sys.executable, "-m", "pytest", "--version"], root)

    report: dict[str, Any] = {
        "schema_version": "1.0",
        "status": "NOT_RUN",
        "started_utc": started.isoformat(),
        "finished_utc": None,
        "duration_seconds": None,
        "repository_root": ".",
        "git_commit": git_value(root, "rev-parse", "HEAD"),
        "git_branch": git_value(root, "branch", "--show-current"),
        "git_status_porcelain": git_value(root, "status", "--porcelain"),
        "environment": {
            "python_version": platform.python_version(),
            "python_implementation": platform.python_implementation(),
            "platform": platform.system(),
            "platform_release": platform.release(),
            "architecture": platform.machine(),
        },
        "pytest_version_check": {
            "available": pytest_version["available"],
            "returncode": pytest_version["returncode"],
            "stdout": pytest_version["stdout"].strip(),
            "stderr": pytest_version["stderr"].strip(),
        },
        "command": command,
        "exit_code": None,
        "notes": [
            "No dependency installation or network access is performed by this runner.",
            "A passing test suite does not establish novelty, data rights, or physical validation.",
            "Retain this evidence bundle with the exact commit tested.",
        ],
    }

    if not pytest_version["available"] or pytest_version["returncode"] != 0:
        report["status"] = "NOT_RUN_PYTEST_UNAVAILABLE"
        output = (
            "Tests were not run because pytest is unavailable in this Python environment.\n"
            "Install pytest only through an approved local/free environment, then rerun.\n"
            + pytest_version["stderr"]
        )
        (output_dir / "test_output.txt").write_text(output, encoding="utf-8")
        report["finished_utc"] = datetime.now(timezone.utc).isoformat()
        report["duration_seconds"] = 0.0
        (output_dir / "summary.json").write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        print(f"{report['status']}: evidence written to {output_dir}")
        return 2

    before = time.monotonic()
    result = run_capture(command, root)
    elapsed = time.monotonic() - before
    report["duration_seconds"] = round(elapsed, 3)
    report["finished_utc"] = datetime.now(timezone.utc).isoformat()
    report["exit_code"] = result["returncode"]
    report["status"] = "PASS" if result["returncode"] == 0 else "FAIL"

    output = (
        f"$ {' '.join(command)}\n"
        f"Exit code: {result['returncode']}\n\n"
        f"--- STDOUT ---\n{result['stdout']}\n"
        f"--- STDERR ---\n{result['stderr']}"
    )
    (output_dir / "test_output.txt").write_text(output, encoding="utf-8")
    (output_dir / "summary.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(
        f"{report['status']}: exit={result['returncode']} "
        f"duration={report['duration_seconds']}s evidence={output_dir}"
    )
    return 0 if result["returncode"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
