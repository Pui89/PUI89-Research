import unittest
from pui89_core.nomad_fault_injection import run_n02_fault_injection_benchmark


class N02FaultInjectionBenchmarkTests(unittest.TestCase):
    def test_benchmark_is_deterministic(self):
        first = run_n02_fault_injection_benchmark()
        second = run_n02_fault_injection_benchmark()
        self.assertEqual(first["benchmark_sha256"], second["benchmark_sha256"])
        self.assertEqual(first["scenario_count"], 10)
        self.assertEqual(first["overall_status"], "PASS")
        self.assertEqual(first["passed_scenarios"], 10)
        self.assertEqual(first["failed_scenarios"], 0)

    def test_benchmark_cases_cover_fault_and_recovery_dimensions(self):
        result = run_n02_fault_injection_benchmark()
        ids = {case["scenario_id"] for case in result["cases"]}
        self.assertEqual(ids, {
            "nominal", "physical_camera_shutter", "physical_camera_power_cut",
            "sensor_dropout", "clock_ahead", "stale_clock",
            "correlated_camera_fault", "recovery_after_sensor_failure",
            "cross_sensor_disagreement", "stale_health_telemetry",
        })

    def test_benchmark_does_not_emit_safety_or_detection_claims(self):
        result = run_n02_fault_injection_benchmark()
        self.assertTrue(all(case["risk_and_detection_policy"] == "UNKNOWN"
                            for case in result["cases"]))
        self.assertFalse(result["ground_truth_policy"]["training_authorized"])

    def test_invalid_benchmark_configuration_rejected(self):
        with self.assertRaises(ValueError):
            run_n02_fault_injection_benchmark(time_step_s=0.0)
        with self.assertRaises(ValueError):
            run_n02_fault_injection_benchmark(recovery_min_healthy_samples=0)


if __name__ == "__main__":
    unittest.main()
