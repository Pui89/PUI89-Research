"""Tests for the 12-route synthetic-only smoke benchmark."""
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_all_synthetic_smoke import run_smoke

class AllWorkstreamSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = run_smoke()

    def test_registry_has_twelve_routes(self):
        self.assertEqual(self.report["registry_workstreams"], 12)

    def test_all_routes_complete(self):
        self.assertEqual(self.report["routes_passed"], 12, self.report["failures"])
        self.assertEqual(self.report["routes_failed"], 0)

    def test_every_route_has_test_metrics(self):
        for result in self.report["results"]:
            self.assertIn("test", result["metrics"])
            self.assertGreaterEqual(result["samples"]["test"], 2)
            self.assertEqual(result["status"], "SYNTHETIC_SMOKE_PASS")

    def test_report_disclaims_product_validation(self):
        self.assertEqual(self.report["report_type"], "SYNTHETIC_ONLY_NOT_PRODUCT_VALIDATION")
        self.assertTrue(self.report["limitations"])

if __name__ == "__main__":
    unittest.main()
