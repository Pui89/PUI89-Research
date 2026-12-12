import unittest
from tools.shared_ai_core.synthetic_all_workstreams import run_all_synthetic_smoke

class AllWorkstreamSmokeTests(unittest.TestCase):
    def test_all_twelve_routes_run_classical_and_mlp(self):
        result=run_all_synthetic_smoke()
        self.assertEqual(result["status"],"ALL_SYNTHETIC_ROUTES_COMPLETED")
        self.assertEqual(result["workstream_count"],12)
        self.assertEqual(result["experiment_count"],24)
        self.assertEqual(result["real_data_training"],"NOT_RUN")
        for report in result["reports"].values():
            self.assertEqual(report["status"],"TRAINED_AND_EVALUATED_BY_REGISTERED_BACKENDS")
            self.assertGreater(report["family_count"],0)
            self.assertTrue(report["test_metrics"])

if __name__=="__main__": unittest.main()
