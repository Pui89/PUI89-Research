import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_fast_track_plan_cli_imports_from_repository_root():
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools/shared_ai_core/run_fast_track_plan.py"), "--help"],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "execution plan" in result.stdout.lower()


def test_fast_track_screen_cli_imports_from_repository_root():
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools/shared_ai_core/screen_fast_track.py"), "--help"],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "evidence-readiness" in result.stdout.lower()
