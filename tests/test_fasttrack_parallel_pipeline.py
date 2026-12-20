import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "research_tools" / "run_q1_fasttrack_parallel.py"


def _run(tmp_path, *extra):
    out = tmp_path / "dataset"
    process = subprocess.run(
        [sys.executable, str(RUNNER), "--output-dir", str(out),
         "--count", "120", "--workers", "3", "--seed", "8901", *extra],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    return out, process


def test_parallel_generation_audit_and_72_cell_matrix(tmp_path):
    out, process = _run(tmp_path)
    assert process.returncode == 0, process.stdout + process.stderr
    result = json.loads(process.stdout)
    assert result["products"] == 6
    assert result["topics"] == 12
    assert result["workstreams"] == 72
    assert result["primary_lanes"] == 12
    assert result["transfer_screens"] == 60
    assert result["total_records"] == 1440
    assert [stage["status"] for stage in result["stages"]] == [
        "PASS", "PASS", "PASS", "NOT_AUTHORIZED"
    ]

    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["topic_count"] == 12
    assert manifest["parallel_workers"] == 3
    audit = json.loads((out / "audit_report.json").read_text(encoding="utf-8"))
    assert audit["status"] == "PASS" and audit["records_audited"] == 1440

    matrix = json.loads((out / "portfolio_6x12_evidence_matrix.json").read_text(encoding="utf-8"))
    assert matrix["product_count"] == 6 and matrix["topic_count"] == 12
    assert matrix["workstream_count"] == 72
    assert matrix["primary_topic_artifact_count"] == 12
    assert matrix["cross_product_transfer_screen_count"] == 60
    assert len({cell["workstream_id"] for cell in matrix["workstreams"]}) == 72
    for product, topic_ids in matrix["primary_topics_by_product"].items():
        assert len(topic_ids) == 2
        assert all(
            cell["lane_type"] == "PRIMARY"
            for cell in matrix["workstreams"]
            if cell["product"] == product and cell["topic_id"] in topic_ids
        )
    for cell in matrix["workstreams"]:
        assert cell["training_authorized"] is False
        assert cell["ground_truth_inheritance_allowed"] is False
        if cell["lane_type"] == "CROSS_PRODUCT_TRANSFER_SCREEN":
            assert cell["dataset_assignment"] == "NOT_ASSIGNED"
            assert cell["execution_status"] == "TRANSFER_SCREEN_NOT_RUN"
    report = json.loads((out / "parallel_execution_report.json").read_text(encoding="utf-8"))
    assert "portfolio_6x12_evidence_matrix.json" in report["artifacts"]


def test_parallel_classical_baseline_requires_explicit_acknowledgement(tmp_path):
    out, process = _run(tmp_path, "--authorize-synthetic-baseline")
    assert process.returncode == 0, process.stdout + process.stderr
    report = json.loads((out / "integrated_baseline_report.json").read_text(encoding="utf-8"))
    assert report["topic_count"] == 12
    assert report["execution"] == "parallel_per_topic"
    assert report["physical_validated"] is False


def test_runner_never_overwrites_existing_evidence(tmp_path):
    out = tmp_path / "dataset"
    out.mkdir()
    marker = out / "keep.txt"
    marker.write_text("keep", encoding="utf-8")
    process = subprocess.run(
        [sys.executable, str(RUNNER), "--output-dir", str(out),
         "--count", "120", "--workers", "2"],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    assert process.returncode == 2
    assert marker.read_text(encoding="utf-8") == "keep"
