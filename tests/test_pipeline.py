from pui89_core.topics import TOPICS, get_topic
from pui89_core.synthetic import generate_records, manifest
from pui89_core.validation import validate_records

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
    rows = generate_records("S01", 5, 7); m = manifest(rows)
    assert len(m["sha256_jsonl"]) == 64
    assert m["human_annotation"] is False and m["pseudo_labels"] is False

def test_rejects_pseudo_label_fields():
    row = generate_records("H01", 1)[0]; row["pseudo_label"] = "bad"
    assert validate_records([row])["status"] == "FAIL"

def test_unknown_topic_rejected():
    try: get_topic("X99")
    except ValueError: pass
    else: raise AssertionError("unknown topic should fail")

def test_manifest_hash_matches_canonical_jsonl_bytes():
    import hashlib, json
    rows = generate_records("C02", 7, 42)
    payload = "".join(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\\n" for row in rows)
    assert manifest(rows)["sha256_jsonl"] == hashlib.sha256(payload.encode("utf-8")).hexdigest()
