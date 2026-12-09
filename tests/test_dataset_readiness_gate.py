import importlib.util
from pathlib import Path

MODULE = Path(__file__).parents[1] / "tools" / "data_intake" / "dataset_readiness_gate.py"
spec = importlib.util.spec_from_file_location("readiness_gate", MODULE)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


def inputs():
    manifest = {
        "rights_reviewed": True, "commercial_ml_cleared": True,
        "asset_provenance_reviewed": True, "privacy_reviewed": True,
        "training_approved": True, "files": [{"path": "a.jpg"}],
    }
    coverage = {
        "error_count": 0, "valid_records_profiled": 8, "warnings": [],
        "tasks": {"P01": {"class_counts": {"ripe": 4, "unripe": 4}}},
    }
    agreement = {
        "error_count": 0,
        "tasks": {"P01": {"pairwise_comparisons": [{
            "status": "COMPUTED", "cohens_kappa": 0.8,
            "annotator_a": "A", "annotator_b": "B", "disagreement_count": 0,
        }]}},
    }
    splits = {"partitions": {
        "train": ["g1", "g2"], "validation": ["g3"], "test": ["g4"],
    }}
    return manifest, coverage, agreement, splits


def test_ready_means_human_review_only():
    values = list(inputs())
    values[0]["training_approved"] = False
    report = gate.evaluate(*values)
    assert report["status"] == "READY_FOR_HUMAN_REVIEW"
    assert report["training_approved"] is False
    assert report["human_review_required"] is True


def test_missing_rights_clearance_blocks():
    values = list(inputs())
    values[0]["commercial_ml_cleared"] = False
    report = gate.evaluate(*values)
    assert report["status"] == "BLOCKED"
    assert "INTAKE_CLEARANCE_NOT_TRUE:commercial_ml_cleared" in report["blockers"]


def test_low_class_support_blocks():
    values = list(inputs())
    values[1]["tasks"]["P01"]["class_counts"]["ripe"] = 1
    assert "LOW_CLASS_SUPPORT:P01:ripe:1" in gate.evaluate(*values)["blockers"]


def test_low_kappa_blocks():
    values = list(inputs())
    values[2]["tasks"]["P01"]["pairwise_comparisons"][0]["cohens_kappa"] = 0.2
    assert any(x.startswith("KAPPA_BELOW_THRESHOLD") for x in gate.evaluate(*values)["blockers"])


def test_group_leakage_blocks():
    values = list(inputs())
    values[3]["partitions"]["test"] = ["g2"]
    assert any(x.startswith("GROUP_LEAKAGE") for x in gate.evaluate(*values)["blockers"])


def test_missing_split_blocks():
    values = list(inputs())
    values[3] = {"partitions": {"train": ["g1"], "test": ["g2"]}}
    assert "SPLIT_PARTITIONS_MISSING" in gate.evaluate(*values)["blockers"]


def test_empty_annotations_block():
    values = list(inputs())
    values[1]["valid_records_profiled"] = 0
    assert "NO_VALID_ANNOTATIONS" in gate.evaluate(*values)["blockers"]


def test_no_pairwise_agreement_blocks():
    values = list(inputs())
    values[2]["tasks"]["P01"]["pairwise_comparisons"] = []
    assert "NO_ANNOTATOR_PAIR:P01" in gate.evaluate(*values)["blockers"]
