import hashlib
import tempfile
import unittest
from pathlib import Path

from training_preflight import validate_manifest


def approved(scope):
    return {
        "status": "APPROVED",
        "reviewer": "PUI89 authorized reviewer",
        "reviewed_at": "2026-12-12T10:00:00+07:00",
        "evidence_url": "https://example.org/review",
        "scope": scope,
    }


class TrainingPreflightTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.files = {}
        assets = []
        for split in ("train", "validation", "test"):
            relative = f"{split}.bin"
            path = self.root / relative
            path.write_bytes((split + "-fixture").encode())
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            self.files[split] = path
            assets.append({
                "source_url": "https://example.org/" + relative,
                "rights_holder": "Named rights holder",
                "license": "CC BY 4.0",
                "sha256": digest,
                "relative_path": relative,
                "split": split,
                "group_id": "independent-" + split,
                "rights_status": "APPROVED",
                "privacy_status": "APPROVED",
                "annotation_status": "APPROVED",
                "training_permission": True,
                "asset_approval": approved("ASSET_TRAINING"),
            })
        self.manifest = {
            "policy": "PUI89_TRAINING_APPROVED",
            "manifest_status": "APPROVED",
            "product": "coconut_harvest_ai",
            "experiment_approval": approved("TRAINING_RUN"),
            "training_config": {
                "task": "four_class_coconut_maturity",
                "framework": "pytorch",
                "code_revision": "a" * 40,
                "primary_metric": "macro_f1",
                "seed": 89,
                "epochs": 5,
                "batch_size": 4,
            },
            "model": {
                "name": "PUI89-Coconut-Baseline",
                "license": "MIT",
                "technology_origin_country": "United States",
                "china_controlled": False,
            },
            "assets": assets,
        }

    def tearDown(self):
        self.temp.cleanup()

    def test_valid_manifest_passes_preflight_but_does_not_train(self):
        report = validate_manifest(self.manifest, self.root)
        self.assertTrue(report["passed"])
        self.assertEqual(report["status"], "PREFLIGHT_PASSED_TRAINING_NOT_EXECUTED")
        self.assertFalse(report["training_started"])

    def test_unapproved_manifest_is_blocked(self):
        self.manifest["manifest_status"] = "CONDITIONAL"
        self.assertIn("training_manifest_not_approved",
                      validate_manifest(self.manifest, self.root)["errors"])

    def test_missing_human_approval_is_blocked(self):
        self.manifest["experiment_approval"]["scope"] = "INTERNAL_RESEARCH_ONLY"
        self.assertIn("missing_or_invalid_experiment_approval",
                      validate_manifest(self.manifest, self.root)["errors"])

    def test_hash_mismatch_is_blocked(self):
        self.manifest["assets"][0]["sha256"] = "0" * 64
        self.assertIn("asset_0_sha256_mismatch",
                      validate_manifest(self.manifest, self.root)["errors"])

    def test_cross_split_group_leakage_is_blocked(self):
        self.manifest["assets"][1]["group_id"] = self.manifest["assets"][0]["group_id"]
        self.assertTrue(any(e.startswith("group_leakage:")
                            for e in validate_manifest(self.manifest, self.root)["errors"]))

    def test_china_origin_media_is_not_rejected_by_training_data_gate(self):
        self.manifest["assets"][0]["origin_country"] = "China"
        report = validate_manifest(self.manifest, self.root)
        self.assertTrue(report["passed"])

    def test_china_controlled_model_technology_is_blocked(self):
        self.manifest["model"]["technology_origin_country"] = "China"
        self.manifest["model"]["china_controlled"] = True
        errors = validate_manifest(self.manifest, self.root)["errors"]
        self.assertIn("china_origin_model_or_technology_not_permitted", errors)
        self.assertIn("china_controlled_model_or_technology_not_permitted", errors)


if __name__ == "__main__":
    unittest.main()
