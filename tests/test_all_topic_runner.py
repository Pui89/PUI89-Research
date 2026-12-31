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
        self.assertIn("class-conditional observability", BLOCKED_TRAINING["N02"].lower())
        self.assertIn("residual-detector benchmark", BLOCKED_TRAINING["N02"])

    def test_current_scientific_blockers_remain_explicit_and_fail_closed(self):
        from scripts.run_all_topics import TRAINABLE
        for topic in ("H01", "N02", "M02"):
            self.assertIn(topic, BLOCKED_TRAINING)
            self.assertNotIn(topic, TRAINABLE)
        self.assertIn("episode/group-disjoint", BLOCKED_TRAINING["H01"])
        self.assertIn("energy-aware fan/load controller", BLOCKED_TRAINING["N02"])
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


    def test_topic_specific_hierarchical_groups_drive_disjoint_splits(self):
        rows = [
            {"record_id": "h1", "room_layout_group_id": "room-a", "episode_id": "h-1"},
            {"record_id": "h2", "room_layout_group_id": "room-a", "episode_id": "h-2"},
            {"record_id": "n1", "thermal_group_id": "thermal-a", "episode_id": "n-1"},
            {"record_id": "n2", "thermal_group_id": "thermal-a", "episode_id": "n-2"},
            {"record_id": "m1", "dynamics_group_id": "dynamics-a", "episode_id": "m-1"},
            {"record_id": "m2", "dynamics_group_id": "dynamics-a", "episode_id": "m-2"},
        ]
        splits = assign_group_splits(rows, 8901)
        self.assertEqual(splits["h1"], splits["h2"])
        self.assertEqual(splits["n1"], splits["n2"])
        self.assertEqual(splits["m1"], splits["m2"])

    def test_h01_room_layout_groups_are_repeated_and_explicit(self):
        from collections import Counter
        from pui89_core.topic_generators import generate_topic_records, validate_topic_records
        from pui89_core.synthetic_semantics import validate_semantic_records
        rows = generate_topic_records("H01", 200, 8901)
        self.assertEqual(validate_topic_records(rows)["status"], "PASS")
        semantic = validate_semantic_records(rows)
        self.assertEqual(semantic["status"], "PASS", semantic["errors"][:30])
        counts = Counter(row["room_layout_group_id"] for row in rows)
        self.assertEqual(len(counts), 8)
        self.assertEqual(set(counts.values()), {25})
        self.assertTrue(all(row["room_layout_group_id"].endswith(row["site_device_group_id"].split("-")[-1])
                            for row in rows))

    def test_h01_has_anonymous_multi_occupant_tof_grid_and_no_identity_data(self):
        from pui89_core.topic_generators import generate_topic_records, validate_topic_records
        rows = generate_topic_records("H01", 1200, 8901)
        self.assertEqual(validate_topic_records(rows)["status"], "PASS")
        valid_cells = 0
        for row in rows:
            inputs = row["inputs"]
            latent = row["ground_truth"].get("simulator_latent_truth_audit_only", {})
            self.assertFalse(inputs["identity_features_required"])
            self.assertFalse(inputs["raw_identity_data_collected"])
            self.assertIn(latent.get("occupancy_count"), (0, 1, 2, 3))
            self.assertNotIn("tof_anonymous_range_count_proxy", inputs)
            grid = inputs["tof_range_grid_m"]
            self.assertEqual(inputs["tof_range_grid_shape"], [4, 4])
            self.assertEqual(len(grid), 4)
            self.assertTrue(all(len(line) == 4 for line in grid))
            cells = [value for line in grid for value in line]
            self.assertAlmostEqual(inputs["tof_range_coverage_fraction"],
                                   sum(value is not None for value in cells) / 16.0, places=4)
            if inputs["tof_sensor_fault"]:
                self.assertTrue(all(value is None for value in cells))
            valid_cells += sum(value is not None for value in cells)
        self.assertGreater(valid_cells, 0)
        self.assertTrue(any(row["ground_truth"]["simulator_latent_truth_audit_only"]["occupancy_count"] >= 2 for row in rows))

    def test_h01_tof_connected_component_counter_handles_merging_and_sensor_abstention(self):
        from scripts.run_all_topics import estimate_h01_tof_cluster_count
        row = {"inputs": {"tof_sensor_fault": False, "tof_range_grid_m": [
            [1.0, 1.1, None, None],
            [None, 1.15, None, None],
            [None, 1.2, None, 1.3],
            [None, None, None, None],
        ]}}
        # Three vertically/horizontally connected returns form one component;
        # the isolated return forms a second component.
        self.assertEqual(estimate_h01_tof_cluster_count(row), 2)
        row["inputs"]["tof_sensor_fault"] = True
        self.assertIsNone(estimate_h01_tof_cluster_count(row))

    def test_n02_has_episode_residual_traces_and_shared_thermal_parameter_groups(self):
        from collections import Counter
        from pui89_core.topic_generators import generate_topic_records, validate_topic_records
        from pui89_core.synthetic_semantics import validate_semantic_records
        rows = generate_topic_records("N02", 100, 8901)
        self.assertEqual(validate_topic_records(rows)["status"], "PASS")
        self.assertEqual(validate_semantic_records(rows)["status"], "PASS")
        counts = Counter(row["thermal_group_id"] for row in rows)
        self.assertEqual(len(counts), 20)
        self.assertEqual(set(counts.values()), {5})
        for row in rows:
            trace = row["inputs"]["thermal_model_residual_trace_c"]
            if row["ground_truth"]["status"] == "KNOWN":
                self.assertEqual(len(trace), 30)
                self.assertTrue(all(len(pair) == 2 for pair in trace))
                self.assertIn("fan_command_fraction", row["inputs"])
                self.assertIn("fan_commanded_rpm", row["inputs"])
                self.assertIn("fan_speed_ratio", row["inputs"])
                self.assertIn("airflow_to_fan_speed_ratio", row["inputs"])
                self.assertTrue(0.0 <= row["inputs"]["fan_speed_ratio"] <= 1.2)
                self.assertGreaterEqual(row["inputs"]["airflow_to_fan_speed_ratio"], 0.0)
            else:
                self.assertIsNone(trace)

    def test_blocked_topics_receive_separate_exploratory_scores_without_gate_waiver(self):
        import argparse
        import tempfile
        from pathlib import Path
        from scripts.run_all_topics import run_topic

        with tempfile.TemporaryDirectory() as tmp:
            args = argparse.Namespace(count=1200, seed=8901)
            for topic in ("H01", "N02", "M02"):
                with self.subTest(topic=topic):
                    result = run_topic(topic, args, Path(tmp))
                    self.assertEqual(result["training"]["status"], "BLOCKED_BY_RESEARCH_GATE",
                                     result.get("semantic_validation", {}).get("errors", []))
                    diagnostic = result["exploratory_holdout"]
                    self.assertEqual(
                        diagnostic["status"],
                        "SCORED_SYNTHETIC_DIAGNOSTIC_NOT_RESEARCH_GATE_PASS",
                    )
                    self.assertTrue(diagnostic["group_disjoint"])
                    self.assertFalse(diagnostic["model_exported"])
                    self.assertGreaterEqual(diagnostic["test"]["test_known"], 30)
                    self.assertGreaterEqual(len(diagnostic["test"]["labels"]), 2)
                    if topic == "M02":
                        controls = result["m02_negative_control_diagnostics"]
                        self.assertEqual(controls["status"], "SYNTHETIC_CONTROL_DIAGNOSTICS_ONLY_NOT_RESEARCH_GATE_PASS")
                        modes = controls["by_scenario_mode"]
                        for mode in ("nominal_stable", "road_disturbance_only", "instability", "sensor_only_fault", "sensor_dropout"):
                            self.assertIn(mode, modes)
                        self.assertGreaterEqual(modes["road_disturbance_only"]["known"], 10)
                        self.assertIsNotNone(modes["road_disturbance_only"]["false_positive_rate"])
                        self.assertGreaterEqual(modes["sensor_dropout"]["unknown_abstentions"], 10)
                        self.assertIsNotNone(modes["instability"]["sensitivity"])

    def test_m02_has_shared_dynamics_groups_and_consistent_latent_parameters(self):
        from collections import Counter
        from pui89_core.topic_generators import generate_topic_records, validate_topic_records
        from pui89_core.synthetic_semantics import validate_semantic_records
        rows = generate_topic_records("M02", 100, 8901)
        self.assertEqual(validate_topic_records(rows)["status"], "PASS")
        self.assertEqual(validate_semantic_records(rows)["status"], "PASS")
        counts = Counter(row["dynamics_group_id"] for row in rows)
        self.assertEqual(len(counts), 20)
        self.assertEqual(set(counts.values()), {5})
        signatures = {}
        for row in rows:
            audit = row["ground_truth"].get("simulator_latent_truth_audit_only") or {}
            signature = tuple(audit.get(key) for key in (
                "mass_kg", "track_width_m", "com_height_m", "roll_inertia_kg_m2",
                "wheelbase_m", "surface_friction"
            ))
            group = row["dynamics_group_id"]
            if group in signatures:
                self.assertEqual(signatures[group], signature)
            signatures[group] = signature



    def test_n02_controller_policy_tuning_uses_train_validation_only(self):
        from pui89_core.n02_residual_baselines import evaluate_n02_controller_counterfactual, N02_CONTROLLER_CANDIDATES
        calibration = []
        for i in range(12):
            audit = {
                "ambient_temperature_c": 24.0 + (i % 4),
                "workload_heat_w": 48.0 + (i % 5) * 3.0,
                "battery_state_pct": 65.0 + (i % 3) * 10.0,
                "r_core_sink_k_per_w": 0.12 + (i % 4) * 0.015,
                "r_sink_air_k_per_w": 0.28 + (i % 3) * 0.04,
                "fan_efficiency_factor": 0.78 + (i % 4) * 0.05,
                "airflow_factor": 0.82 + (i % 3) * 0.08,
            }
            calibration.append({
                "ground_truth": {
                    "status": "KNOWN",
                    "value": {"degradation_state": "healthy"},
                    "simulator_latent_truth_audit_only": audit,
                }
            })
        held_out = [{
            "ground_truth": {
                "status": "KNOWN",
                "value": {"degradation_state": "fan_efficiency_loss"},
                "simulator_latent_truth_audit_only": {
                    "ambient_temperature_c": 37.0, "workload_heat_w": 70.0,
                    "battery_state_pct": 55.0, "r_core_sink_k_per_w": 0.19,
                    "r_sink_air_k_per_w": 0.88, "fan_efficiency_factor": 0.68,
                    "airflow_factor": 0.72,
                },
            }
        }]
        first = evaluate_n02_controller_counterfactual(held_out, calibration_rows=calibration)
        second = evaluate_n02_controller_counterfactual(held_out, calibration_rows=calibration)
        self.assertEqual(first, second)
        self.assertEqual(first["policy_tuning"]["status"], "TUNED_ON_SYNTHETIC_TRAIN_VALIDATION_ONLY")
        self.assertEqual(first["policy_tuning"]["calibration_episodes"], 12)
        self.assertEqual(first["policy_tuning"]["calibration_partition"], "TRAIN_AND_VALIDATION_ONLY")
        self.assertFalse(first["policy_tuning"]["tuned_on_test_data"])
        self.assertEqual(first["evaluation_partition"], "HELD_OUT_SYNTHETIC_THERMAL_PARAMETER_GROUPS")
        self.assertEqual(first["episodes"], 1)
        self.assertEqual(len(first["policy_tuning"]["candidate_scores"]), len(N02_CONTROLLER_CANDIDATES))
        self.assertEqual(len(N02_CONTROLLER_CANDIDATES), 12)
        self.assertTrue(all(candidate["high_load"] >= 0.98 for candidate in N02_CONTROLLER_CANDIDATES[8:]))
        self.assertIn("validation_metrics", first["policy_tuning"]["candidate_scores"][0])
        self.assertTrue(first["policy_tuning"]["selection_constraints"]["maximum_delivered_work_loss_pct"] == 2.0)
        self.assertTrue(first["policy_tuning"]["selected_validation_metrics"]["delivered_work_change_pct"] >= -2.0)
        self.assertTrue(all("work_retention_constraint_pass" in item for item in first["policy_tuning"]["candidate_scores"]))
        self.assertFalse(first["policy_tuning"].get("hardware_calibrated", True))

    def test_n02_paired_controller_counterfactual_is_deterministic_and_non_actuating(self):
        from pui89_core.n02_residual_baselines import evaluate_n02_controller_counterfactual
        audit = {
            "ambient_temperature_c": 25.0, "workload_heat_w": 70.0,
            "battery_state_pct": 80.0, "r_core_sink_k_per_w": 0.12,
            "r_sink_air_k_per_w": 0.28, "fan_efficiency_factor": 0.82,
            "airflow_factor": 0.9,
        }
        rows = [
            {"ground_truth": {"status": "KNOWN", "value": {"degradation_state": "healthy"},
                              "simulator_latent_truth_audit_only": audit}}
            for _ in range(3)
        ]
        report = evaluate_n02_controller_counterfactual(rows)
        self.assertEqual(report["status"], "PAIRED_SYNTHETIC_CONTROLLER_COUNTERFACTUAL_ONLY_NOT_HARDWARE_VALIDATION")
        self.assertEqual(report["episodes"], 3)
        self.assertEqual(report["skipped_episodes"], 0)
        self.assertIsInstance(report["fan_energy_change_pct"], float)
        self.assertIsInstance(report["delivered_work_change_pct"], float)

    def test_n02_threshold_calibration_uses_only_train_validation_healthy_episodes(self):
        from pui89_core.n02_residual_baselines import calibrate_n02_residual_thresholds, evaluate_n02_residual_baselines
        calibration = [
            {"ground_truth": {"status": "KNOWN", "value": {"degradation_state": "healthy"}},
             "inputs": {"thermal_model_residual_trace_c": [[0.05 + i * 0.001, 0.04] for i in range(30)]}}
            for _ in range(40)
        ]
        report = calibrate_n02_residual_thresholds(calibration, target_false_positive_rate=0.05)
        self.assertEqual(report["status"], "CALIBRATED_ON_SYNTHETIC_TRAIN_VALIDATION_HEALTHY_EPISODES")
        self.assertEqual(report["healthy_calibration_episodes"], 40)
        self.assertEqual(report["calibration_partition"], "TRAIN_AND_VALIDATION_ONLY")
        self.assertFalse(report["tuned_on_test_data"])
        test_rows = [
            {"ground_truth": {"status": "KNOWN", "value": {"degradation_state": "healthy"}},
             "inputs": {"thermal_model_residual_trace_c": [[0.06, 0.04] for _ in range(30)]}},
            {"ground_truth": {"status": "KNOWN", "value": {"degradation_state": "fan_efficiency_loss"}},
             "inputs": {"thermal_model_residual_trace_c": [[1.8, 1.2] for _ in range(30)]}},
        ]
        evaluated = evaluate_n02_residual_baselines(test_rows, calibration_rows=calibration)
        self.assertTrue(evaluated["thresholds"]["synthetic_train_validation_calibrated"])
        self.assertFalse(evaluated["thresholds"]["calibrated_to_hardware"])
        self.assertFalse(evaluated["thresholds"]["tuned_on_test_data"])
        self.assertEqual(evaluated["threshold_calibration"]["healthy_calibration_episodes"], 40)
        self.assertEqual(evaluated["detectors"]["cusum"]["fp"], 0)

    def test_n02_fixed_ewma_cusum_diagnostics_and_rule_policy_are_deterministic(self):
        from pui89_core.n02_residual_baselines import (
            evaluate_n02_residual_baselines,
            rule_based_fan_load_policy,
        )
        high = {"ground_truth": {"status": "KNOWN", "value": {"degradation_state": "fan_efficiency_loss"}},
                "inputs": {"thermal_model_residual_trace_c": [[1.8, 1.2] for _ in range(30)]}}
        low = {"ground_truth": {"status": "KNOWN", "value": {"degradation_state": "healthy"}},
               "inputs": {"thermal_model_residual_trace_c": [[0.02, 0.03] for _ in range(30)]}}
        unknown = {"ground_truth": {"status": "UNKNOWN", "value": None},
                   "inputs": {"thermal_model_residual_trace_c": None}}
        report = evaluate_n02_residual_baselines([high, low, unknown])
        self.assertEqual(report["status"], "DIAGNOSTIC_ONLY_NOT_A_COMPLETE_N02_EXPERIMENT")
        self.assertEqual(report["skipped_unknown_episodes"], 1)
        for method in ("fixed_threshold", "ewma", "cusum"):
            metrics = report["detectors"][method]
            self.assertEqual(metrics["tp"], 1)
            self.assertEqual(metrics["tn"], 1)
            self.assertEqual(metrics["fp"], 0)
            self.assertEqual(metrics["fn"], 0)
        self.assertEqual(rule_based_fan_load_policy(56.0, 25.0, 35.0, 80.0)["mode"], "thermal_protect")
        self.assertEqual(rule_based_fan_load_policy(40.0, 25.0, 20.0, 15.0)["mode"], "battery_conserve")
        self.assertFalse(rule_based_fan_load_policy(56.0, 25.0, 35.0, 80.0)["actuation_performed"])



if __name__ == "__main__":
    unittest.main()
