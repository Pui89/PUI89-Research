from pathlib import Path
import unittest

from research_tools.check_local_execution_environment import inspect_environment


class LocalExecutionEnvironmentTests(unittest.TestCase):
    def test_reports_read_only_ready_state_for_absent_output(self):
        report = inspect_environment(Path("unused-pui89-test-output"), 120, 1)
        self.assertEqual(report["check_type"], "READ_ONLY_ENVIRONMENT_PREFLIGHT")
        self.assertFalse(report["dataset_generated"])
        self.assertFalse(report["model_training_performed"])
        self.assertFalse(report["training_authorized"])
        self.assertIn(report["status"], {
            "READY_FOR_LOCAL_SYNTHETIC_GENERATION", "HOLD"
        })

    def test_rejects_invalid_count_and_workers(self):
        report = inspect_environment(Path("unused-pui89-test-output"), 10, 13)
        self.assertEqual(report["status"], "HOLD")
        self.assertIn("count_must_be_at_least_120", report["problems"])
        self.assertIn("workers_must_be_between_1_and_12", report["problems"])


if __name__ == "__main__":
    unittest.main()
