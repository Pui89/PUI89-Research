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


def test_timestamp_alignment_preserves_unknown_and_tolerance():
    from pui89_core.sensor_fusion import align_nearest
    aligned = align_nearest(
        [{"timestamp_ms": 100, "value": "frame-a"}, {"timestamp_ms": 200, "value": "frame-b"}],
        {"imu": [{"timestamp_ms": 98, "value": 1.2}, {"timestamp_ms": 205, "value": 1.5}]},
        tolerance_ms=5,
    )
    assert aligned[0]["streams"]["imu"] == 1.2
    assert aligned[1]["streams"]["imu"] == 1.5
    missing = align_nearest([{"timestamp_ms": 100}], {"lidar": [{"timestamp_ms": 120, "value": 3}]}, 5)
    assert missing[0]["alignment"]["lidar"]["status"] == "UNKNOWN"


def test_timestamp_alignment_rejects_unsorted_stream():
    from pui89_core.sensor_fusion import align_nearest
    try:
        align_nearest([{"timestamp_ms": 10}], {"imu": [{"timestamp_ms": 11}, {"timestamp_ms": 9}]}, 2)
    except ValueError:
        pass
    else:
        raise AssertionError("unsorted timestamps must fail")


def test_sensor_consistency_requires_multiple_sensors():
    from pui89_core.sensor_fusion import sensor_consistency
    assert sensor_consistency({"imu": 1.0}, 0.1)["status"] == "UNKNOWN"
    assert sensor_consistency({"a": 1.0, "b": 1.05}, 0.1)["status"] == "CONSISTENT"
    assert sensor_consistency({"a": 1.0, "b": 1.5}, 0.1)["status"] == "INCONSISTENT"


def test_numeric_ood_reference_and_unknown_handling():
    from pui89_core.ood import fit_numeric_reference, score_numeric_ood
    rows = [{"inputs": {"x": 1.0}}, {"inputs": {"x": 2.0}}, {"inputs": {"x": 3.0}}]
    reference = fit_numeric_reference(rows, ["x"])
    assert score_numeric_ood({"inputs": {"x": 2.0}}, reference)["status"] == "IN_DISTRIBUTION"
    assert score_numeric_ood({"inputs": {"x": 10.0}}, reference)["status"] == "OOD"
    assert score_numeric_ood({"inputs": {}}, reference)["status"] == "UNKNOWN"
