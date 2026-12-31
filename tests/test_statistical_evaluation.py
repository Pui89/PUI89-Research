import unittest
from research_tools.statistical_evaluation import (
    bootstrap_mean_ci, calibration_metrics, cohens_h, paired_accuracy_difference_ci, per_class_metrics, regression_metrics,
)

class StatisticalEvaluationTests(unittest.TestCase):
    def test_per_class_and_confusion(self):
        r = per_class_metrics(["a", "a", "b"], ["a", "b", "b"])
        self.assertEqual(r["confusion_matrix"]["matrix"]["a"]["b"], 1)
        self.assertAlmostEqual(r["accuracy"], 2/3)
        self.assertEqual(r["per_class"]["a"]["support"], 2)

    def test_bootstrap_deterministic(self):
        a = bootstrap_mean_ci([0, 1, 1, 1], seed=7, replicates=500)
        self.assertEqual(a, bootstrap_mean_ci([0, 1, 1, 1], seed=7, replicates=500))
        self.assertLessEqual(a["ci_low"], a["ci_high"])

    def test_cohens_h(self):
        self.assertEqual(cohens_h(.5, .5), 0)
        self.assertGreater(cohens_h(.8, .5), 0)

    def test_calibration(self):
        r = calibration_metrics(["a", "b"], [{"a": .9, "b": .1}, {"a": .2, "b": .8}], ["a", "b"], bins=5)
        self.assertAlmostEqual(r["top_label_ece"], .15, places=12)

    def test_paired_difference(self):
        r = paired_accuracy_difference_ci(["a", "b", "a"], ["a", "b", "b"], ["b", "b", "a"], replicates=500)
        self.assertAlmostEqual(r["estimate"], 0.0)

    def test_invalid_probabilities_rejected(self):
        with self.assertRaises(ValueError):
            calibration_metrics(["a"], [{"a": .2, "b": .2}], ["a", "b"])

if __name__ == "__main__":
    unittest.main()

    def test_regression_metrics(self):
        result = regression_metrics([1.0, 2.0, 3.0], [1.1, 1.8, 3.2])
        self.assertEqual(result["n"], 3)
        self.assertAlmostEqual(result["mae"], 1 / 6)
        self.assertGreater(result["rmse"], 0)
        self.assertLess(result["p95_absolute_error"], 0.3)
