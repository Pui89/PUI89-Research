import unittest

from pui89_core.independent_references import TOPIC_REFERENCE_FUNCTIONS, audit_synthetic_record
from pui89_core.topic_generators import generate_topic_records


class IndependentReferenceRecordAdapterTests(unittest.TestCase):
    def test_all_twelve_topic_adapters_execute_without_generator_import(self):
        self.assertEqual(len(TOPIC_REFERENCE_FUNCTIONS), 12)
        for topic in TOPIC_REFERENCE_FUNCTIONS:
            with self.subTest(topic=topic):
                records = generate_topic_records(topic, count=4, seed=8901)
                for record in records:
                    result = audit_synthetic_record(topic, record)
                    self.assertEqual(result["topic_id"], topic)
                    self.assertIn(result["reference_status"], {"KNOWN", "UNKNOWN"})
                    self.assertIn(result["ground_truth_status"], {"KNOWN", "UNKNOWN"})
                    self.assertIn(result["evaluable"], {True, False})
                    if not result["evaluable"]:
                        self.assertIsNone(result["agreement"])

    def test_faulted_h02_and_m02_remain_unknown_when_required_evidence_is_missing(self):
        h02 = generate_topic_records("H02", count=1, seed=8901)[0]
        h02["inputs"]["sensor_fault"] = {k: True for k in h02["inputs"]["sensor_fault"]}
        h02_result = audit_synthetic_record("H02", h02)
        self.assertEqual(h02_result["reference_status"], "UNKNOWN")

        m02 = generate_topic_records("M02", count=1, seed=8901)[0]
        m02["inputs"]["wheel_speed_valid"] = False
        m02_result = audit_synthetic_record("M02", m02)
        self.assertEqual(m02_result["reference_status"], "UNKNOWN")


    def test_known_n01_event_is_compared_to_event_type_field(self):
        records = generate_topic_records("N01", count=32, seed=8901)
        outcomes = [audit_synthetic_record("N01", row) for row in records]
        self.assertTrue(all(row["evaluable"] for row in outcomes))
        self.assertGreater(sum(row["agreement"] for row in outcomes), 24)

    def test_v02_known_evidence_is_not_misreported_as_unknown(self):
        row = generate_topic_records("V02", count=200, seed=8901)
        known = next(x for x in row if x["ground_truth"]["status"] == "KNOWN")
        result = audit_synthetic_record("V02", known)
        self.assertEqual(result["reference_status"], "KNOWN")
        self.assertTrue(result["evaluable"])



    def test_s02_signal_family_reference_separates_nominal_terrain_and_robot_sources(self):
        records = generate_topic_records("S02", count=240, seed=20261230)
        outcomes = [audit_synthetic_record("S02", row) for row in records
                    if row["ground_truth"]["status"] == "KNOWN"]
        self.assertGreater(len(outcomes), 140)
        self.assertGreater(sum(row["agreement"] for row in outcomes) / len(outcomes), 0.98)

    def test_h02_known_flags_use_prethresholded_hazard_families(self):
        records = generate_topic_records("H02", count=100, seed=8901)
        known = [row for row in records if row["ground_truth"]["status"] == "KNOWN"]
        self.assertTrue(known)
        for row in known:
            result = audit_synthetic_record("H02", row)
            self.assertTrue(result["evaluable"])
            self.assertTrue(result["agreement"])


if __name__ == "__main__":
    unittest.main()
