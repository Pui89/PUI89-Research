import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / "research_tools" / "parallel_synthetic_engine.py"
BASE = ROOT / "research_tools" / "synthetic_centroid_baseline.py"


def generate_dataset(tmp_path):
    data = tmp_path / "data"
    run = subprocess.run(
        [sys.executable, str(GEN), "generate", "--scenarios", "50",
         "--variants", "2", "--seed", "8901", "--output-dir", str(data)],
        capture_output=True, text=True,
    )
    assert run.returncode == 0, run.stderr
    return data


def test_centroid_baseline_runs_on_generated_synthetic_data(tmp_path):
    data = generate_dataset(tmp_path)
    out = tmp_path / "benchmark.json"
    run = subprocess.run(
        [sys.executable, str(BASE), "--dataset-dir", str(data), "--output", str(out)],
        capture_output=True, text=True,
    )
    assert run.returncode == 0, run.stdout + run.stderr
    result = json.loads(out.read_text())
    assert result["status"] == "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY"
    assert result["evidence_class"] == "SYNTHETIC_ONLY"
    assert result["physical_validated"] is False
    assert len(result["topics"]) == 12
    assert result["dataset_record_count"] == 12 * 50 * 2
    assert len(result["dataset_manifest_sha256"]) == 64
    assert all(0 <= item["accuracy"] <= 1 for item in result["topics"].values())


def test_baseline_refuses_dataset_file_hash_mismatch(tmp_path):
    data = generate_dataset(tmp_path)
    path = data / "C01.jsonl"
    path.write_text(path.read_text() + "\n", encoding="utf-8")
    run = subprocess.run(
        [sys.executable, str(BASE), "--dataset-dir", str(data),
         "--output", str(tmp_path / "must_not_exist.json")],
        capture_output=True, text=True,
    )
    assert run.returncode != 0
    assert "SHA-256 mismatch" in run.stderr


def test_baseline_refuses_missing_manifest(tmp_path):
    data = generate_dataset(tmp_path)
    (data / "manifest.json").unlink()
    run = subprocess.run(
        [sys.executable, str(BASE), "--dataset-dir", str(data),
         "--output", str(tmp_path / "must_not_exist.json")],
        capture_output=True, text=True,
    )
    assert run.returncode != 0
    assert "missing dataset manifest" in run.stderr
