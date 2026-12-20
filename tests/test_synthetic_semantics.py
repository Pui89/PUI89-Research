import copy
from pui89_core.topic_generators import TOPIC_PRODUCTS, generate_topic_records
from pui89_core.synthetic_semantics import validate_semantic_records

def test_all_12_topic_generators_pass_topic_specific_semantic_audit():
    for code in TOPIC_PRODUCTS:
        rows = generate_topic_records(code, 600, 20261220)
        report = validate_semantic_records(rows)
        assert report["status"] == "PASS", (code, report["errors"][:10])
        assert report["training_authorized"] is False

def test_semantic_audit_detects_wrong_canonical_target():
    row = generate_topic_records("N02", 1, 7)[0]
    row["ground_truth"]["target"] = "luggage_handling_event_reconstruction"
    report = validate_semantic_records([row])
    assert report["status"] == "FAIL"
    assert any("ground_truth_target_does_not_match_canonical_topic" in e for e in report["errors"])

def test_semantic_audit_detects_corrupted_sensor_coverage():
    row = generate_topic_records("V02", 1, 9)[0]
    row["inputs"]["usable_modality_count"] = 99
    report = validate_semantic_records([row])
    assert report["status"] == "FAIL"
    assert any("V02_asynchronous_modality_count_mismatch" in e for e in report["errors"])

def test_semantic_audit_detects_label_rule_corruption():
    row = generate_topic_records("S01", 1, 19)[0]
    if row["ground_truth"]["status"] == "KNOWN":
        row["ground_truth"]["value"] = "traversable" if row["ground_truth"]["value"] == "non_traversable" else "non_traversable"
        assert validate_semantic_records([row])["status"] == "FAIL"

def test_unknown_remains_null_and_is_not_promoted():
    row = generate_topic_records("N02", 500, 20261220)[0]
    row["ground_truth"]["status"] = "UNKNOWN"
    row["ground_truth"]["value"] = {"degradation_state": "healthy"}
    assert validate_semantic_records([row])["status"] == "FAIL"
