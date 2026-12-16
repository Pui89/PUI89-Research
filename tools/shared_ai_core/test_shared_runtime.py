import json
import tempfile
import unittest
from pathlib import Path

from tools.shared_ai_core.shared_runtime import (
    TOPICS, PRODUCTS, align_streams, edge_package_manifest, lora_plan,
    portfolio_matrix, robust_ood_score, safety_interlock, temporal_windows,
    training_preflight, validate_labels,
)

class SharedRuntimeTests(unittest.TestCase):
    def test_portfolio_is_72_workstreams(self):
        m = portfolio_matrix()
        self.assertEqual(m["topic_count"], 12)
        self.assertEqual(len(m["products"]), 6)
        self.assertEqual(m["workstream_count"], 72)
        self.assertEqual(len(m["workstreams"]), 72)
        self.assertEqual(set(TOPICS), {"C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02"})

    def test_label_policy_accepts_deterministic_and_rejects_pseudo(self):
        good = {"ground_truth_source":"scene_geometry","generation_method":"deterministic_projection",
                "human_annotation":False,"pseudo_label":False,"status":"KNOWN"}
        self.assertEqual(validate_labels([good])["status"], "PASS")
        bad = dict(good, ground_truth_source="model_prediction", pseudo_label=True)
        self.assertEqual(validate_labels([bad])["status"], "FAIL")

    def test_training_is_gated_and_never_executes(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            result=training_preflight(dataset_manifest=root/"manifest.json", model_card=None,
                topic_id="C01", rights_approved=False, privacy_approved=False,
                origin_control_approved=False, split_approved=False, command=["python","train.py"])
        self.assertEqual(result["status"], "BLOCKED")
        self.assertFalse(result["execution_started"])
        self.assertFalse(result["training_authorized"])

    def test_lora_plan_requires_rights_baseline_compute_and_hash(self):
        p=lora_plan(base_model_id="candidate",base_model_hash=None,
            license_adaptation_allowed=False,baseline_exists=False,compute_available=False)
        self.assertEqual(p["status"], "BLOCKED")
        self.assertFalse(p["training_started"])

    def test_sensor_fusion_nearest_timestamp_and_no_interpolation(self):
        result=align_streams({"rgb":[{"timestamp_s":0.0},{"timestamp_s":0.1}],
            "imu":[{"timestamp_s":0.01},{"timestamp_s":0.5}]},tolerance_s=0.02)
        self.assertEqual(result["status"],"PASS")
        self.assertEqual(len(result["rows"]),1)
        self.assertFalse(result["interpolation"])

    def test_temporal_windows_do_not_cross_sequences(self):
        rows=[{"sequence_id":"a","timestamp_s":i} for i in range(3)]
        rows += [{"sequence_id":"b","timestamp_s":i} for i in range(3)]
        windows=temporal_windows(rows,window_size=2,stride=1)
        self.assertEqual(len(windows),4)
        self.assertTrue(all(len({r["sequence_id"] for r in w})==1 for w in windows))

    def test_ood_is_not_probability_or_final_decision(self):
        result=robust_ood_score([100.0],[[0.0],[0.1],[-0.1]])
        self.assertEqual(result["status"],"SCREENED")
        self.assertIsNone(result["probability"])
        self.assertEqual(result["decision"],"REQUIRES_CALIBRATED_THRESHOLD")

    def test_edge_package_does_not_claim_deployment(self):
        with tempfile.TemporaryDirectory() as d:
            result=edge_package_manifest(model_path=Path(d)/"missing.onnx",target="CPU",runtime="onnx",
                input_schema="x",output_schema="y")
        self.assertEqual(result["status"],"BLOCKED")
        self.assertFalse(result["deployed"])

    def test_safety_interlock_defaults_to_stop_on_fault(self):
        d=safety_interlock(sensors_healthy=False,watchdog_healthy=True,
            emergency_stop=False,within_operating_limits=True,command_valid=True)
        self.assertFalse(d.permit_motion)
        self.assertEqual(d.state,"SAFE_STOP")
        ok=safety_interlock(sensors_healthy=True,watchdog_healthy=True,
            emergency_stop=False,within_operating_limits=True,command_valid=True)
        self.assertEqual(ok.state,"PERMIT_REQUEST")
        self.assertFalse(ok.permit_motion)


    def test_evaluation_counts_abstentions_and_unknown_ground_truth(self):
        from tools.shared_ai_core.shared_runtime import evaluate_classification
        result=evaluate_classification(["a","b","UNKNOWN"],["a","UNKNOWN","a"])
        self.assertEqual(result["status"],"COMPUTED")
        self.assertEqual(result["coverage"],0.5)
        self.assertEqual(result["accuracy_including_abstentions"],0.5)
        self.assertFalse(result["independent_validation"])

if __name__ == "__main__":
    unittest.main()
