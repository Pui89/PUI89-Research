from pui89_core.topics import TOPICS, get_topic
from pui89_core.synthetic import generate_records, manifest
from pui89_core.validation import validate_records
from pui89_core.evaluation import evaluate_predictions
from pui89_core.robustness import perturb_numeric, summarize_label_stability


def test_registry_has_exactly_twelve_topics():
    assert len(TOPICS) == 12
    assert len({t.code for t in TOPICS}) == 12


def test_generation_is_reproducible():
    assert generate_records("C01", 10, 123) == generate_records("C01", 10, 123)


def test_all_topics_generate_valid_deterministic_labels():
    for topic in TOPICS:
        rows = generate_records(topic.code, 20, 89)
        result = validate_records(rows)
        assert result["status"] == "PASS", (topic.code, result)
        assert all(row["ground_truth"]["source_type"] == "deterministic_rule" for row in rows)


def test_manifest_has_hash_and_no_annotation():
    rows = generate_records("S01", 5, 7)
    m = manifest(rows)
    assert len(m["sha256_jsonl"]) == 64
    assert m["human_annotation"] is False and m["pseudo_labels"] is False


def test_rejects_pseudo_label_fields():
    row = generate_records("H01", 1)[0]
    row["pseudo_label"] = "bad"
    assert validate_records([row])["status"] == "FAIL"


def test_unknown_topic_rejected():
    try:
        get_topic("X99")
    except ValueError:
        pass
    else:
        raise AssertionError("unknown topic should fail")


def test_manifest_hash_matches_canonical_jsonl_bytes():
    import hashlib
    import json
    rows = generate_records("C02", 7, 42)
    payload = "".join(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n" for row in rows)
    assert manifest(rows)["sha256_jsonl"] == hashlib.sha256(payload.encode("utf-8")).hexdigest()


def test_evaluation_metrics_keep_predictions_separate():
    rows = generate_records("C01", 4, 4)
    predictions = [
        {"record_id": row["record_id"], "prediction": row["ground_truth"]["value"], "confidence": 0.9}
        for row in rows
    ]
    result = evaluate_predictions(rows, predictions)
    assert result["status"] == "PASS"
    assert result["accuracy"] == 1.0
    assert result["macro_f1"] == 1.0
    assert "prediction" not in rows[0]


def test_evaluation_rejects_unknown_prediction_record():
    rows = generate_records("C01", 1, 1)
    result = evaluate_predictions(rows, [{"record_id": "unknown", "prediction": "x", "confidence": 0.5}])
    assert result["status"] == "FAIL"


def test_counterfactual_does_not_mutate_parent():
    row = generate_records("S01", 1, 2)[0]
    original = row["inputs"]["slope_deg"]
    changed = perturb_numeric(row, "slope_deg", 1.0)
    assert row["inputs"]["slope_deg"] == original
    assert changed["inputs"]["slope_deg"] == original + 1.0
    assert changed["counterfactual"]["parent_record_id"] == row["record_id"]


def test_stability_summary():
    rows = generate_records("C01", 3, 9)
    assert summarize_label_stability(rows, rows)["stability"] == 1.0
