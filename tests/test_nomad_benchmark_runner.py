import json
import tempfile
import unittest
from pathlib import Path

from scripts.run_nomad_n02_benchmark import build_report, main


class N02BenchmarkRunnerTests(unittest.TestCase):
    def test_build_report_runs_benchmark_and_integrity_gate(self):
        report = build_report()
        self.assertEqual(report["report_type"], "AI_NOMAD_N02_BENCHMARK_WITH_INTEGRITY_VALIDATION")
        self.assertEqual(report["overall_result"], "PASS")
        self.assertEqual(report["benchmark"]["scenario_count"], 10)
        self.assertTrue(report["integrity_validation"]["valid"])
        self.assertFalse(report["execution_boundary"]["network_used"])
        self.assertFalse(report["execution_boundary"]["training_started"])
        self.assertFalse(report["execution_boundary"]["physical_validation_performed"])

    def test_cli_writes_machine_readable_report(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "nested" / "report.json"
            status = main(["--out", str(output)])
            self.assertEqual(status, 0)
            self.assertTrue(output.is_file())
            report = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(report["overall_result"], "PASS")
            self.assertTrue(report["integrity_validation"]["valid"])

    def test_invalid_benchmark_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            build_report(time_step_s=0)


if __name__ == "__main__":
    unittest.main()
