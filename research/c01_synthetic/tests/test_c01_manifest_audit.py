import unittest
from c01_manifest_audit import audit_records, REQUIRED


def record(sample_id="s1", group="G0", family="family-1", split="train", pair=None):
    item = {
        "sample_id": sample_id, "group_id": group,
        "label_source": "PRE_RENDER_SCENE_CONFIGURATION",
        "evidence_class": "SYNTHETIC", "schema_version": "c01-scene-config/1.0",
        "config_sha256": "a" * 64, "seed": 1,
        "class_parameters": {"appearance": 0.5},
        "nuisance_parameters": {"illumination": 0.5},
        "base_family_id": family, "split": split,
    }
    if pair is not None:
        item["counterfactual_pair_id"] = pair
    return item


class ManifestAuditTests(unittest.TestCase):
    def test_valid_record_passes(self):
        result = audit_records([record()])
        self.assertEqual(result["status"], "PASS")

    def test_duplicate_sample_id_fails(self):
        result = audit_records([record(), record()])
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("duplicate sample_id" in e for e in result["errors"]))

    def test_base_family_cross_split_fails(self):
        result = audit_records([record(split="train"), record("s2", family="family-1", split="test")])
        self.assertTrue(any("crosses dataset splits" in e for e in result["errors"]))

    def test_counterfactual_label_change_fails(self):
        result = audit_records([record(pair="pair-1"), record("s2", group="G1", pair="pair-1")])
        self.assertTrue(any("changes group label" in e for e in result["errors"]))

    def test_non_synthetic_label_source_fails(self):
        item = record()
        item["label_source"] = "MODEL_PREDICTION"
        result = audit_records([item])
        self.assertTrue(any("unsupported label source" in e for e in result["errors"]))

    def test_empty_manifest_fails(self):
        self.assertEqual(audit_records([])["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
