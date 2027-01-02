import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "research_tools" / "generate_audit_12topic_dataset.py"


def run(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)],
        capture_output=True, text=True, check=False,
    )


def test_integrated_pipeline_generates_and_audits_all_12_topics(tmp_path):
    output = tmp_path / "synthetic"
    generated = run("generate", "--count", "120", "--seed", "17", "--workers", "12",
                    "--output-dir", output)
    assert generated.returncode == 0, generated.stderr + generated.stdout
    manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["topic_count"] == 12
    assert manifest["total_records"] == 1440
    assert manifest["training_authorized"] is False
    assert manifest["label_policy"]["manual_label_correction"] is False
    assert set(manifest["topics"]) == set(
        ("C01", "C02", "S01", "S02", "H01", "H02", "N01", "N02", "V01", "V02", "M01", "M02")
    )
    for topic, metadata in manifest["topics"].items():
        assert metadata["record_count"] == 120
        assert metadata["semantic_audit"]["status"] == "PASS"
        assert metadata["structural_audit"]["status"] == "PASS"
        assert metadata["training_authorized"] is False
        rows = [json.loads(line) for line in (output / metadata["path"]).read_text().splitlines()]
        assert {row["split"] for row in rows} == {"train", "validation", "test"}
        assert all(row["ground_truth"]["manual_label_correction"] is False for row in rows)
        groups = {}
        for row in rows:
            groups.setdefault(row["sequence_id"], set()).add(row["split"])
        assert all(len(splits) == 1 for splits in groups.values())
    audited = run("audit", "--output-dir", output, "--workers", "12")
    assert audited.returncode == 0, audited.stderr + audited.stdout
    audit = json.loads(audited.stdout)
    assert audit["status"] == "PASS"
    assert audit["parallel_workers"] == 12
    assert audit["records_audited"] == 1440


def test_integrated_pipeline_is_reproducible_for_same_seed(tmp_path):
    first, second = tmp_path / "first", tmp_path / "second"
    for output in (first, second):
        result = run("generate", "--count", "120", "--seed", "2026",
                     "--workers", "12", "--output-dir", output)
        assert result.returncode == 0, result.stderr + result.stdout
    for topic in ("C01", "C02", "S01", "S02", "H01", "H02",
                  "N01", "N02", "V01", "V02", "M01", "M02"):
        assert (first / f"{topic}.jsonl").read_bytes() == (second / f"{topic}.jsonl").read_bytes()


def test_integrated_pipeline_detects_artifact_tampering(tmp_path):
    output = tmp_path / "synthetic"
    generated = run("generate", "--count", "120", "--seed", "29",
                    "--workers", "12", "--output-dir", output)
    assert generated.returncode == 0, generated.stderr + generated.stdout
    with (output / "C01.jsonl").open("a", encoding="utf-8") as stream:
        stream.write("{}\n")
    audited = run("audit", "--output-dir", output, "--workers", "12")
    assert audited.returncode == 1
    assert "C01:sha256_mismatch" in audited.stdout


def test_integrated_pipeline_rejects_too_small_dataset(tmp_path):
    result = run("generate", "--count", "119", "--output-dir", tmp_path / "small")
    assert result.returncode == 2
    assert "count must be >=120" in result.stderr


def test_parallel_and_serial_generation_are_byte_identical(tmp_path):
    serial, parallel = tmp_path / "serial", tmp_path / "parallel"
    for output, workers in ((serial, 1), (parallel, 12)):
        result = run("generate", "--count", "120", "--seed", "777",
                     "--workers", str(workers), "--output-dir", output)
        assert result.returncode == 0, result.stderr + result.stdout
    for topic in ("C01", "C02", "S01", "S02", "H01", "H02",
                  "N01", "N02", "V01", "V02", "M01", "M02"):
        assert (serial / f"{topic}.jsonl").read_bytes() == (parallel / f"{topic}.jsonl").read_bytes()
    serial_manifest = json.loads((serial / "manifest.json").read_text(encoding="utf-8"))
    parallel_manifest = json.loads((parallel / "manifest.json").read_text(encoding="utf-8"))
    assert serial_manifest == parallel_manifest


def test_parallel_generation_rejects_invalid_worker_count(tmp_path):
    result = run("generate", "--count", "120", "--workers", "13",
                 "--output-dir", tmp_path / "invalid")
    assert result.returncode == 2
    assert "workers must be between 1 and 12" in result.stderr


def test_parallel_and_serial_audits_are_equivalent(tmp_path):
    output = tmp_path / "synthetic"
    generated = run("generate", "--count", "120", "--seed", "991",
                    "--workers", "12", "--output-dir", output)
    assert generated.returncode == 0, generated.stderr + generated.stdout
    serial = run("audit", "--output-dir", output, "--workers", "1")
    parallel = run("audit", "--output-dir", output, "--workers", "12")
    assert serial.returncode == parallel.returncode == 0
    serial_report, parallel_report = json.loads(serial.stdout), json.loads(parallel.stdout)
    assert serial_report["status"] == parallel_report["status"] == "PASS"
    assert serial_report["records_audited"] == parallel_report["records_audited"] == 1440
    assert serial_report["problems"] == parallel_report["problems"] == []
    assert serial_report["parallel_workers"] == 1
    assert parallel_report["parallel_workers"] == 12


def test_parallel_audit_rejects_invalid_worker_count(tmp_path):
    result = run("audit", "--output-dir", tmp_path / "missing", "--workers", "13")
    assert result.returncode == 2
    assert "workers must be between 1 and 12" in result.stderr


def test_parallel_audit_rejects_manifest_path_traversal(tmp_path):
    output = tmp_path / "synthetic"
    generated = run("generate", "--count", "120", "--seed", "81",
                    "--workers", "12", "--output-dir", output)
    assert generated.returncode == 0, generated.stderr + generated.stdout
    manifest_path = output / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["topics"]["C01"]["path"] = "../../outside.jsonl"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    audited = run("audit", "--output-dir", output, "--workers", "12")
    assert audited.returncode == 1
    assert "C01:invalid_artifact_path" in audited.stdout


def test_parallel_audit_rejects_symlinked_topic_artifact(tmp_path):
    output = tmp_path / "synthetic"
    generated = run("generate", "--count", "120", "--seed", "82",
                    "--workers", "12", "--output-dir", output)
    assert generated.returncode == 0, generated.stderr + generated.stdout
    outside = tmp_path / "outside.jsonl"
    outside.write_bytes((output / "C01.jsonl").read_bytes())
    (output / "C01.jsonl").unlink()
    try:
        (output / "C01.jsonl").symlink_to(outside)
    except (OSError, NotImplementedError):
        return
    audited = run("audit", "--output-dir", output, "--workers", "12")
    assert audited.returncode == 1
    assert "C01:file_missing_or_unsafe" in audited.stdout


def test_parallel_audit_reports_corrupt_jsonl_without_worker_crash(tmp_path):
    output = tmp_path / "synthetic"
    generated = run("generate", "--count", "120", "--seed", "83",
                    "--workers", "12", "--output-dir", output)
    assert generated.returncode == 0, generated.stderr + generated.stdout
    path = output / "C01.jsonl"
    path.write_bytes(path.read_bytes() + b"not-json\\n")
    manifest_path = output / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    import hashlib
    manifest["topics"]["C01"]["sha256_jsonl"] = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    audited = run("audit", "--output-dir", output, "--workers", "12")
    assert audited.returncode == 1
    assert "C01:invalid_jsonl" in audited.stdout
