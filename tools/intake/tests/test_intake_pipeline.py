import unittest
from intake_pipeline import validate_asset, validate_training_manifest

def ready_asset():
    return {
        "asset_id":"A001","subset_id":"S01","source_id":"SRC1",
        "asset_type":"REAL_IMAGE","real_or_simulated":"REAL_CAPTURE",
        "canonical_source_url":"https://example.org/data","capture_country":"Thailand",
        "rights_holder":"Verified owner","license_id":"CC-BY-4.0",
        "license_url":"https://example.org/license","access_permission":"verified",
        "training_permission":"verified","commercial_use_permission":"verified",
        "adaptation_permission":"verified","privacy_review":"approved",
        "provenance_review":"approved","origin_control_review":"approved",
        "quality_review":"approved","file_hash_verified":"approved",
        "license_obligations_review":"approved","status":"TRAIN-READY",
        "intended_use":"P01 training","approved_uses":["P01 training"],
        "sha256":"a"*64,"topic":"P01"
    }

class IntakeGateTests(unittest.TestCase):
    def test_free_access_only_never_train(self):
        a=ready_asset(); a["status"]="FREE-ACCESS-ONLY"
        a["training_job_id"]="RUN1"
        self.assertTrue(any("non_train_ready" in e for e in validate_asset(a)))
    def test_test_only_never_train(self):
        a=ready_asset(); a["status"]="TEST-ONLY"; a["test_permission"]="verified"; a["training_job_id"]="RUN1"
        self.assertTrue(any("test_only_asset_cannot_train" in e for e in validate_asset(a)))
    def test_china_origin_blocked(self):
        a=ready_asset(); a["capture_country"]="China"
        self.assertTrue(any("china" in e for e in validate_asset(a)))
    def test_cc_by_sa_needs_obligations_review(self):
        a=ready_asset(); a["license_id"]="CC-BY-SA"; a["license_obligations_review"]="pending"
        self.assertTrue(any("license_specific" in e for e in validate_asset(a)))
    def test_cc_by_nc_requires_separate_commercial_permission(self):
        a=ready_asset(); a["license_id"]="CC-BY-NC"; a["license_obligations_review"]="approved"
        self.assertTrue(any("cc_by_nc_requires_separate_commercial_permission" in e for e in validate_asset(a)))
        a["separate_commercial_permission"]="verified"
        self.assertFalse(any("cc_by_nc_requires_separate_commercial_permission" in e for e in validate_asset(a)))
    def test_valid_manifest_requires_founder_approval(self):
        a=ready_asset()
        m={"dataset_version":"D1","model_version":"M1","experiment_id":"E1",
           "approved_topic":"P01","split_strategy":"grouped_by_orchard",
           "leakage_controls":"documented","founder_approval":True,"assets":[a]}
        self.assertEqual(validate_training_manifest(m), [])
        m["founder_approval"]=False
        self.assertTrue(any("founder_approval" in e for e in validate_training_manifest(m)))

if __name__ == "__main__": unittest.main()
