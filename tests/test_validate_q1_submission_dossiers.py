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

    def test_n01_event_endpoint_rejects_slip_scope(self):
        data=json.loads(json.dumps(self.data))
        data["topics"][6]["primary"]="Slip-ratio MAE/RMSE"
        self.assertTrue(any("N01: primary endpoint" in e for e in validate(data)))

    def test_n02_requires_independent_thermal_reference(self):
        data=json.loads(json.dumps(self.data))
        data["topics"][7]["independent"]="Independent clearance/kinematic checks."
        self.assertTrue(any("N02: independent reference" in e for e in validate(data)))

    def test_s02_rejects_recovery_scope_drift(self):
        data=json.loads(json.dumps(self.data))
        data["topics"][3]["novelty"]="Source attribution plus recovery-state estimation."
        self.assertTrue(any("S02: novelty scope" in e for e in validate(data)))

    def test_h02_requires_independent_hazard_sensor_oracle(self):
        data=json.loads(json.dumps(self.data))
        data["topics"][5]["independent"]="Second collision/swept-volume checker."
        self.assertTrue(any("H02: independent hazard-source" in e for e in validate(data)))

    def test_n01_n02_use_canonical_product_name(self):
        data=json.loads(json.dumps(self.data))
        data["topics"][6]["product"]="AI NOMAD"
        self.assertTrue(any("N01: product must be" in e for e in validate(data)))

if __name__=="__main__":
    unittest.main()
