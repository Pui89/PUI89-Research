import unittest
from pui89_evidence_contract import audit_records

def row(**overrides):
    data = {
        "topic_id":"C02","sample_id":"sample-1","evidence_class":"SIMULATED",
        "label_source":"GEOMETRY","ground_truth":{"xyz":[1.0,2.0,3.0]},
        "unknown_reason":None,"scenario_config_sha256":"b"*64,"seed":7,
        "base_family_id":"object-family-1","split":"train",
    }
    data.update(overrides)
    return data

class EvidenceContractTests(unittest.TestCase):
    def test_valid_simulated_record_passes(self):
        self.assertEqual(audit_records([row()])["status"],"PASS")
    def test_ai_prediction_is_rejected_as_ground_truth_source(self):
        result=audit_records([row(label_source="MODEL_PREDICTION")])
        self.assertEqual(result["status"],"FAIL")
    def test_unknown_requires_reason_and_null_value(self):
        self.assertEqual(audit_records([row(label_source="UNKNOWN",ground_truth=None,unknown_reason="sensor evidence missing")])["status"],"PASS")
        self.assertEqual(audit_records([row(label_source="UNKNOWN",ground_truth={"x":1},unknown_reason=None)])["status"],"FAIL")
    def test_family_split_leakage_is_rejected(self):
        result=audit_records([row(),row(sample_id="sample-2",split="test")])
        self.assertTrue(any("leaks across splits" in e for e in result["errors"]))
    def test_bad_hash_and_seed_are_rejected(self):
        result=audit_records([row(scenario_config_sha256="bad",seed=True)])
        self.assertEqual(result["status"],"FAIL")
    def test_unknown_topic_is_rejected(self):
        self.assertEqual(audit_records([row(topic_id="X99")])["status"],"FAIL")

if __name__ == "__main__":
    unittest.main()
