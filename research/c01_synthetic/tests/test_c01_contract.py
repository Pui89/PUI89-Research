import unittest
from c01_contract import ConfigError, build_label_record, validate_config


def approved_config():
    return {
        "schema_version": "c01-scene-config/1.0",
        "founder_approval": {"status": "APPROVED", "approval_ref": "APPROVAL-EXAMPLE"},
        "profiles": {
            "G0": {"features": {"a": {"min": 0, "max": 1}, "b": {"min": 0, "max": 1}}},
            "G1": {"features": {"a": {"min": 2, "max": 3}, "b": {"min": 0, "max": 1}}},
            "G2": {"features": {"a": {"min": 0, "max": 1}, "b": {"min": 2, "max": 3}}},
            "G3": {"features": {"a": {"min": 2, "max": 3}, "b": {"min": 2, "max": 3}}},
        },
        "nuisance_ranges": {"illumination": {"min": 0, "max": 1}},
    }


class C01ContractTests(unittest.TestCase):
    def test_unapproved_config_is_rejected(self):
        config = {"schema_version": "c01-scene-config/1.0",
                  "founder_approval": {"status": "NOT_APPROVED", "approval_ref": None},
                  "profiles": {}, "nuisance_ranges": {}}
        with self.assertRaises(ConfigError):
            validate_config(config)

    def test_approved_config_validates(self):
        validate_config(approved_config())

    def test_label_uses_pre_render_scene_group(self):
        record = build_label_record(
            approved_config(), sample_id="sample-0001", group_id="G2", seed=17,
            class_parameters={"a": 0.5, "b": 2.5},
            nuisance_parameters={"illumination": 0.7})
        self.assertEqual(record["group_id"], "G2")
        self.assertEqual(record["label_source"], "PRE_RENDER_SCENE_CONFIGURATION")
        self.assertEqual(record["evidence_class"], "SYNTHETIC")

    def test_identical_group_domains_are_rejected(self):
        config = approved_config()
        config["profiles"]["G1"] = config["profiles"]["G0"]
        with self.assertRaises(ConfigError):
            validate_config(config)


if __name__ == "__main__":
    unittest.main()
