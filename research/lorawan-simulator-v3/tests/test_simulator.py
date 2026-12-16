import tempfile
import unittest
from pathlib import Path

from simulator import Config, PROJECT_SCHEMAS, payload_hash, validate_payload, simulate_project, run


class SimulatorTests(unittest.TestCase):
    def test_all_six_projects_present(self):
        self.assertEqual(len(PROJECT_SCHEMAS), 6)

    def test_payload_hash_is_deterministic(self):
        payload = {"b": 2, "a": 1}
        self.assertEqual(payload_hash(payload), payload_hash({"a": 1, "b": 2}))

    def test_missing_and_out_of_range_are_detected(self):
        project = "AI Step-Through Scooter"
        missing, invalid = validate_payload(project, {"water_level_cm": 999})
        self.assertIn("battery_pct", missing)
        self.assertIn("water_level_cm", invalid)

    def test_simulation_is_reproducible(self):
        config = Config(packets_per_project=30, seed=89)
        _, first = simulate_project("AI HOME", config)
        _, second = simulate_project("AI HOME", config)
        self.assertEqual(first, second)

    def test_config_rejects_invalid_rate(self):
        with self.assertRaises(ValueError):
            Config(packet_loss_rate=1.5).validate()

    def test_injected_corruption_and_clock_faults_are_detected(self):
        config = Config(
            packets_per_project=10, packet_loss_rate=0, outage_rate=0,
            corruption_rate=1, timestamp_fault_rate=1, seed=89,
        )
        events, summary = simulate_project("AI HOME", config)
        received = [event for event in events if event["event"] == "RECEIVED"]
        self.assertTrue(received)
        self.assertTrue(all(event["payload_hash_valid"] is False for event in received))
        self.assertTrue(all(event["timestamp_valid"] is False for event in received))
        self.assertEqual(summary["corrupt_payloads"], len(received))
        self.assertEqual(summary["invalid_timestamps"], len(received))

    def test_out_of_order_field_is_recorded(self):
        events, _ = simulate_project("AI NOMAD", Config(packets_per_project=20))
        self.assertTrue(all("out_of_order" in event for event in events))

    def test_run_writes_three_reports(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run(Config(packets_per_project=5), str(Path(tmp) / "run"))
            self.assertTrue(Path(result["packets_csv"]).exists())
            self.assertTrue(Path(result["summary_csv"]).exists())
            self.assertTrue(Path(result["summary_json"]).exists())


if __name__ == "__main__":
    unittest.main()
