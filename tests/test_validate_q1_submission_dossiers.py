import json
import unittest
from pathlib import Path
from tools.validate_q1_submission_dossiers import TOPICS, validate

MANIFEST=Path("config/q1_topic_submission_dossiers.v1.json")

class Q1DossierValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_all_twelve_dossiers_are_structurally_complete(self):
        self.assertEqual(validate(self.data),[])
        self.assertEqual({r["topic_id"] for r in self.data["topics"]},set(TOPICS))

    def test_stale_topic_title_fails_against_canonical_registry(self):
        data=json.loads(json.dumps(self.data))
        data["topics"][0]["title"]="Obsolete title"
        self.assertTrue(any("title does not match canonical registry" in e for e in validate(data)))

    def test_missing_synthetic_data_protocol_fails(self):
        data=json.loads(json.dumps(self.data))
        data["topics"][0]["synthetic_data"]=""
        self.assertTrue(any("synthetic_data" in e for e in validate(data)))

    def test_protocol_alignment_must_not_claim_execution(self):
        data=json.loads(json.dumps(self.data))
        data["topics"][0]["protocol_alignment"]="IMPLEMENTED_AND_VALIDATED"
        self.assertTrue(any("protocol alignment status" in e for e in validate(data)))

    def test_missing_topic_fails_closed(self):
        data=json.loads(json.dumps(self.data))
        data["topics"].pop()
        self.assertTrue(validate(data))

    def test_missing_primary_endpoint_fails(self):
        data=json.loads(json.dumps(self.data))
        data["topics"][0]["primary"]=""
        self.assertTrue(any("primary" in e for e in validate(data)))

    def test_human_annotation_and_pseudo_labels_stay_disabled(self):
        data=json.loads(json.dumps(self.data))
        data["shared_standards"]["pseudo_labels"]=True
        self.assertTrue(validate(data))

    def test_q1_gate_cannot_be_marked_ready_without_evidence(self):
        data=json.loads(json.dumps(self.data))
        data["shared_standards"]["q1_gate"]["status"]="READY"
        self.assertTrue(validate(data))

    def test_topic_collision_controls_are_required(self):
        data=json.loads(json.dumps(self.data))
        data["collision_controls"].pop("V01_vs_M01")
        self.assertTrue(validate(data))

if __name__=="__main__":
    unittest.main()
