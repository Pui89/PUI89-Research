import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "research_tools" / "run_q1_fasttrack_parallel.py"


def test_full_12_topic_fasttrack_runs_generation_audit_and_6x12_matrix(tmp_path):
    output = tmp_path / "fasttrack"
    result = subprocess.run(
        [sys.executable, str(RUNNER), "--output-dir", str(output),
         "--count", "120", "--seed", "8901", "--workers", "12"],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout
    summary = json.loads(result.stdout)
    assert summary["topics"] == 12
    assert summary["total_records"] == 1440
    assert summary["workstreams"] == 72
    assert summary["primary_lanes"] == 12
    assert summary["transfer_screens"] == 60
    report = json.loads((output / "parallel_execution_report.json").read_text(encoding="utf-8"))
    assert report["workers"] == 12
    assert report["training_authorized"] is False
    assert report["parallel_generation_workers"] == 12
    assert report["parallel_audit_workers"] == 12
    assert report["classical_baseline_authorized"] is False
    assert report["deep_learning_training"] == "NOT_PERFORMED"
    assert (output / "portfolio_6x12_evidence_matrix.json").is_file()
    assert (output / "audit_report.json").is_file()
