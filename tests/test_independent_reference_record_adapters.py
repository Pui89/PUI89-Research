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


if __name__ == "__main__":
    unittest.main()
