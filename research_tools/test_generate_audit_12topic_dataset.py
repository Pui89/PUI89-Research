"""Regression tests for the fail-closed 12-topic dataset manifest audit."""
import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research_tools"))
sys.path.insert(0, str(ROOT / "src"))

from generate_audit_12topic_dataset import TOPIC_PRODUCTS, validate_manifest_envelope


def valid_manifest():
    count = 120
    topics = {}
    for topic in TOPIC_PRODUCTS:
        topics[topic] = {
            "path": f"{topic}.jsonl",
            "record_count": count,
            "sha256_jsonl": "a" * 64,
            "split_record_counts": {"train": 70, "validation": 25, "test": 25},
            "split_group_counts": {"train": 70, "validation": 25, "test": 25},
            "structural_audit": {"status": "PASS", "records_checked": count},
            "semantic_audit": {"status": "PASS", "records_checked": count},
            "training_authorized": False,
            "physical_validation": "NOT_PERFORMED",
            "model_training": "NOT_PERFORMED",
        }
    return {
        "manifest_version": 1,
        "pipeline_version": "1.0.0",
        "generator_version": "test-generator",
        "seed": 8901,
        "records_per_topic": count,
        "total_records": count * 12,
        "topic_count": 12,
        "topics": topics,
        "label_policy": {
            "human_annotation": False,
            "manual_label_correction": False,
            "ai_pseudo_labels": False,
            "unsupported_ground_truth": "UNKNOWN",
        },
        "evidence_boundary": "Synthetic structured records only.",
        "training_authorized": False,
        "physical_validation": "NOT_PERFORMED",
        "model_training": "NOT_PERFORMED",
    }


class ManifestEnvelopeTests(unittest.TestCase):
    def test_valid_manifest_envelope_is_accepted(self):
        self.assertEqual(validate_manifest_envelope(valid_manifest()), [])

    def test_total_record_count_mismatch_fails_closed(self):
        data = valid_manifest()
        data["total_records"] -= 1
        self.assertIn("total_record_count_mismatch", validate_manifest_envelope(data))

    def test_extra_or_missing_topic_fails_closed(self):
        data = valid_manifest()
        data["topics"].pop("H01")
        self.assertIn("manifest_topic_registry_mismatch", validate_manifest_envelope(data))

    def test_training_authorization_cannot_be_enabled(self):
        data = valid_manifest()
        data["training_authorized"] = True
        self.assertIn("training_must_remain_unauthorized", validate_manifest_envelope(data))

    def test_boolean_seed_and_record_count_are_not_integers(self):
        data = valid_manifest()
        data["seed"] = True
        data["records_per_topic"] = True
        errors = validate_manifest_envelope(data)
        self.assertIn("seed_invalid", errors)
        self.assertIn("records_per_topic_invalid", errors)

    def test_malformed_digest_fails_closed(self):
        data = valid_manifest()
        data["topics"]["H01"]["sha256_jsonl"] = "z" * 64
        self.assertIn("H01:manifest_sha256_invalid", validate_manifest_envelope(data))

    def test_topic_split_and_semantic_evidence_must_be_complete(self):
        data = valid_manifest()
        data["topics"]["N02"]["split_record_counts"]["test"] = 0
        data["topics"]["N02"]["semantic_audit"]["status"] = "NOT_RUN"
        errors = validate_manifest_envelope(data)
        self.assertIn("N02:split_record_counts_invalid", errors)
        self.assertIn("N02:semantic_audit_not_pass", errors)



    def test_generator_refuses_to_overwrite_nonempty_output_directory(self):
        import tempfile
        from pathlib import Path
        from generate_audit_12topic_dataset import generate_all

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "existing-run"
            output.mkdir()
            sentinel = output / "keep-me.txt"
            sentinel.write_text("prior evidence", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                generate_all(output, count=120, seed=8901, workers=1)
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "prior evidence")

    def test_generator_rejects_boolean_seed_and_worker_values(self):
        import tempfile
        from pathlib import Path
        from generate_audit_12topic_dataset import generate_all

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with self.assertRaises(ValueError):
                generate_all(root / "seed-bool", count=120, seed=True, workers=1)
            with self.assertRaises(ValueError):
                generate_all(root / "worker-bool", count=120, seed=8901, workers=True)


if __name__ == "__main__":
    unittest.main()
