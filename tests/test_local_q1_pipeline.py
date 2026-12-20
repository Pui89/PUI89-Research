import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "research_tools" / "run_q1_local_pipeline.py"


def _run(tmp_path, *extra):
    return subprocess.run([sys.executable, str(RUNNER), "--output-dir",
        str(tmp_path / "run"), "--count", "120", "--seed", "8123", *extra],
        cwd=ROOT, capture_output=True, text=True, check=False)


def test_pipeline_generates_and_audits_without_model_fitting(tmp_path):
    result = _run(tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    summary = json.loads(result.stdout)
    assert summary["status"] == "PASS_SYNTHETIC_DATA_AND_AUDIT_ONLY"
    assert summary["expected_total_records"] == 1440
    assert [s["status"] for s in summary["stages"]] == ["PASS", "PASS", "NOT_AUTHORIZED"]
    root = tmp_path / "run"
    assert json.loads((root / "manifest.json").read_text())["topic_count"] == 12
    assert json.loads((root / "audit_report.json").read_text())["status"] == "PASS"
    assert (root / "pipeline_execution_report.json").is_file()
    assert not (root / "integrated_baseline_report.json").exists()


def test_classical_baseline_requires_explicit_acknowledgement(tmp_path):
    result = _run(tmp_path, "--authorize-synthetic-baseline")
    assert result.returncode == 0, result.stdout + result.stderr
    summary = json.loads(result.stdout)
    assert summary["status"] == "PASS_SYNTHETIC_BASELINE_COMPLETED"
    assert summary["stages"][-1]["status"] == "PASS"
    report = json.loads((tmp_path / "run" / "integrated_baseline_report.json").read_text())
    assert report["topic_count"] == 12
    assert report["evidence_class"] == "SYNTHETIC_ONLY"
    assert report["physical_validated"] is False


def test_existing_run_directory_is_never_overwritten(tmp_path):
    root = tmp_path / "run"
    root.mkdir()
    (root / "keep.txt").write_text("preserve")
    result = _run(tmp_path)
    assert result.returncode == 2
    assert "not empty" in result.stderr
    assert (root / "keep.txt").read_text() == "preserve"
