import copy, hashlib, pytest
from pui89_core.topic_generators import TOPIC_PRODUCTS, build_manifest, canonical_jsonl, generate_topic_records, validate_topic_records

def test_all_12_topics_generate_valid_records():
 assert len(TOPIC_PRODUCTS)==12
 for code in TOPIC_PRODUCTS:
  rows=generate_topic_records(code,25,89); report=validate_topic_records(rows)
  assert report["status"]=="PASS",(code,report)
  assert report["topic_codes"]==[code]
  assert all(x["ground_truth"]["source"] for x in rows if x["ground_truth"]["status"]=="KNOWN")
def test_seed_reproducibility_and_manifest_hash():
 a=generate_topic_records("S01",12,42); assert a==generate_topic_records("S01",12,42)
 assert build_manifest(a)["sha256_jsonl"]==hashlib.sha256(canonical_jsonl(a)).hexdigest()
def test_unknown_values_are_null():
 for code in TOPIC_PRODUCTS:
  rows=generate_topic_records(code,100,17)
  assert all(x["ground_truth"]["value"] is None for x in rows if x["ground_truth"]["status"]=="UNKNOWN")
def test_policy_validator_rejects_pseudo_and_model_labels():
 row=copy.deepcopy(generate_topic_records("C01",1)[0]); row["ground_truth"]["pseudo_label"]=True
 assert validate_topic_records([row])["status"]=="FAIL"
 row=copy.deepcopy(generate_topic_records("C01",1)[0]); row["ground_truth"]["model_prediction"]="group_1"
 assert validate_topic_records([row])["status"]=="FAIL"
def test_M02_ground_truth_is_equation_derived_not_ai_prediction():
 gt=generate_topic_records("M02",1,9)[0]["ground_truth"]
 assert gt["source"]=="declared_simplified_dynamics_equations_and_initial_state"
 assert "next_speed_mps" in gt["value"] and "simulator target" in gt["rule"]
 assert gt["ai_prediction_used_as_ground_truth"] is False
def test_invalid_topic_and_count_rejected():
 with pytest.raises(ValueError): generate_topic_records("X99")
 with pytest.raises(ValueError): generate_topic_records("C01",0)
def test_mixed_topic_dataset_rejected():
 assert validate_topic_records(generate_topic_records("C01",1)+generate_topic_records("C02",1))["status"]=="FAIL"
