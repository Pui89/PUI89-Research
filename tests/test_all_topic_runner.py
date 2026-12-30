import unittest

from scripts.run_all_topics import BLOCKED_TRAINING, assign_group_splits, label_for, split_name, train_centroid, predict


class AllTopicRunnerTests(unittest.TestCase):
    def test_scalar_and_nested_ground_truth_labels_are_extracted(self):
        self.assertEqual(
            label_for("H01", {"ground_truth": {"status": "KNOWN", "value": "occupied"}}),
            "occupied",
        )
        self.assertEqual(
            label_for("N01", {"ground_truth": {"status": "KNOWN", "value": {"event_type": "impact"}}}),
            "impact",
        )
        self.assertIsNone(
            label_for("N01", {"ground_truth": {"status": "UNKNOWN", "value": None}})
        )

    def test_record_split_is_deterministic(self):
        record_id = "C01-topic-v1-89-000001"
        self.assertEqual(split_name(record_id, 89), split_name(record_id, 89))

    def test_records_from_same_scene_never_cross_splits(self):
        rows = [
            {"record_id": "r1", "scene_id": "scene-a"},
            {"record_id": "r2", "scene_id": "scene-a"},
            {"record_id": "r3", "scene_id": "scene-b"},
        ]
        splits = assign_group_splits(rows, 89)
        self.assertEqual(splits["r1"], splits["r2"])
        self.assertIn(splits["r3"], {"train", "validation", "test"})

    def test_records_from_same_episode_never_cross_splits(self):
        rows = [
            {"record_id": "r1", "scene_id": "scene-a", "episode_id": "episode-a"},
            {"record_id": "r2", "scene_id": "scene-b", "episode_id": "episode-a"},
            {"record_id": "r3", "scene_id": "scene-c", "episode_id": "episode-b"},
        ]
        splits = assign_group_splits(rows, 89)
        self.assertEqual(splits["r1"], splits["r2"])
        self.assertIn(splits["r3"], {"train", "validation", "test"})

    def test_site_device_group_takes_precedence_over_episode_for_ood_split(self):
        rows = [
            {"record_id": "r1", "scene_id": "s1", "episode_id": "e1", "site_device_group_id": "g1"},
            {"record_id": "r2", "scene_id": "s2", "episode_id": "e2", "site_device_group_id": "g1"},
            {"record_id": "r3", "scene_id": "s3", "episode_id": "e3", "site_device_group_id": "g2"},
        ]
        splits = assign_group_splits(rows, 89)
        self.assertEqual(splits["r1"], splits["r2"])
        self.assertIn(splits["r3"], {"train", "validation", "test"})

    def test_v02_is_eligible_after_coverage_redesign_but_shortcut_topics_fail_closed(self):
        from scripts.run_all_topics import TRAINABLE
        self.assertNotIn("V02", BLOCKED_TRAINING)
        self.assertIn("H01", BLOCKED_TRAINING)
        self.assertIn("N02", BLOCKED_TRAINING)
        self.assertIn("M02", BLOCKED_TRAINING)
        self.assertNotIn("H01", TRAINABLE)
        self.assertNotIn("N02", TRAINABLE)
        self.assertNotIn("M02", TRAINABLE)
        self.assertIn("overlapping sensor ranges", BLOCKED_TRAINING["H01"])
        self.assertIn("class-conditional observability", BLOCKED_TRAINING["N02"])
        self.assertIn("residual-based title/protocol", BLOCKED_TRAINING["N02"])

    def test_current_scientific_blockers_remain_explicit_and_fail_closed(self):
        from scripts.run_all_topics import TRAINABLE
        for topic in ("H01", "N02", "M02"):
            self.assertIn(topic, BLOCKED_TRAINING)
            self.assertNotIn(topic, TRAINABLE)
        self.assertIn("episode/group-disjoint", BLOCKED_TRAINING["H01"])
        self.assertIn("canonical residual-based title", BLOCKED_TRAINING["N02"])
        self.assertIn("uncalibrated", BLOCKED_TRAINING["M02"])

    def test_m02_remains_fail_closed_and_no_direct_yaw_residual_is_exposed(self):
        from scripts.run_all_topics import TRAINABLE
        self.assertIn("M02",BLOCKED_TRAINING); self.assertNotIn("M02",TRAINABLE)
        reason=BLOCKED_TRAINING["M02"].lower()
        self.assertIn("dynamic",reason); self.assertIn("physical",reason)
        from pui89_core.topic_generators import generate_topic_records
        rows=generate_topic_records("M02",300,8901)
        self.assertTrue(any(r["ground_truth"]["status"]=="KNOWN" for r in rows))
        for row in rows:
            x,gt=row["inputs"],row["ground_truth"]
            self.assertNotIn("reference_yaw_rate_rad_s",x); self.assertNotIn("yaw_residual_rad_s",x)
            self.assertNotIn("yaw_residual_rad_s",gt.get("value") or {})
            self.assertIn("timestamped_imu_roll_rad",x); self.assertIn("timestamped_imu_roll_rate_rad_s",x)
            self.assertNotIn("left_wheel_speed_mps",x); self.assertNotIn("right_wheel_speed_mps",x)
            if gt["status"]=="KNOWN": self.assertIn("front_wheel_speed_mps",x)
            if gt["status"]=="KNOWN": self.assertIn(gt["value"]["stability_state"],{"stable","unstable"})
            else: self.assertIsNone(gt["value"])

    def test_n02_uses_degradation_state_not_residual_as_classification_target(self):
        self.assertEqual(
            label_for("N02", {"ground_truth": {"status": "KNOWN", "value": {
                "degradation_state": "fan_efficiency_loss", "thermal_model_residual_c": 2.3
            }}}),
            "fan_efficiency_loss",
        )

    def test_c01_s01_labels_are_extracted_after_oracle_separation(self):
        self.assertEqual(
            label_for("C01", {"ground_truth": {"status": "KNOWN", "value": "appearance_group_2"}}),
            "appearance_group_2",
        )
        self.assertEqual(
            label_for("S01", {"ground_truth": {"status": "KNOWN", "value": "traversable"}}),
            "traversable",
        )
        self.assertNotIn("C01", BLOCKED_TRAINING)
        self.assertNotIn("S01", BLOCKED_TRAINING)

    def test_holdout_gate_blocks_small_or_single_class_test_sets(self):
        from scripts.run_all_topics import holdout_gate
        small = [{"ground_truth": {"status": "KNOWN", "value": "a"}} for _ in range(29)]
        self.assertEqual(holdout_gate(small, "H01")["status"], "BLOCKED_INSUFFICIENT_TEST_LABELS")
        single = [{"ground_truth": {"status": "KNOWN", "value": "a"}} for _ in range(30)]
        self.assertEqual(holdout_gate(single, "H01")["status"], "BLOCKED_SINGLE_CLASS_HOLDOUT")
        two_class = [
            {"ground_truth": {"status": "KNOWN", "value": "a" if i < 15 else "b"}}
            for i in range(30)
        ]
        self.assertEqual(holdout_gate(two_class, "H01")["status"], "PASS")

    def test_nearest_centroid_baseline_learns_separable_toy_input(self):
        rows = []
        for i in range(20):
            label = "low" if i < 10 else "high"
            rows.append({
                "inputs": {"signal": float(i < 10), "mode": label},
                "ground_truth": {"status": "KNOWN", "value": label},
            })
        model = train_centroid(rows, "H01", 7)
        self.assertEqual(model["status"], "TRAINED_BASELINE")
        self.assertEqual(predict(model, rows[0]), "low")
        self.assertEqual(predict(model, rows[-1]), "high")


if __name__ == "__main__":
    unittest.main()
