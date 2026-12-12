import unittest
from tools.shared_ai_core.task_evaluators import EVALUATORS, evaluate

class EvaluatorMetricTests(unittest.TestCase):
    def test_p01_detection_precision_recall_f1(self):
        r=evaluate("P01","TEST",[{"ground_truth":[{"class_id":1,"box":[0,0,10,10]}],
          "predictions":[{"class_id":1,"box":[0,0,10,10],"score":0.9},
                         {"class_id":2,"box":[20,20,30,30],"score":0.8}]}])
        self.assertEqual((r["precision"],r["recall"],r["f1"]),(0.5,1.0,2/3))
    def test_p02_segmentation_iou_dice(self):
        r=evaluate("P02","TEST",[{"ground_truth":{"1":[1,2]},"prediction":{"1":[2,3]}}])
        self.assertAlmostEqual(r["classes"]["1"]["iou"],1/3)
        self.assertAlmostEqual(r["classes"]["1"]["dice"],0.5)
    def test_p03_metric_depth_error(self):
        r=evaluate("P03","TEST",[{"ground_truth_m":2.0,"prediction_m":3.0}])
        self.assertEqual(r["mae_m"],1.0); self.assertEqual(r["rmse_m"],1.0)
        self.assertEqual(r["abs_rel"],0.5)
    def test_p04_pose_error(self):
        r=evaluate("P04","TEST",[{"translation_pred_m":[0,0,0],"translation_gt_m":[0.1,0,0],"rotation_error_deg":1}])
        self.assertAlmostEqual(r["translation_error_m"],0.1); self.assertEqual(r["success_rate"],1.0)
    def test_p05_tracking_idf1(self):
        r=evaluate("P05","TEST",[{"ground_truth":{"gt1":1},"predictions":{"p1":1},"matches":[["gt1","p1"]]}])
        self.assertEqual(r["idf1"],1.0); self.assertEqual(r["id_switches"],0)
    def test_p06_fusion_and_timestamp_skew(self):
        r=evaluate("P06","TEST",[{"ground_truth":1,"prediction":1,"timestamp_skew_ms":5},
          {"ground_truth":0,"prediction":1,"timestamp_skew_ms":30}])
        self.assertEqual(r["fusion_event_f1"],2/3)
        self.assertEqual(r["within_skew_tolerance_rate"],0.5)
    def test_p07_calibration_and_ood(self):
        r=evaluate("P07","TEST",[{"confidence":0.9,"correct":True,"ood_score":0.1,"is_ood":False},
          {"confidence":0.1,"correct":False,"ood_score":0.9,"is_ood":True}])
        self.assertIsNotNone(r["ece"]); self.assertEqual(r["ood_auroc"],1.0)
    def test_p08_clean_vs_adverse_group_robustness(self):
        r=evaluate("P08","TEST",[{"condition_id":"clean","correct":True},
          {"condition_id":"rain","correct":False}])
        self.assertEqual(r["worst_group_score"],0.0)
        self.assertEqual(r["relative_corruption_drop"],1.0)
    def test_p09_action_and_contact(self):
        r=evaluate("P09","TEST",[{"action_pred":1,"action_true":1,"contact_pred":True,
          "contact_true":True,"unsafe_action_pred":False}])
        self.assertEqual(r["action_accuracy"],1.0); self.assertEqual(r["contact_precision"],1.0)
    def test_p10_safety_privacy(self):
        r=evaluate("P10","TEST",[{"policy_violation":False,"privacy_leak":False,"abstained":True,"unsafe_case":True},
          {"policy_violation":True,"privacy_leak":False,"abstained":False,"unsafe_case":True}])
        self.assertEqual(r["policy_violation_rate"],0.5); self.assertEqual(r["safe_abstention_rate"],0.5)
    def test_p11_data_integrity(self):
        r=evaluate("P11","TEST",[{"asset_id":"a","sha256":"a"*64,"source_url":"u","license_id":"CC0",
          "origin_country":"France","controller":"Lab","split":"TRAIN","annotation_version":"v1"}])
        self.assertEqual(r["provenance_completeness"],1.0)
    def test_p12_system_outcomes(self):
        r=evaluate("P12","TEST",[{"task_success":True,"latency_ms":10,"failed_to_recover":False},
          {"task_success":False,"latency_ms":30,"failed_to_recover":True}])
        self.assertEqual(r["task_success_rate"],0.5); self.assertEqual(r["p95_latency_ms"],30)
    def test_every_topic_is_registered(self):
        self.assertEqual(set(EVALUATORS),{f"P{i:02d}" for i in range(1,13)})
    def test_validation_split_cannot_be_reported_as_final_test(self):
        with self.assertRaises(ValueError):
            evaluate("P12","VALIDATION",[{"task_success":True,"latency_ms":10,"failed_to_recover":False}])

if __name__=="__main__": unittest.main()
