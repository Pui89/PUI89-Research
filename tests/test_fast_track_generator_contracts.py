"""Standard-library contract tests for the current fast-track synthetic generators."""
import hashlib
import json
import unittest
import statistics

from pui89_core.synthetic_semantics import validate_semantic_records
from pui89_core.c02_geometry import evaluate_c02_geometry, triangulate_multiview
from research_tools.generate_audit_12topic_dataset import build_topic_artifacts
from pui89_core.topic_generators import (
    TOPIC_PRODUCTS, build_manifest, canonical_jsonl,
    generate_topic_records, validate_topic_records,
)


class FastTrackGeneratorContracts(unittest.TestCase):
    def test_all_12_topics_pass_structural_and_semantic_contracts(self):
        for topic in TOPIC_PRODUCTS:
            with self.subTest(topic=topic):
                rows = generate_topic_records(topic, 120, 20261230)
                self.assertEqual(validate_topic_records(rows)["status"], "PASS")
                self.assertEqual(validate_semantic_records(rows)["status"], "PASS")
                self.assertTrue(all(r["data_class"] == "SYNTHETIC" for r in rows))
                self.assertTrue(all(
                    r["ground_truth"]["value"] is None
                    for r in rows if r["ground_truth"]["status"] == "UNKNOWN"
                ))
                manifest = build_manifest(rows)
                self.assertEqual(
                    manifest["sha256_jsonl"],
                    hashlib.sha256(canonical_jsonl(rows)).hexdigest(),
                )
                artifact_payload, artifact = build_topic_artifacts(topic, 120, 20261230)
                self.assertEqual(artifact["record_count"], 120)
                self.assertEqual(
                    set(artifact["split_record_counts"]),
                    {"train", "validation", "test"},
                )
                artifact_rows = [
                    json.loads(line) for line in artifact_payload.decode("utf-8").splitlines()
                ]
                group_assignments = {}
                for artifact_row in artifact_rows:
                    group_assignments.setdefault(
                        artifact_row["sequence_id"], set()
                    ).add(artifact_row["split"])
                self.assertTrue(all(len(splits) == 1 for splits in group_assignments.values()))

    def test_c01_observations_do_not_expose_appearance_oracle(self):
        rows = generate_topic_records("C01", 500, 20261230)
        for row in rows:
            self.assertNotIn("appearance_score", row["inputs"])
            self.assertIn(
                "appearance_score",
                row["ground_truth"]["simulator_latent_truth_audit_only"],
            )

    def test_s01_observations_do_not_expose_exact_terrain_truth(self):
        rows = generate_topic_records("S01", 500, 20261230)
        forbidden = {
            "slope_true_deg", "roughness_true_index", "step_height_true_m",
            "footprint_clearance_true_m", "surface_friction_true",
        }
        for row in rows:
            self.assertTrue(forbidden.isdisjoint(row["inputs"]))
            self.assertTrue(
                forbidden.issubset(row["ground_truth"]["simulator_latent_truth_audit_only"])
            )

    def test_h01_has_overlapping_sensor_ranges_and_no_occupancy_oracle(self):
        rows=generate_topic_records("H01",6000,20261231)
        by_class={"occupied":[],"unoccupied":[]}
        for row in rows:
            x,gt=row["inputs"],row["ground_truth"]
            for key in ("pet_motion_confounder","moving_curtain_confounder","heater_confounder",
                        "motionless_occupant_case","thermal_occlusion_case"):
                self.assertNotIn(key,x)
            if gt["status"]=="KNOWN":
                by_class[gt["value"]].append(x)
            audit=gt["simulator_latent_truth_audit_only"]
            for key in ("pet_motion","moving_curtain","heater_active","motionless_occupant","thermal_occlusion"):
                self.assertIsInstance(audit[key],bool)
        for key in ("motion_energy_index","thermal_presence_index"):
            occ=[x[key] for x in by_class["occupied"] if x[key] is not None]
            unocc=[x[key] for x in by_class["unoccupied"] if x[key] is not None]
            self.assertLess(max(min(occ),min(unocc)),min(max(occ),max(unocc)))
        self.assertTrue(any(r["ground_truth"]["simulator_latent_truth_audit_only"]["pet_motion"]
                            for r in rows if r["ground_truth"]["value"]=="unoccupied"))
        self.assertTrue(any(r["ground_truth"]["simulator_latent_truth_audit_only"]["heater_active"]
                            for r in rows if r["ground_truth"]["value"]=="unoccupied"))

    def test_h01_emits_repeated_episode_and_site_device_groups(self):
        rows = generate_topic_records("H01", 1200, 20261231)
        episodes = {}
        site_device = {}
        for row in rows:
            self.assertNotIn("episode_id", row["inputs"])
            self.assertNotIn("site_device_group_id", row["inputs"])
            episode = row["episode_id"]
            group = row["site_device_group_id"]
            episodes.setdefault(episode, []).append(row)
            site_device.setdefault(group, []).append(row)
        self.assertEqual(len(episodes), 240)
        self.assertTrue(all(len(group_rows) == 5 for group_rows in episodes.values()))
        self.assertEqual(len(site_device), 48)
        self.assertTrue(all(len(group_rows) == 25 for group_rows in site_device.values()))
        for group_rows in site_device.values():
            audit = [r["ground_truth"]["simulator_latent_truth_audit_only"] for r in group_rows]
            self.assertEqual(len({x["motion_sensor_bias_audit_only"] for x in audit}), 1)
            self.assertEqual(len({x["thermal_sensor_bias_audit_only"] for x in audit}), 1)
        for group_rows in episodes.values():
            audit = [r["ground_truth"]["simulator_latent_truth_audit_only"] for r in group_rows]
            self.assertEqual(len({x["heater_active"] for x in audit}), 1)
            self.assertEqual(len({x["motion_sensor_bias_audit_only"] for x in audit}), 1)
            self.assertEqual(len({x["thermal_sensor_bias_audit_only"] for x in audit}), 1)

    def test_n02_has_distinct_observable_thermal_channels_and_no_reference_oracle(self):
        rows=generate_topic_records("N02",1200,20261230)
        allowed={"healthy","heatsink_resistance_increase","fan_efficiency_loss","airflow_obstruction"}
        observed={label:0 for label in allowed}
        for row in rows:
            x,gt=row["inputs"],row["ground_truth"]
            for forbidden in ("healthy_reference_temperature_c","thermal_model_residual_c","healthy_thermal_resistance_k_per_w"):
                self.assertNotIn(forbidden,x)
            if gt["status"]=="KNOWN":
                label=gt["value"]["degradation_state"]; self.assertIn(label,allowed); observed[label]+=1
                for key in ("core_temperature_telemetry_c","heatsink_temperature_telemetry_c",
                            "thermal_model_core_residual_c","thermal_model_heatsink_residual_c",
                            "fan_rpm","fan_current_a","airflow_proxy"):
                    self.assertIsInstance(x[key],float)
                self.assertEqual(x["residual_model_revision"],
                                 "nominal_two_node_rc_healthy_reference_v1")
            else: self.assertIsNone(gt["value"])
        self.assertTrue(all(observed.values()))
        # Deterministic class-conditional response checks for each injected fault.
        known=[row for row in rows if row["ground_truth"]["status"]=="KNOWN"]
        groups={label:[row["inputs"] for row in known if row["ground_truth"]["value"]["degradation_state"]==label] for label in allowed}
        median=lambda values: statistics.median(values)
        gradient=lambda xs: median([x["core_temperature_telemetry_c"]-x["heatsink_temperature_telemetry_c"] for x in xs])
        self.assertGreater(gradient(groups["heatsink_resistance_increase"]),gradient(groups["healthy"]))
        self.assertLess(median([x["fan_rpm"] for x in groups["fan_efficiency_loss"]]),median([x["fan_rpm"] for x in groups["healthy"]]))
        self.assertLess(median([x["airflow_proxy"] for x in groups["airflow_obstruction"]]),median([x["airflow_proxy"] for x in groups["healthy"]]))
        for row in rows:
            self.assertNotIn("fan_energy_wh",row["ground_truth"].get("value") or {})
            self.assertNotIn("thermal_limit_exceeded",row["ground_truth"].get("value") or {})

    def test_h01_artifact_pipeline_uses_site_device_group_split_key(self):
        payload, artifact = build_topic_artifacts("H01", 1200, 8901)
        rows = [json.loads(line) for line in payload.decode("utf-8").splitlines()]
        self.assertEqual(artifact["split_policy"], "site_device_episode_group_hash_70_15_15_v2")
        self.assertEqual(set(artifact["split_record_counts"]), {"train", "validation", "test"})
        assignments = {}
        for row in rows:
            group_id = row["site_device_group_id"]
            assignments.setdefault(group_id, set()).add(row["split"])
            self.assertEqual(row["sequence_id"], group_id)
        self.assertTrue(all(len(splits) == 1 for splits in assignments.values()))
        self.assertEqual(len(assignments), 48)

    def test_m02_dynamic_stability_labels_have_both_classes(self):
        rows=generate_topic_records("M02",1200,20261230)
        counts={"stable":0,"unstable":0}
        for row in rows:
            x,gt=row["inputs"],row["ground_truth"]
            self.assertNotIn("reference_yaw_rate_rad_s",x)
            self.assertNotIn("yaw_residual_rad_s",x)
            self.assertNotIn("sensor_quality",x)
            self.assertNotIn("left_wheel_speed_mps",x)
            self.assertNotIn("right_wheel_speed_mps",x)
            self.assertIn("simulator_latent_truth_audit_only",gt)
            self.assertIn("imu_sample_timestamp_s",x)
            self.assertIn("front_wheel_sample_timestamp_s",x)
            self.assertIn("rear_wheel_sample_timestamp_s",x)
            if gt["status"]=="KNOWN":
                for key in ("imu_roll_abs_peak_rad","imu_roll_rate_abs_peak_rad_s",
                            "imu_yaw_rate_abs_peak_rad_s","imu_roll_rms_rad","imu_roll_rate_rms_rad_s"):
                    self.assertIsInstance(x[key],float)
                    self.assertGreaterEqual(x[key],0.0)
                counts[gt["value"]["stability_state"]]+=1
                self.assertIn(gt["value"]["fault_injected"],{"none","imu_bias","friction_mismatch"})
            else:
                self.assertIsNone(gt["value"])
        self.assertGreater(counts["stable"],120)
        self.assertGreater(counts["unstable"],120)
        # Operating speed and steering ranges must overlap across control modes;
        # scenario identity must not be trivially encoded in these inputs.
        self.assertTrue(all(2.0 <= row["inputs"]["vehicle_speed_mps"] <= 5.0 for row in rows))
        self.assertTrue(all(abs(row["inputs"]["steering_angle_rad"]) <= .0051 for row in rows))

    def test_m02_orthogonal_negative_controls_are_grouped_and_repeatable(self):
        rows = generate_topic_records("M02", 1200, 20261231)
        self.assertEqual(validate_topic_records(rows)["status"], "PASS")
        self.assertEqual(validate_semantic_records(rows)["status"], "PASS")
        expected = {"nominal_stable", "road_disturbance_only", "instability", "sensor_only_fault", "sensor_dropout"}
        counts = {mode: 0 for mode in expected}
        groups = {}
        for row in rows:
            audit = row["ground_truth"]["simulator_latent_truth_audit_only"]
            mode = audit["scenario_mode"]
            counts[mode] += 1
            groups.setdefault(row["dynamics_group_id"], set()).add(mode)
            value = row["ground_truth"].get("value") or {}
            if mode == "road_disturbance_only":
                self.assertEqual(value.get("stability_state"), "stable")
                self.assertEqual(value.get("fault_injected"), "none")
                self.assertTrue(audit["road_disturbance_only"])
            elif mode == "sensor_only_fault":
                self.assertEqual(value.get("stability_state"), "stable")
                self.assertEqual(value.get("fault_injected"), "imu_bias")
            elif mode == "instability":
                self.assertEqual(value.get("stability_state"), "unstable")
            elif mode == "sensor_dropout":
                self.assertEqual(row["ground_truth"]["status"], "UNKNOWN")
                self.assertIsNone(row["ground_truth"]["value"])
        self.assertEqual(set(counts.values()), {240})
        self.assertEqual(len(groups), 240)
        self.assertTrue(all(modes == expected for modes in groups.values()))

    def test_v02_has_usable_known_label_coverage_and_still_abstains(self):
        rows = generate_topic_records("V02", 1200, 20261230)
        known_rate = sum(r["ground_truth"]["status"] == "KNOWN" for r in rows) / len(rows)
        self.assertGreaterEqual(known_rate, 0.30)
        self.assertLess(known_rate, 1.0)
        for row in rows:
            x, gt = row["inputs"], row["ground_truth"]
            usable = sum(
                x["modality_quality"][name] >= 0.5
                and x["sensor_timestamp_age_s"][name] <= 0.2
                for name in x["modality_quality"]
            )
            self.assertEqual(usable, x["usable_modality_count"])
            if gt["status"] == "UNKNOWN":
                self.assertIsNone(gt["value"])
                self.assertTrue(usable < 3 or x["estimate_spread"] > 0.2)

    def test_c02_and_h02_no_longer_expose_direct_target_flags(self):
        c02 = generate_topic_records("C02", 1000, 20261230)
        self.assertEqual({r["ground_truth"]["value"]["localization_valid"] for r in c02}, {True, False})
        for row in c02:
            self.assertNotIn("occlusion_mask", row["inputs"])
            self.assertNotIn("target_geometry_known", row["inputs"])
        h02 = generate_topic_records("H02", 1000, 20261230)
        for row in h02:
            self.assertNotIn("observed_hazard_flags", row["inputs"])
            self.assertNotIn("cross_sensor_conflict", row["inputs"])
            self.assertIn("simulator_latent_truth_audit_only", row["ground_truth"])

    def test_c02_multiview_triangulation_recovers_synthetic_geometry(self):
        rows = generate_topic_records("C02", 1200, 20261230)
        valid = [r for r in rows if r["ground_truth"]["value"]["localization_valid"]]
        self.assertTrue(valid)
        estimate = triangulate_multiview(valid[0]["inputs"])
        self.assertIsNotNone(estimate)
        self.assertGreater(estimate["z_m"], 0)
        metrics = evaluate_c02_geometry(rows)
        self.assertGreater(metrics["valid_3d_scenes_scored"], 0)
        self.assertIsNotNone(metrics["xyz_rmse_m"])
        self.assertIsNotNone(metrics["range_mae_m"])
        self.assertGreater(metrics["invalid_localization_scenes"], 0)


if __name__ == "__main__":
    unittest.main()
