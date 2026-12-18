import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from pui89_core.nomad_geometry import (
    SCENARIOS,
    build_scenario,
    generate_dataset,
    generate_motion_dataset,
    generate_multi_object_dataset,
    simulate_multi_object_scenario,
    MULTI_OBJECT_SCENARIOS,
    simulate_motion_scenario,
    simulate_scenario,
    MOTION_SCENARIOS,
)


class TestNomadGeometry(unittest.TestCase):
    def test_all_scenarios_are_deterministic_and_synthetic(self):
        for scenario in SCENARIOS:
            with self.subTest(scenario=scenario):
                first = simulate_scenario(scenario)
                second = simulate_scenario(scenario)
                self.assertEqual(first["scenario_sha256"], second["scenario_sha256"])
                self.assertEqual(first["data_class"], "SYNTHETIC")
                policy = first["ground_truth_policy"]
                self.assertFalse(policy["human_annotation"])
                self.assertFalse(policy["pseudo_labels"])
                self.assertFalse(policy["ai_predictions_used_as_ground_truth"])
                self.assertTrue(all(
                    sector["hazard_decision"] == "UNKNOWN"
                    for sector in first["sectors"].values()
                ))

    def test_camera_shutter_and_power_cut_disable_camera_observations(self):
        for scenario in ("camera_shutter_closed", "camera_power_cut"):
            with self.subTest(scenario=scenario):
                result = simulate_scenario(scenario)
                cameras = [s for s in result["sensor_states"] if s["kind"] == "camera"]
                self.assertTrue(cameras)
                self.assertTrue(all(not s["available"] for s in cameras))
        shutter = simulate_scenario("camera_shutter_closed")
        self.assertTrue(any(
            s["available"] for s in shutter["sensor_states"] if s["kind"] == "proximity"
        ))

    def test_correlated_failure_leaves_no_eligible_sensors(self):
        result = simulate_scenario("correlated_power_failure")
        self.assertFalse(any(s["available"] for s in result["sensor_states"]))
        self.assertTrue(all(
            sector["observability"] == "NOT_OBSERVABLE"
            for sector in result["sectors"].values()
        ))

    def test_occlusion_reduces_front_coverage(self):
        baseline = simulate_scenario("healthy")
        blocked = simulate_scenario("occluded_front")
        self.assertLess(
            blocked["sectors"]["FRONT"]["coverage_fraction"],
            baseline["sectors"]["FRONT"]["coverage_fraction"],
        )

    def test_per_sensor_coverage_and_overlap_are_explicit(self):
        result = simulate_scenario("healthy")
        front = result["sectors"]["FRONT"]
        self.assertEqual(
            front["covered_sample_count"] + front["uncovered_sample_count"],
            front["sample_count"],
        )
        self.assertGreater(front["per_sensor_coverage"]["CAM_FRONT"]["coverage_fraction"], 0)
        self.assertIn("PROX_RING", front["per_sensor_coverage"])
        self.assertGreaterEqual(front["overlap_sample_count"], 0)
        self.assertEqual(
            front["contributing_sensor_ids"],
            sorted(front["per_sensor_coverage"]),
        )

    def test_camera_off_removes_camera_contribution_but_keeps_proximity_map(self):
        result = simulate_scenario("camera_shutter_closed")
        for sector in result["sectors"].values():
            self.assertNotIn("CAM_FRONT", sector["per_sensor_coverage"])
            self.assertNotIn("CAM_REAR", sector["per_sensor_coverage"])
            self.assertIn("PROX_RING", sector["per_sensor_coverage"])

    def test_geometry_ground_truth_is_separate_from_model_decision(self):
        result = simulate_scenario("healthy")
        self.assertTrue(result["sectors"]["FRONT"]["hazard_ground_truth"]["present"])
        self.assertTrue(result["sectors"]["LEFT"]["hazard_ground_truth"]["present"])
        self.assertEqual(result["sectors"]["FRONT"]["hazard_decision"], "UNKNOWN")

    def test_sector_names_follow_wearer_frame(self):
        result = simulate_scenario("healthy")
        self.assertEqual(set(result["sectors"]), {"FRONT", "LEFT", "REAR", "RIGHT"})

    def test_dataset_manifest_hash_and_record_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = generate_dataset(tmp)
            data_path = Path(tmp) / "nomad_n02_geometry.jsonl"
            manifest_path = Path(tmp) / "manifest.json"
            payload = data_path.read_bytes()
            rows = [json.loads(line) for line in payload.decode().splitlines()]
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(result["record_count"], len(SCENARIOS))
            self.assertEqual(len(rows), len(SCENARIOS))
            self.assertEqual(hashlib.sha256(payload).hexdigest(), manifest["data_sha256"])
            self.assertFalse(manifest["training_authorized"])
            self.assertFalse(manifest["physical_validation"])

    def test_scenario_hash_recomputes_from_payload_without_hash_field(self):
        result = simulate_scenario("healthy")
        expected = result.pop("scenario_sha256")
        canonical = json.dumps(
            result, sort_keys=True, separators=(",", ":"), allow_nan=False
        ).encode()
        self.assertEqual(hashlib.sha256(canonical).hexdigest(), expected)

    def test_invalid_configurations_are_rejected(self):
        invalid = (
            {"radius_m": 0},
            {"radial_steps": 0},
            {"angular_steps": 3},
            {"coverage_threshold": 0},
            {"coverage_threshold": 1.1},
        )
        for kwargs in invalid:
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    simulate_scenario("healthy", **kwargs)

    def test_motion_scenarios_are_deterministic_and_keep_detection_unknown(self):
        for scenario in MOTION_SCENARIOS:
            with self.subTest(scenario=scenario):
                first = simulate_motion_scenario(scenario)
                second = simulate_motion_scenario(scenario)
                self.assertEqual(first["scenario_sha256"], second["scenario_sha256"])
                self.assertGreater(len(first["frames"]), 1)
                self.assertTrue(all(frame["detection_decision"] == "UNKNOWN" for frame in first["frames"]))
                self.assertTrue(all(frame["object"]["geometry_ground_truth"] in
                                    ("PRESENT", "OUTSIDE_ANALYSIS_RADIUS") for frame in first["frames"]))

    def test_front_and_rear_approach_have_negative_radial_velocity(self):
        front = simulate_motion_scenario("approaching_front")
        rear = simulate_motion_scenario("approaching_from_rear")
        self.assertTrue(all(frame["object"]["approaching"] for frame in front["frames"]))
        self.assertTrue(all(frame["object"]["approaching"] for frame in rear["frames"]))
        self.assertEqual(front["frames"][0]["object"]["wearer_relative_sector"], "FRONT")
        self.assertEqual(rear["frames"][0]["object"]["wearer_relative_sector"], "REAR")

    def test_crossing_object_records_sector_transition(self):
        result = simulate_motion_scenario("crossing_front_to_left", duration_s=6.0, time_step_s=0.25)
        self.assertTrue(result["sector_transitions"])
        self.assertEqual(result["sector_transitions"][0]["from_sector"], "FRONT")
        self.assertEqual(result["sector_transitions"][0]["to_sector"], "LEFT")

    def test_motion_dataset_manifest_hash_and_record_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = generate_motion_dataset(tmp)
            path = Path(tmp) / "nomad_n02_motion_geometry.jsonl"
            manifest = json.loads((Path(tmp) / "motion_manifest.json").read_text(encoding="utf-8"))
            payload = path.read_bytes()
            self.assertEqual(result["record_count"], len(MOTION_SCENARIOS))
            self.assertEqual(hashlib.sha256(payload).hexdigest(), manifest["data_sha256"])
            self.assertFalse(manifest["training_authorized"])

    def test_invalid_motion_configuration_is_rejected(self):
        for kwargs in ({"duration_s": 0}, {"time_step_s": 0}, {"duration_s": 1, "time_step_s": 2},
                       {"radius_m": -1}):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    simulate_motion_scenario("approaching_front", **kwargs)

    def test_multi_object_scenarios_are_deterministic_and_unknown(self):
        for scenario in MULTI_OBJECT_SCENARIOS:
            with self.subTest(scenario=scenario):
                first=simulate_multi_object_scenario(scenario)
                second=simulate_multi_object_scenario(scenario)
                self.assertEqual(first["scenario_sha256"],second["scenario_sha256"])
                self.assertGreaterEqual(len(first["frames"][0]["objects"]),3)
                self.assertTrue(all(f["scene_risk_assessment"]=="UNKNOWN" for f in first["frames"]))
                self.assertTrue(all(o["risk_assessment"]=="UNKNOWN" and o["detection_decision"]=="UNKNOWN"
                                    for f in first["frames"] for o in f["objects"]))
                self.assertEqual(first["sensor_mode"], "healthy")
                self.assertEqual(set(first["sector_observability"]), {"FRONT", "LEFT", "REAR", "RIGHT"})

    def test_sector_counts_match_multi_object_assignments(self):
        for frame in simulate_multi_object_scenario()["frames"]:
            self.assertEqual(sum(frame["sector_object_counts"].values()),len(frame["objects"]))
            for sector,count in frame["sector_object_counts"].items():
                self.assertEqual(count,sum(o["wearer_relative_sector"]==sector for o in frame["objects"]))

    def test_contact_proxy_and_review_order_are_geometry_only(self):
        frame=simulate_multi_object_scenario()["frames"][0]
        self.assertEqual(len(frame["review_order_object_ids"]),len(frame["objects"]))
        self.assertEqual(len(set(frame["review_order_object_ids"])),len(frame["objects"]))
        for obj in frame["objects"]:
            proxy=obj["geometric_contact_proxy"]
            if proxy["time_to_contact_s"] is not None:
                self.assertEqual(proxy["state"],"CONTACT_PREDICTED_WITHIN_HORIZON")
            self.assertEqual(obj["risk_assessment"],"UNKNOWN")

    def test_multi_object_manifest_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            result=generate_multi_object_dataset(tmp)
            path=Path(tmp)/"nomad_n02_multi_object_geometry.jsonl"
            manifest=json.loads((Path(tmp)/"multi_object_manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(result["record_count"],len(MULTI_OBJECT_SCENARIOS))
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),manifest["data_sha256"])
            self.assertFalse(manifest["training_authorized"])


    def test_multi_object_camera_privacy_and_sensor_fault_modes(self):
        modes = {
            "healthy": ("CAM_FRONT", "CAM_REAR", "PROX_RING"),
            "camera_shutter_closed": ("PROX_RING",),
            "camera_power_cut": ("PROX_RING",),
            "proximity_sensor_failed": ("CAM_FRONT", "CAM_REAR"),
            "correlated_power_failure": (),
        }
        for mode, expected_available in modes.items():
            with self.subTest(sensor_mode=mode):
                result = simulate_multi_object_scenario(sensor_mode=mode)
                available = tuple(sorted(s["sensor_id"] for s in result["sensor_states"] if s["available"]))
                self.assertEqual(available, tuple(sorted(expected_available)))
                for frame in result["frames"]:
                    self.assertEqual(set(frame["sector_observability"]), {"FRONT", "LEFT", "REAR", "RIGHT"})
                    for obj in frame["objects"]:
                        sector = obj["wearer_relative_sector"]
                        self.assertEqual(obj["sector_observability"],
                                         frame["sector_observability"][sector]["state"])
                        self.assertEqual(obj["detection_decision"], "UNKNOWN")
                        self.assertEqual(obj["risk_assessment"], "UNKNOWN")
                if mode == "correlated_power_failure":
                    self.assertTrue(all(v["state"] == "NOT_OBSERVABLE"
                                        for v in result["sector_observability"].values()))
                if mode in ("camera_shutter_closed", "camera_power_cut"):
                    self.assertTrue(all(not sid.startswith("CAM_")
                                        for v in result["sector_observability"].values()
                                        for sid in v["contributing_sensor_ids"]))

    def test_dynamic_point_observability_tracks_position_and_sensor_faults(self):
        healthy = simulate_multi_object_scenario("mixed_multi_object", duration_s=4.0, time_step_s=0.5,
                                                 sensor_mode="healthy")
        camera_off = simulate_multi_object_scenario("mixed_multi_object", duration_s=4.0, time_step_s=0.5,
                                                    sensor_mode="camera_shutter_closed")
        for result in (healthy, camera_off):
            for frame in result["frames"]:
                for obj in frame["objects"]:
                    point = obj["point_observability"]
                    self.assertIn(point["state"], {"GEOMETRICALLY_COVERED", "NOT_GEOMETRICALLY_COVERED",
                                                   "NO_AVAILABLE_SENSOR"})
                    self.assertEqual(point["interpretation"], "GEOMETRIC_OPPORTUNITY_ONLY_NOT_DETECTION")
                    self.assertEqual(obj["detection_decision"], "UNKNOWN")
                    self.assertEqual(obj["risk_assessment"], "UNKNOWN")
        for frame in camera_off["frames"]:
            for obj in frame["objects"]:
                self.assertTrue(all(not sensor_id.startswith("CAM_")
                                    for sensor_id in obj["point_observability"]["contributing_sensor_ids"]))
        # The moving front object changes its distance; geometry is evaluated at every frame.
        front = [f["objects"][0]["point_observability"] for f in healthy["frames"]]
        self.assertEqual(len(front), len(healthy["frames"]))
        self.assertTrue(all("per_sensor_geometry" in point for point in front))
        self.assertEqual(front[0]["per_sensor_geometry"]["PROX_RING"], "OUT_OF_RANGE")
        self.assertEqual(front[-1]["per_sensor_geometry"]["PROX_RING"], "GEOMETRICALLY_COVERS_POINT")

    def test_dynamic_point_observability_reports_range_fov_and_occlusion_reasons(self):
        result = simulate_multi_object_scenario("mixed_multi_object", sensor_mode="occluded_front")
        states = [obj["point_observability"]["per_sensor_geometry"]
                  for frame in result["frames"] for obj in frame["objects"]]
        allowed = {"SENSOR_UNAVAILABLE", "OUT_OF_RANGE", "OUTSIDE_FOV", "OCCLUDED",
                   "GEOMETRICALLY_COVERS_POINT"}
        self.assertTrue(all(set(item.values()).issubset(allowed) for item in states))
        self.assertTrue(any("OCCLUDED" in item.values() for item in states))
        no_sensors = simulate_multi_object_scenario("mixed_multi_object",
                                                    sensor_mode="correlated_power_failure")
        self.assertTrue(all(obj["point_observability"]["state"] == "NO_AVAILABLE_SENSOR"
                            for frame in no_sensors["frames"] for obj in frame["objects"]))

    def test_multi_object_dataset_records_sensor_mode_in_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = generate_multi_object_dataset(tmp, sensor_mode="camera_shutter_closed")
            manifest = json.loads((Path(tmp) / "multi_object_manifest.json").read_text(encoding="utf-8"))
            rows = [json.loads(line) for line in
                    (Path(tmp) / "nomad_n02_multi_object_geometry.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(result["sensor_mode"], "camera_shutter_closed")
            self.assertEqual(manifest["sensor_mode"], "camera_shutter_closed")
            self.assertTrue(all(row["sensor_mode"] == "camera_shutter_closed" for row in rows))

    def test_invalid_multi_object_sensor_mode_is_rejected(self):
        with self.assertRaises(ValueError):
            simulate_multi_object_scenario(sensor_mode="unknown_sensor_mode")

    def test_invalid_multi_object_configuration_is_rejected(self):
        for kwargs in ({"duration_s":0},{"time_step_s":0},{"duration_s":1,"time_step_s":2},{"contact_radius_m":0}):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    simulate_multi_object_scenario("mixed_multi_object",**kwargs)

    def test_unknown_scenario_is_rejected(self):
        with self.assertRaises(ValueError):
            build_scenario("invented")


if __name__ == "__main__":
    unittest.main()
