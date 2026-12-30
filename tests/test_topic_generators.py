import copy
import hashlib
import pytest

from pui89_core.synthetic_semantics import validate_semantic_records
from pui89_core.topic_generators import (
    TOPIC_PRODUCTS, build_manifest, canonical_jsonl, generate_topic_records,
    validate_topic_records,
)


def _rows(topic, count=120, seed=89):
    return generate_topic_records(topic, count, seed)


def test_registry_and_all_topics_generate_valid_synthetic_records():
    assert len(TOPIC_PRODUCTS) == 12
    assert len(set(TOPIC_PRODUCTS.values())) == 6
    for topic in TOPIC_PRODUCTS:
        rows = _rows(topic, 120, 89)
        structural = validate_topic_records(rows)
        semantic = validate_semantic_records(rows)
        assert structural["status"] == "PASS", (topic, structural)
        assert semantic["status"] == "PASS", (topic, semantic)
        assert structural["topic_codes"] == [topic]
        for row in rows:
            gt = row["ground_truth"]
            assert row["data_class"] == "SYNTHETIC"
            assert gt["human_annotation"] is False
            assert gt["manual_label_correction"] is False
            assert gt["pseudo_label"] is False
            assert gt["ai_prediction_used_as_ground_truth"] is False
            if gt["status"] == "UNKNOWN":
                assert gt["value"] is None
            else:
                assert gt["source"]


def test_seed_reproducibility_and_manifest_hash():
    rows = _rows("S01", 120, 42)
    assert rows == _rows("S01", 120, 42)
    manifest = build_manifest(rows)
    assert manifest["sha256_jsonl"] == hashlib.sha256(canonical_jsonl(rows)).hexdigest()


def test_unknown_values_are_null_and_mixed_topic_data_is_rejected():
    for topic in TOPIC_PRODUCTS:
        rows = _rows(topic, 200, 17)
        assert all(r["ground_truth"]["value"] is None
                   for r in rows if r["ground_truth"]["status"] == "UNKNOWN")
    mixed = _rows("C01", 1) + _rows("C02", 1)
    assert validate_topic_records(mixed)["status"] == "FAIL"



def test_duplicate_scene_id_is_rejected_to_prevent_group_identity_collisions():
    rows = _rows("V01", 2, 1234)
    rows[1]["scene_id"] = rows[0]["scene_id"]
    result = validate_topic_records(rows)
    assert result["status"] == "FAIL"
    assert any("duplicate_scene_id" in error for error in result["errors"])


def test_policy_validator_rejects_pseudo_and_model_labels():
    row = copy.deepcopy(_rows("C01", 1)[0])
    row["ground_truth"]["pseudo_label"] = True
    assert validate_topic_records([row])["status"] == "FAIL"
    row = copy.deepcopy(_rows("C01", 1)[0])
    row["ground_truth"]["model_prediction"] = "appearance_group_1"
    assert validate_topic_records([row])["status"] == "FAIL"


def test_invalid_topic_and_count_are_rejected():
    with pytest.raises(ValueError):
        generate_topic_records("X99")
    with pytest.raises(ValueError):
        generate_topic_records("C01", 0)


def test_C01_is_observable_appearance_group_not_biological_maturity():
    rows = _rows("C01", 500, 20261220)
    assert {r["ground_truth"]["target"] for r in rows} == {"external_appearance_group"}
    assert all("not biological maturity" in r["ground_truth"]["rule"] for r in rows)
    assert {r["ground_truth"]["value"] for r in rows if r["ground_truth"]["status"] == "KNOWN"} <= {
        "appearance_group_1", "appearance_group_2", "appearance_group_3", "appearance_group_4"
    }
    for row in rows:
        assert "appearance_score" not in row["inputs"]
        assert "appearance_score" in row["ground_truth"]["simulator_latent_truth_audit_only"]
        assert {"visible_hue_deg", "saturation", "brightness",
                "surface_texture_index"}.issubset(row["inputs"])


def test_C02_uses_multiview_observations_with_positive_and_negative_localizability():
    rows = _rows("C02", 1000, 20261220)
    labels = set()
    for row in rows:
        x, gt = row["inputs"], row["ground_truth"]
        assert not {"target_center_camera_m", "range_m", "reprojection_error_px",
                    "occlusion_mask", "target_geometry_known"}.intersection(x)
        assert len(x["projected_pixels"]) == x["visible_views"]
        assert "camera_intrinsics" in x and "camera_lateral_offsets_m" in x
        for pixel in x["projected_pixels"]:
            assert 0 <= pixel["u_px"] < 1280
            assert 0 <= pixel["v_px"] < 720
        value = gt["value"]
        labels.add(value["localization_valid"])
        assert gt["status"] == "KNOWN"
        assert value["center_camera_m"][2] > 0
        if value["localization_valid"]:
            assert x["visible_views"] >= 2
            assert value["reprojection_error_px"] <= 1.0
    assert labels == {True, False}


def test_S02_canonical_vibration_source_attribution_and_fault_abstention():
    from pui89_core.s02_vibration import generate_s02_episode
    rows = _rows("S02", 300, 20261220)
    assert all(r["ground_truth"]["target"] ==
               "terrain_induced_vs_robot_originated_vibration_source_attribution" for r in rows)
    assert all("simulator_latent_truth_audit_only" in r["ground_truth"] for r in rows)
    assert all("simulator_latent_truth_audit_only" not in r["inputs"] for r in rows)
    assert validate_semantic_records(rows)["status"] == "PASS"
    for mode in ("bias", "drift", "dropout", "saturation"):
        row = generate_s02_episode(7, 3, sensor_fault=mode)
        assert row["ground_truth"]["status"] == "UNKNOWN"
        assert row["ground_truth"]["value"] is None


def test_H01_identity_free_occupancy_inputs():
    for row in _rows("H01", 100, 903):
        assert row["ground_truth"]["value"] in {"occupied", "unoccupied"}
        assert row["inputs"]["identity_features_required"] is False
        assert row["inputs"]["raw_identity_data_collected"] is False
        assert "face_embedding" not in row["inputs"] and "person_id" not in row["inputs"]


def test_H02_latent_hazard_truth_is_independent_of_noisy_sensor_readings():
    rows = _rows("H02", 1000, 20261220)
    labels = set()
    for row in rows:
        x, gt = row["inputs"], row["ground_truth"]
        assert "observed_hazard_flags" not in x
        assert "cross_sensor_conflict" not in x
        assert set(x["sensor_readings"]) == {
            "water_level_mm", "smoke_ppm", "temperature_c",
            "electrical_current_a", "humidity_pct"
        }
        assert gt["status"] == ("KNOWN" if x["usable_sensor_count"] >= 3 else "UNKNOWN")
        if gt["status"] == "UNKNOWN":
            assert gt["value"] is None
        else:
            labels.add(gt["value"])
            latent = gt["simulator_latent_truth_audit_only"]
            hazard = (latent["water_leak"] or latent["smoke_level"] > .25
                      or latent["temperature_c"] > 55
                      or latent["electrical_current_a"] > 18
                      or latent["humidity_pct"] > 85)
            assert gt["value"] == ("hazard_supported" if hazard else "no_hazard_supported")
    assert labels == {"hazard_supported", "no_hazard_supported"}


def test_N01_event_state_is_ground_truth_not_a_model_input():
    for row in _rows("N01", 600, 20261220):
        x, gt = row["inputs"], row["ground_truth"]["value"]
        event = gt["event_type"]
        assert "simulator_event_state" not in x
        assert "peak_impact_exposure_index" not in x
        assert x["contact_event"] == (event in {"set_down", "impact"})
        if event in {"pickup", "tilt", "rolling", "stationary"}:
            assert x["contact_impulse_ns"] == 0.0
        if event == "stationary":
            assert x["imu_angular_speed_rad_s"] < .05
        if event == "impact":
            assert x["contact_impulse_ns"] >= 8.0


def test_N02_residual_features_are_observable_and_sensor_faults_abstain():
    rows = _rows("N02", 1000, 8901)
    assert all(r["ground_truth"]["target"] == "cooling_degradation_and_energy_aware_control" for r in rows)
    assert all("cooling_degradation_injected" not in r["inputs"] for r in rows)
    assert all("thermal_model_residual_c" not in r["inputs"] for r in rows)
    assert all(r["inputs"]["fan_energy_wh"] >= 0 for r in rows)
    unknown = [r for r in rows if r["ground_truth"]["status"] == "UNKNOWN"]
    assert unknown
    for row in rows:
        x, gt = row["inputs"], row["ground_truth"]
        assert x["residual_model_revision"] == "nominal_two_node_rc_healthy_reference_v1"
        assert "thermal_model_core_residual_c" not in (gt.get("value") or {})
        assert "thermal_model_heatsink_residual_c" not in (gt.get("value") or {})
        if gt["status"] == "UNKNOWN":
            assert gt["value"] is None
            assert x["temperature_sensor_fault"] or x["temperature_sensor_stale"]
            assert x["thermal_model_core_residual_c"] is None
            assert x["thermal_model_heatsink_residual_c"] is None
        else:
            assert isinstance(x["thermal_model_core_residual_c"], float)
            assert isinstance(x["thermal_model_heatsink_residual_c"], float)
            assert abs(x["thermal_model_core_residual_c"]) < 100.0
            assert abs(x["thermal_model_heatsink_residual_c"]) < 100.0


def test_V02_asynchronous_faults_abstain_with_unknown_ground_truth():
    rows = _rows("V02", 1200, 904)
    known_rate = sum(r["ground_truth"]["status"] == "KNOWN" for r in rows) / len(rows)
    assert known_rate >= 0.30, known_rate
    assert known_rate < 1.0
    for row in rows:
        x, gt = row["inputs"], row["ground_truth"]
        expected = sum(x["modality_quality"][n] >= .5 and
                       x["sensor_timestamp_age_s"][n] <= .2
                       for n in x["modality_quality"])
        assert expected == x["usable_modality_count"]
        assert "latent_hazard_score" not in x
        if gt["status"] == "UNKNOWN":
            assert gt["value"] is None
            assert expected < 3 or x["estimate_spread"] > .2


def test_M01_visibility_dependent_depth_noise_and_reference_abstention():
    rows = _rows("M01", 500, 20261220)
    assert any(r["ground_truth"]["status"] == "UNKNOWN" for r in rows)
    for row in rows:
        x, gt = row["inputs"], row["ground_truth"]
        assert 8.0 <= x["depth_measurement_noise_sigma_mm"] <= 43.0
        if gt["status"] == "UNKNOWN":
            assert gt["value"] is None
        else:
            assert gt["value"]["scene_water_depth_mm"] >= 0


def test_M02_fault_aware_two_wheel_stability_has_no_simulator_oracle_inputs():
    rows = _rows("M02", 1000, 20261220)
    assert all(r["ground_truth"]["target"] ==
               "two_wheel_stability_anomaly_under_sensor_faults" for r in rows)
    for row in rows:
        x, gt = row["inputs"], row["ground_truth"]
        assert "surface_friction_true" not in x
        assert "simulator_true_yaw_rate_rad_s" not in x
        assert "sensor_fault_injected" not in x
        assert "reference_yaw_rate_rad_s" not in x
        assert "yaw_residual_rad_s" not in x
        assert "yaw_residual_rad_s" not in (gt.get("value") or {})
        assert "timestamped_imu_roll_rad" in x
        assert "timestamped_imu_roll_rate_rad_s" in x
        assert "front_wheel_sample_timestamp_s" in x
        assert "rear_wheel_sample_timestamp_s" in x
        if not x["wheel_speed_valid"]:
            assert gt["status"] == "UNKNOWN" and gt["value"] is None
        else:
            assert gt["status"] == "KNOWN"
            assert gt["value"]["stability_state"] in {"stable", "unstable"}
            assert gt["value"]["fault_injected"] in {
                "none", "imu_bias", "friction_mismatch"
            }


def test_S01_robot_conditioned_traversability_uses_latent_truth_not_input_oracle():
    for row in _rows("S01", 500, 20261220):
        x, gt = row["inputs"], row["ground_truth"]
        latent = gt["simulator_latent_truth_audit_only"]
        assert not {"slope_true_deg", "roughness_true_index", "step_height_true_m",
                    "footprint_clearance_true_m", "surface_friction_true"}.intersection(x)
        assert {"slope_estimate_deg", "roughness_estimate_index", "step_height_estimate_m",
                "footprint_clearance_estimate_m", "friction_estimate"}.issubset(x)
        expected = (latent["slope_true_deg"] <= 25 and
                    latent["roughness_true_index"] <= .55 and
                    latent["step_height_true_m"] <= .18 and
                    latent["footprint_clearance_true_m"] >= .18 and
                    latent["surface_friction_true"] >= .35)
        if gt["status"] == "KNOWN":
            assert gt["value"] == ("traversable" if expected else "non_traversable")
        else:
            assert gt["value"] is None


def test_all_12_topics_exclude_simulator_oracle_inputs_and_reject_injection():
    forbidden = {
        "C01": {"appearance_score", "appearance_group"},
        "S01": {"slope_true_deg", "roughness_true_index", "step_height_true_m",
                "footprint_clearance_true_m", "surface_friction_true"},
        "C02": {"target_center_camera_m", "range_m", "reprojection_error_px"},
        "S02": {"simulator_latent_truth_audit_only", "gait_component_mps2",
                "terrain_component_mps2", "robot_anomaly_component_mps2",
                "sensor_noise_component_mps2", "terrain_event_indices",
                "robot_fault_type", "terrain_type", "sensor_fault_injected"},
        "H02": {"simulator_hazard_state"},
        "N01": {"simulator_event_state", "peak_impact_exposure_index"},
        "N02": {"simulator_thermal_resistance_k_per_w", "cooling_degradation_injected",
                "degradation_severity", "fan_efficiency_factor", "airflow_factor",
                "simulator_true_temperature_c", "thermal_model_residual_c"},
        "V02": {"latent_hazard_score"},
        "M02": {"surface_friction_true", "simulator_true_yaw_rate_rad_s",
                "sensor_fault_injected"},
    }
    for topic in TOPIC_PRODUCTS:
        rows = _rows(topic, 1000, 8901)
        assert validate_topic_records(rows)["status"] == "PASS", topic
        assert validate_semantic_records(rows)["status"] == "PASS", topic
        for row in rows:
            assert forbidden.get(topic, set()).isdisjoint(row["inputs"]), topic
        if forbidden.get(topic):
            poisoned = copy.deepcopy(rows[0])
            poisoned["inputs"][next(iter(forbidden[topic]))] = "INJECTED_ORACLE_FIELD"
            assert validate_topic_records([poisoned])["status"] == "FAIL", topic
            assert validate_semantic_records([poisoned])["status"] == "FAIL", topic


def test_independent_scenes_receive_unique_scene_ids():
    rows = _rows("V01", 25, 1234)
    scene_ids = [row["scene_id"] for row in rows]
    assert len(scene_ids) == len(set(scene_ids)) == len(rows)
    assert all(row["scene_id"].endswith(f"{i:06d}") for i, row in enumerate(rows))
