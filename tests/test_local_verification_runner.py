from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "run_q1_verification.py"
SPEC = importlib.util.spec_from_file_location("pui89_q1_verification", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
RUNNER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RUNNER)


def test_run_capture_records_successful_command(tmp_path: Path) -> None:
    result = RUNNER.run_capture(
        [sys.executable, "-c", "print('pui89-runner-ok')"],
        tmp_path,
    )
    assert result["available"] is True
    assert result["returncode"] == 0
    assert "pui89-runner-ok" in result["stdout"]


def test_run_capture_records_missing_executable(tmp_path: Path) -> None:
    result = RUNNER.run_capture(
        [str(tmp_path / "definitely-missing-executable")],
        tmp_path,
    )
    assert result["available"] is False
    assert result["returncode"] is None
    assert result["stderr"]


def test_git_value_returns_none_for_non_git_directory(tmp_path: Path) -> None:
    assert RUNNER.git_value(tmp_path, "rev-parse", "HEAD") is None


def test_git_value_reads_initialized_repository(tmp_path: Path) -> None:
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(
        ["git", "-c", "user.name=PUI89 Test", "-c", "user.email=test@example.invalid",
         "commit", "--allow-empty", "-qm", "test"],
        cwd=tmp_path,
        check=True,
    )
    value = RUNNER.git_value(tmp_path, "rev-parse", "HEAD")
    assert value is not None
    assert len(value) == 40
