import random
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from simulate_factory import encode_remaining_length, make_record, robust_anomaly
class SimulatorTests(unittest.TestCase):
    def test_mqtt_remaining_length(self):
        self.assertEqual(encode_remaining_length(0), b"\x00")
        self.assertEqual(encode_remaining_length(127), b"\x7f")
        self.assertEqual(encode_remaining_length(128), b"\x80\x01")
    def test_warmup_is_not_anomaly(self):
        flag, score = robust_anomaly(10.0, [1.0] * 7)
        self.assertFalse(flag); self.assertEqual(score, 0.0)
    def test_spike_is_detected_after_baseline(self):
        history=[2.0,2.01,1.99,2.0,2.02,1.98,2.0,2.01,1.99]
        flag,score=robust_anomaly(4.0,history)
        self.assertTrue(flag); self.assertGreater(score,4.5)
    def test_injected_fault_is_explicit_and_advisory(self):
        record=make_record(35,random.Random(1),[2.0]*10)
        self.assertTrue(record["simulation"]["injected_fault"])
        self.assertEqual(record["ai_advisory"]["control_authority"],"NONE_ADVISORY_ONLY")
if __name__ == "__main__":
    unittest.main()
