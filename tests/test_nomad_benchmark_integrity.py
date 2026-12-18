import copy
import hashlib
import json
import unittest

from pui89_core.nomad_benchmark_integrity import validate_n02_fault_injection_benchmark
from pui89_core.nomad_fault_injection import run_n02_fault_injection_benchmark


def reseal(report):
    payload = dict(report)
    payload.pop("benchmark_sha256", None)
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    report["benchmark_sha256"] = hashlib.sha256(canonical).hexdigest()
    return report


class N02BenchmarkIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.report = run_n02_fault_injection_benchmark()

    def test_unmodified_benchmark_passes_independent_integrity_validation(self):
        result = validate_n02_fault_injection_benchmark(self.report)
        self.assertTrue(result["valid"], result["errors"])
        self.assertTrue(result["benchmark_sha256_valid"])
        self.assertTrue(result["scenario_set_valid"])
        self.assertTrue(result["summary_counts_valid"])
        self.assertTrue(result["ground_truth_policy_valid"])
        self.assertTrue(result["safety_boundary_valid"])
        self.assertEqual(result["validated_case_count"], 10)

    def test_payload_tampering_is_detected_by_hash(self):
        changed = copy.deepcopy(self.report)
        changed["cases"][0]["scenario_id"] = "tampered"
        result = validate_n02_fault_injection_benchmark(changed)
        self.assertFalse(result["valid"])
        self.assertFalse(result["benchmark_sha256_valid"])
        self.assertFalse(result["scenario_set_valid"])

    def test_resealed_but_inconsistent_status_is_detected(self):
        changed = copy.deepcopy(self.report)
        changed["cases"][0]["status"] = "FAIL"
        reseal(changed)
        result = validate_n02_fault_injection_benchmark(changed)
        self.assertFalse(result["valid"])
        self.assertTrue(result["benchmark_sha256_valid"])
        self.assertTrue(any("status does not agree" in item for item in result["errors"]))

    def test_safety_claim_is_rejected_even_when_hash_is_recomputed(self):
        changed = copy.deepcopy(self.report)
        changed["cases"][0]["risk_and_detection_policy"] = "SAFE"
        reseal(changed)
        result = validate_n02_fault_injection_benchmark(changed)
        self.assertFalse(result["valid"])
        self.assertFalse(result["safety_boundary_valid"])

    def test_duplicate_scenario_is_rejected(self):
        changed = copy.deepcopy(self.report)
        changed["cases"][1]["scenario_id"] = changed["cases"][0]["scenario_id"]
        reseal(changed)
        result = validate_n02_fault_injection_benchmark(changed)
        self.assertFalse(result["valid"])
        self.assertFalse(result["scenario_set_valid"])

    def test_non_dictionary_input_returns_a_validation_failure(self):
        result = validate_n02_fault_injection_benchmark(None)
        self.assertFalse(result["valid"])
        self.assertIn("benchmark result must be a dictionary", result["errors"])


if __name__ == "__main__":
    unittest.main()
