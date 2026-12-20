"""Offline integration tests for the PUI89 synthetic baseline benchmark."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "research_tools" / "parallel_synthetic_engine.py"
BASELINE = ROOT / "research_tools" / "synthetic_centroid_baseline.py"


def run(*args):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True)


def test_all_12_topics_generate_audit_and_baseline(tmp_path):
    data = tmp_path / "data"
    generated = run(ENGINE, "generate", "--scenarios", "60", "--variants", "2",
                    "--seed", "8901", "--output-dir", data)
    assert generated.returncode == 0, generated.stdout + generated.stderr

    audited = run(ENGINE, "audit", "--dataset-dir", data)
    assert audited.returncode == 0, audited.stdout + audited.stderr
    assert json.loads(audited.stdout)["status"] == "PASS"

    report = tmp_path / "benchmark.json"
    trained = run(BASELINE, "--dataset-dir", data, "--output", report)
    assert trained.returncode == 0, trained.stdout + trained.stderr
    result = json.loads(report.read_text(encoding="utf-8"))
    assert result["status"] == "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY"
    assert result["evidence_class"] == "SYNTHETIC_ONLY"
    assert result["physical_validated"] is False
    assert set(result["topics"]) == {
        "C01", "C02", "S01", "S02", "H01", "H02",
        "N01", "N02", "V01", "V02", "M01", "M02"
    }
    for topic, metrics in result["topics"].items():
        assert 0.0 <= metrics["accuracy"] <= 1.0, topic
        assert 0.0 <= metrics["macro_f1"] <= 1.0, topic
        assert metrics["train_records"] > 0, topic
        assert metrics["test_records"] > 0, topic
        assert metrics["feature_count"] > 0, topic


def test_c01_scalar_appearance_ground_truth_is_supported():
    sys.path.insert(0, str(ROOT / "research_tools"))
    import synthetic_centroid_baseline as baseline

    rows = []
    for split, idx, label in [
        ("train", 0, "green-dominant"), ("train", 1, "green-dominant"),
        ("train", 2, "brown-dominant"), ("train", 3, "brown-dominant"),
        ("test", 4, "green-dominant"), ("test", 5, "brown-dominant"),
    ]:
        rows.append({
            "topic_id": "C01", "sample_id": f"s{idx}",
            "scenario_group_id": f"g{idx}", "split": split,
            "features": {"appearance_signal": 0.0 if label == "green-dominant" else 1.0},
            "ground_truth": label,
            "ground_truth_provenance": {
                "human_annotation": False, "manual_correction": False,
                "ai_pseudo_label": False,
            },
            "evidence_class": "SYNTHETIC_ONLY", "physical_validated": False,
        })
    result = baseline.fit_predict(rows, "C01")
    assert result["target"] == "appearance_group"
    assert result["test_records"] == 2
    assert result["accuracy"] == 1.0


def test_baseline_rejects_forbidden_pseudo_labels():
    sys.path.insert(0, str(ROOT / "research_tools"))
    import synthetic_centroid_baseline as baseline

    row = {
        "topic_id": "C01", "sample_id": "bad", "scenario_group_id": "g",
        "split": "train", "features": {"x": 1.0},
        "ground_truth": "green-dominant",
        "ground_truth_provenance": {
            "human_annotation": False, "manual_correction": False,
            "ai_pseudo_label": True,
        },
        "evidence_class": "SYNTHETIC_ONLY", "physical_validated": False,
    }
    try:
        baseline.fit_predict([row], "C01")
    except ValueError as exc:
        assert "forbidden ground-truth source" in str(exc)
    else:
        raise AssertionError("baseline accepted a forbidden pseudo-label")
