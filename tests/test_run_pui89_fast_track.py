import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "research_tools" / "run_pui89_fast_track.py"


def test_plan_only_builds_72_workstream_plan_and_screen_without_data(tmp_path):
    out = tmp_path / "fast_track"
    result = subprocess.run([
        sys.executable, str(RUNNER), "--output-dir", str(out),
        "--plan-only", "--workstream-workers", "72",
    ], cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    summary = json.loads(result.stdout)
    assert summary["workstreams"] == 72
    assert summary["datasets_generated"] is False
    assert summary["screening"]["workstreams_screened"] == 72
    assert summary["screening"]["status_counts"]["SCREENED_BLOCKED_MISSING_EVIDENCE"] == 12
    assert summary["screening"]["status_counts"]["ADAPTATION_REVIEW_REQUIRED"] == 60
    plan = json.loads((out / "workstream_plan.json").read_text(encoding="utf-8"))
    assert len(plan["packets"]) == 72
    assert plan["requested_workers"] == 72
    report = json.loads((out / "evidence_readiness_report.json").read_text(encoding="utf-8"))
    assert report["training_started"] is False
    assert report["dataset_download_started"] is False


def test_rejects_out_of_range_worker_counts(tmp_path):
    result = subprocess.run([
        sys.executable, str(RUNNER), "--output-dir", str(tmp_path / "x"),
        "--plan-only", "--topic-workers", "13",
    ], cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 2
