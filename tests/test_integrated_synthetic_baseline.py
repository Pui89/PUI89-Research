import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIPELINE = ROOT / "research_tools" / "generate_audit_12topic_dataset.py"
BASELINE = ROOT / "research_tools" / "integrated_synthetic_baseline.py"


def run(script, *args):
    return subprocess.run([sys.executable, str(script), *map(str, args)],
                          capture_output=True, text=True, check=False)


def make_dataset(tmp_path):
    output = tmp_path / "synthetic"
    generated = run(PIPELINE, "generate", "--count", "120", "--seed", "8123",
                    "--output-dir", output)
    assert generated.returncode == 0, generated.stdout + generated.stderr
    return output


def test_baseline_requires_explicit_synthetic_only_acknowledgement(tmp_path):
    data = make_dataset(tmp_path)
    result = run(BASELINE, "--dataset-dir", data, "--output", tmp_path / "report.json")
    assert result.returncode == 2
    assert "model fitting is gated" in result.stdout
    assert not (tmp_path / "report.json").exists()


def test_integrated_baseline_runs_all_topics_with_explicit_acknowledgement(tmp_path):
    data = make_dataset(tmp_path)
    report_path = tmp_path / "report.json"
    result = run(BASELINE, "--dataset-dir", data, "--output", report_path,
                 "--authorize-synthetic-baseline")
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert report["topic_count"] == 12
    assert report["evidence_class"] == "SYNTHETIC_ONLY"
    assert report["physical_validated"] is False
    assert set(report["topics"]) == {
        "C01", "C02", "S01", "S02", "H01", "H02",
        "N01", "N02", "V01", "V02", "M01", "M02",
    }
    for topic_id, topic in report["topics"].items():
        assert topic["status"] in {
            "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY",
            "COMPLETED_SYNTHETIC_GEOMETRIC_LOCALIZATION_BASELINE_ONLY",
            "NOT_EVALUABLE"
        }
        if topic_id == "C02" and topic["status"] == "COMPLETED_SYNTHETIC_GEOMETRIC_LOCALIZATION_BASELINE_ONLY":
            assert topic["position_error_m"]["mean"] >= 0
            assert topic["group_level_statistics"]["group_key"] == "scenario_group_id"
            assert topic["uncertainty_evaluation"]["status"] in {
                "CALIBRATED_3D_COVERAGE", "NOT_ESTIMABLE"
            }
        elif topic["status"] == "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY":
            assert 0 <= topic["accuracy"] <= 1
            assert 0 <= topic["macro_f1"] <= 1
            assert topic["confusion_matrix"]["n"] == topic["test_known_records"]
            assert topic["group_level_statistics"]["group_key"] == "scenario_group_id"
            assert topic["group_level_statistics"]["test_group_count"] >= 1
            assert "accuracy_95pct_bootstrap_ci" in topic["group_level_statistics"]
            assert "macro_f1_95pct_bootstrap_ci" in topic["group_level_statistics"]
            assert topic["group_level_statistics"]["ci_status"] in {
                "ESTIMABLE_CONDITIONALLY", "NOT_ESTIMABLE_TOO_FEW_SCENARIO_GROUPS"
            }
            assert topic["classical_baseline_comparison"]["gaussian_naive_bayes"]["accuracy"] >= 0
            assert topic["negative_control"]["status"] in {"PASS", "HOLD"}
            assert topic["negative_control"]["permutation_replicates"] == 20
            assert len(topic["ablation"]["results"]) > 0
            assert len(topic["robustness_and_shift"]["results"]) == 4
            if topic_id == "S01":
                conservative = topic["safety_evidence"]["conservative_reference_policy"]
                assert conservative["ci_status"] == "ESTIMABLE_CONDITIONALLY"
                assert conservative["false_safe_rate"] <= 0.05
                assert conservative["abstention_rate"] >= 0.0
            if topic_id in {"M01", "M02", "N01", "N02", "V01", "V02"}:
                assert topic["regression_evidence"]
                assert all(item["metrics"]["n"] > 0 for item in topic["regression_evidence"].values())
            assert topic["calibration"]["status"] in {
                "TEMPERATURE_SCALED_ON_VALIDATION", "NOT_COMPUTED"
            }


def test_baseline_rejects_tampered_dataset_hash(tmp_path):
    data = make_dataset(tmp_path)
    with (data / "C01.jsonl").open("a", encoding="utf-8") as stream:
        stream.write("{}\n")
    result = run(BASELINE, "--dataset-dir", data,
                 "--output", tmp_path / "report.json",
                 "--authorize-synthetic-baseline")
    assert result.returncode == 2
    assert "SHA-256 mismatch" in result.stdout


def test_baseline_rejects_forbidden_label_provenance(tmp_path):
    data = make_dataset(tmp_path)
    manifest = json.loads((data / "manifest.json").read_text(encoding="utf-8"))
    path = data / manifest["topics"]["C01"]["path"]
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    rows[0]["ground_truth"]["ai_prediction_used_as_ground_truth"] = True
    path.write_text("".join(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n"
                            for row in rows), encoding="utf-8")
    result = run(BASELINE, "--dataset-dir", data,
                 "--output", tmp_path / "report.json",
                 "--authorize-synthetic-baseline")
    assert result.returncode == 2
    assert "forbidden label provenance" in result.stdout