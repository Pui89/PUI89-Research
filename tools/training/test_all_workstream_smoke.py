import unittest
from run_all_synthetic_smoke import run_smoke

class AllWorkstreamSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = run_smoke()

    def test_all_twelve_routes_pass(self):
        self.assertEqual(self.report["registry_workstreams"], 12)
        self.assertEqual(self.report["routes_passed"], 12, self.report["failures"])
        self.assertEqual(self.report["routes_failed"], 0)

    def test_validation_and_test_metrics_exist(self):
        for result in self.report["results"]:
            self.assertIn("validation", result["metrics"])
            self.assertIn("test", result["metrics"])
            self.assertEqual(result["status"], "SYNTHETIC_SMOKE_PASS")

    def test_report_disclaims_product_validation(self):
        self.assertEqual(self.report["report_type"], "SYNTHETIC_ONLY_NOT_PRODUCT_VALIDATION")
        self.assertTrue(self.report["limitations"])

if __name__ == "__main__":
    unittest.main()
