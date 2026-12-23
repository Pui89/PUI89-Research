import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "research_tools" / "check_12topic_manuscript_readiness.py"


def test_all_twelve_draft_foundations_are_structurally_present_but_not_submission_ready():
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(ROOT)],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads(result.stdout)
    assert report["status"] == "DRAFT_FOUNDATION_PASS_NOT_SUBMISSION_READY"
    assert report["topic_count"] == 12
    assert report["draft_foundation_count"] == 12
    assert report["empirical_results_verified"] is False
    assert report["training_authorized"] is False
    assert report["physical_validation"] == "NOT_PERFORMED"
    assert report["novelty_clearance"] == "NOT_ESTABLISHED"
    assert report["q1_submission_ready"] is False
    assert all(item["submission_ready"] is False for item in report["topics"])
    assert all(item["empirical_results_verified"] is False for item in report["topics"])
