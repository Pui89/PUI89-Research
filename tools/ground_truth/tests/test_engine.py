import hashlib
import tempfile
import unittest
from pathlib import Path

from tools.ground_truth.engine import process_sample, validate_records, quality_report


class GroundTruthEngineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        (self.base / "asset.bin").write_bytes(b"pui89-fixture")

    def tearDown(self):
        self.tmp.cleanup()

    def sample(self, topic, state, origin="SYNTHETIC"):
        return {
            "sample_id": f"{topic}-001", "topic_id": topic, "data_origin": origin,
            "asset_path": "asset.bin", "group_id": f"group-{topic}", "split": "train",
            "generator": {"name": "fixture-generator", "version": "0.1", "seed": 7, "scene_state": state}
        }

    def test_c01_deterministic_appearance_group_and_hash(self):
        record = process_sample(self.sample("C01", {"appearance_group":"yellow", "visibility":"visible"}), self.base)
        self.assertEqual(record["labels"]["appearance_group"], "yellow")
        self.assertEqual(record["asset_sha256"], hashlib.sha256(b"pui89-fixture").hexdigest())
        self.assertEqual(record["training_gate"], "CLOSED")

    def test_h02_insufficient_sensor_health_becomes_unknown(self):
        record = process_sample(self.sample("H02", {
            "physical_hazard_state":"hazard_present", "sensor_evidence":{"leak":"hazard_present"},
            "sensor_health":{"leak":"fault"}
        }), self.base)
        self.assertEqual(record["labels"]["hazard_evidence_state"], "UNKNOWN")

    def test_h02_conflicting_sensor_evidence_becomes_unknown(self):
        record = process_sample(self.sample("H02", {
            "physical_hazard_state":"hazard_present",
            "sensor_evidence":{"leak":"hazard_present","smoke":"hazard_absent"},
            "sensor_health":{"leak":"healthy_fresh","smoke":"healthy_fresh"}
        }), self.base)
        self.assertEqual(record["labels"]["hazard_evidence_state"], "UNKNOWN")
        self.assertEqual(record["labels"]["conflict_state"], "CONFLICT")

    def test_n01_orders_events_and_sums_impulses(self):
        record = process_sample(self.sample("N01", {"contact_events":[
            {"event_type":"impact","timestamp_s":2.0,"impulse_ns":3.0},
            {"event_type":"lift","timestamp_s":1.0,"impulse_ns":0.5}
        ]}), self.base)
        self.assertEqual(record["labels"]["handling_events"][0]["event_type"], "lift")
        self.assertEqual(record["labels"]["impact_exposure_ns"], 3.5)

    def test_rejects_non_pilot_topic(self):
        with self.assertRaises(ValueError):
            process_sample(self.sample("S01", {}), self.base)

    def test_rejects_missing_asset(self):
        sample = self.sample("C01", {"appearance_group":"brown"})
        sample["asset_path"] = "missing.bin"
        with self.assertRaises(ValueError):
            process_sample(sample, self.base)

    def test_rejects_cross_split_group_leakage(self):
        a = process_sample(self.sample("C01", {"appearance_group":"brown"}), self.base)
        b = dict(a, sample_id="C01-002", split="test")
        self.assertTrue(any("group leakage" in e for e in validate_records([a,b])))

    def test_synthetic_real_strata_cannot_be_mixed(self):
        record = process_sample(self.sample("C01", {"appearance_group":"brown"}), self.base)
        record["evidence_stratum"] = "REAL_ONLY"
        self.assertTrue(any("stratum mismatch" in e for e in validate_records([record])))

    def test_training_gate_is_never_open(self):
        record = process_sample(self.sample("C01", {"appearance_group":"brown"}), self.base)
        record["training_gate"] = "OPEN"
        self.assertTrue(any("training gate" in e for e in validate_records([record])))

    def test_quality_report_does_not_claim_metrics(self):
        record = process_sample(self.sample("C01", {"appearance_group":"brown"}), self.base)
        report = quality_report([record], [])
        self.assertEqual(report["performance_metrics"], "NOT_COMPUTED")
        self.assertEqual(report["training_gate"], "CLOSED")


if __name__ == "__main__":
    unittest.main()
