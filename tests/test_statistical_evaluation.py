import unittest

from research_tools.statistical_evaluation import (
    bootstrap_mean_ci, calibration_metrics, cohens_h, confusion_matrix,
    paired_accuracy_difference_ci, per_class_metrics,
)


class StatisticalEvaluationTests(unittest.TestCase):
    def test_confusion_matrix_and_per_class(self):
        result = per_class_metrics(["a", "a", "b"], ["a", "b", "b"])
        self.assertEqual(result["confusion_matrix"]["matrix"]["a"]["b"], 1)
        self.assertAlmostEqual(result["accuracy"], 2 / 3)
        self.assertEqual(result["per_class"]["a"]["support"], 2)

    def test_bootstrap_is_deterministic_and_finite(self):
        a = bootstrap_mean_ci([0.0, 1.0, 1.0, 1.0], seed=7, replicates=500)
        b = bootstrap_mean_ci([0.0, 1.0, 1.0, 1.0], seed=7, replicates=500)
        self.assertEqual(a, b)
        self.assertLessEqual(a["ci_low"], a["estimate"])
        self.assertGreaterEqual(a["ci_high"], a["estimate"])

    def test_cohens_h(self):
        self.assertAlmostEqual(cohens_h(0.5, 0.5), 0.0)
        self.assertGreater(cohens_h(0.8, 0.5), 0.0)

    def test_calibration_metrics(self):
        result = calibration_metrics(
            ["a", "b"],
            [{"a": 0.9, "b": 0.1}, {"a": 0.2, "b": 0.8}],
            labels=["a", "b"], bins=5,
        )
        self.assertGreaterEqual(result["multiclass_brier"], 0)
        self.assertAlmostEqual(result["top_label_ece"], 0.15)

    def test_paired_difference(self):
        result = paired_accuracy_difference_ci(
            ["a", "b", "a"], ["a", "b", "b"], ["b", "b", "a"],
            replicates=500,
        )
        self.assertAlmostEqual(result["estimate"], 1 / 3)
        self.assertEqual(result["accuracy_b"], 2 / 3)

    def test_rejects_invalid_probability_rows(self):
        with self.assertRaises(ValueError):
            calibration_metrics(["a"], [{"a": 0.2, "b": 0.2}], labels=["a", "b"])


if __name__ == "__main__":
    unittest.main()
