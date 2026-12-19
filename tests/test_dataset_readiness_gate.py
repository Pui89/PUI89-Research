import importlib.util
from pathlib import Path

MODULE = Path(__file__).parents[1] / "tools" / "data_intake" / "dataset_readiness_gate.py"
spec = importlib.util.spec_from_file_location("readiness_gate", MODULE)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


def inputs():
    assets = []
    for asset_id, split, group in [
        ("a-train", "train", "g1"),
        ("a-val", "validation", "g2"),
        ("a-test", "test", "g3"),
    ]:
        assets.append({
            "asset_id": asset_id, "topic_id": "N01", "source_url": "https://source.example/media",
            "rights_holder": "Rights Holder Ltd", "licence_name": "CC BY 4.0",
            "rights_evidence_url": "https://source.example/licence",
            "media_origin_country": "China",
            "technology_dependency_origin": "Germany", "processing_country": "Thailand",
            "sha256": "a" * 64, "group_id": group, "split": split,
            "access_lawful": True, "download_permission": True,
            "commercial_use": True, "ai_training_permission": True,
            "derivative_permission": True, "rights_review": "PASS",
            "provenance_review": "PASS", "privacy_review": "PASS",
            "technology_exclusion_review": "PASS",
        })
    manifest = {"assets": assets, "human_annotation_used": False,
                "manual_correction_used": False, "pseudo_labels_used": False}
    labels = {"records": [{
        "topic_id": "N01", "asset_ids": ["a-train", "a-val", "a-test"], "ground_truth_source": "simulator_state",
        "human_annotation_used": False, "manual_correction_used": False,
        "pseudo_labels_used": False, "unknown_policy": "UNKNOWN",
        "source_ref": "simulator://scene-state-v1",
    }]}
    splits = {"partitions": {"train": ["g1"], "validation": ["g2"], "test": ["g3"]}}
    return manifest, labels, splits


def test_valid_manifest_is_ready_for_founder_approval_only():
    report = gate.evaluate(*inputs())
    assert report["status"] == "READY_FOR_FOUNDER_APPROVAL"
    assert report["training_approved"] is False
    assert report["founder_approval_required"] is True


def test_china_origin_media_is_allowed():
    values = list(inputs())
    values[0]["assets"][0]["media_origin_country"] = "China"
    assert not any("CHINA" in item for item in gate.evaluate(*values)["blockers"])


def test_china_origin_technology_is_blocked():
    values = list(inputs())
    values[0]["assets"][0]["technology_dependency_origin"] = "China"
    assert any("CHINA_ORIGIN_OR_CONTROL_TECHNOLOGY_PROHIBITED" in item
               for item in gate.evaluate(*values)["blockers"])


def test_missing_ai_training_permission_blocks():
    values = list(inputs())
    values[0]["assets"][0]["ai_training_permission"] = False
    assert any("AI_TRAINING_NOT_CLEARED" in item for item in gate.evaluate(*values)["blockers"])


def test_human_annotation_is_rejected():
    values = list(inputs())
    values[1]["records"][0]["human_annotation_used"] = True
    assert any("HUMAN_ANNOTATION_USED_MUST_BE_FALSE" in item
               for item in gate.evaluate(*values)["blockers"])


def test_pseudo_labels_are_rejected():
    values = list(inputs())
    values[1]["records"][0]["pseudo_labels_used"] = True
    assert any("PSEUDO_LABELS_USED_MUST_BE_FALSE" in item
               for item in gate.evaluate(*values)["blockers"])


def test_model_prediction_is_not_ground_truth():
    values = list(inputs())
    values[1]["records"][0]["ground_truth_source"] = "model_prediction"
    assert any("GROUND_TRUTH_SOURCE_NOT_ALLOWED" in item
               for item in gate.evaluate(*values)["blockers"])


def test_group_leakage_blocks():
    values = list(inputs())
    values[0]["assets"][2]["group_id"] = "g1"
    assert any(item.startswith("GROUP_LEAKAGE:g1") for item in gate.evaluate(*values)["blockers"])


def test_missing_rights_review_blocks():
    values = list(inputs())
    values[0]["assets"][0]["rights_review"] = "HOLD"
    assert any("RIGHTS_REVIEW_NOT_PASSED" in item for item in gate.evaluate(*values)["blockers"])


def test_unknown_processing_country_blocks():
    values = list(inputs())
    values[0]["assets"][0]["processing_country"] = "UNKNOWN"
    assert any("UNRESOLVED_PROCESSING_COUNTRY" in item for item in gate.evaluate(*values)["blockers"])
