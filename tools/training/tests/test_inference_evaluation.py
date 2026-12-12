import unittest
from tools.training.inference_evaluation import run_inference, evaluate_predictions, predict_one

class InferenceEvaluationTests(unittest.TestCase):
    def test_classifier_inference_and_metrics(self):
        artifact={"model_type":"nearest_centroid_cpu_baseline","feature_width":1,
                  "model":{"safe":[0.0],"hazard":[10.0]}}
        rows=[{"sample_id":"a","feature_vector":[0.1],"target":"safe"},
              {"sample_id":"b","feature_vector":[9.9],"target":"hazard"}]
        preds=run_inference(artifact,rows)
        self.assertEqual([p["prediction"] for p in preds],["safe","hazard"])
        self.assertEqual(evaluate_predictions(rows,preds,"classification")["accuracy"],1.0)

    def test_regression_inference_and_metrics(self):
        artifact={"model_type":"ordinary_least_squares_cpu_baseline","feature_width":1,"model":[2.0]}
        rows=[{"sample_id":"a","feature_vector":[1.0],"target":2.0},
              {"sample_id":"b","feature_vector":[2.0],"target":4.0}]
        preds=run_inference(artifact,rows)
        metrics=evaluate_predictions(rows,preds,"regression")
        self.assertEqual(metrics["mae"],0.0)
        self.assertEqual(metrics["rmse"],0.0)

    def test_wrong_feature_width_is_blocked(self):
        with self.assertRaises(ValueError):
            predict_one({"model_type":"nearest_centroid_cpu_baseline","feature_width":2,"model":{"x":[0,0]}},[0])

if __name__=="__main__":
    unittest.main()
