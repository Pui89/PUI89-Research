import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
SRC = HERE.parents[1] / "src"
sys.path.insert(0, str(SRC))

from benchmark import generate, write_jsonl
from evaluate import evaluate, predict


class BenchmarkTests(unittest.TestCase):
    def test_deterministic_generation(self):
        self.assertEqual(list(generate(25, 89)), list(generate(25, 89)))

    def test_ground_truth_classes_are_declared(self):
        rows = list(generate(100, 3))
        self.assertTrue({r["gt_class"] for r in rows}.issubset({
            "NORMAL", "ENVIRONMENT_CHANGE", "MOTION_ARTIFACT", "SENSOR_FAULT", "UNKNOWN"
        }))

    def test_predict_does_not_require_ground_truth(self):
        row = {
            "channel_missing": False, "gas_channel_a_delta": 0.0,
            "gas_channel_b_delta": 0.0, "motion_rms": 0.1,
            "temperature_delta": 0.0, "pressure_delta": 0.0,
        }
        self.assertEqual(predict(row), "NORMAL")

    def test_missing_data_abstains(self):
        row = {
            "channel_missing": True, "gas_channel_a_delta": 1.0,
            "gas_channel_b_delta": 0.0, "motion_rms": 1.0,
            "temperature_delta": 1.0, "pressure_delta": 1.0,
        }
        self.assertEqual(predict(row), "UNKNOWN")

    def test_end_to_end_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.jsonl"
            write_jsonl(generate(50, 89), path)
            result = evaluate(path)
            self.assertEqual(result["samples"], 50)
            self.assertIn("confusion_matrix", result)


if __name__ == "__main__":
    unittest.main()
