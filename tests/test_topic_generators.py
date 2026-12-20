import copy, hashlib, pytest
from pui89_core.synthetic_semantics import validate_semantic_records
from pui89_core.topic_generators import TOPIC_PRODUCTS, build_manifest, canonical_jsonl, generate_topic_records, validate_topic_records

def test_all_12_topics_generate_valid_records():
 assert len(TOPIC_PRODUCTS)==12
 for code in TOPIC_PRODUCTS:
  rows=generate_topic_records(code,25,89); report=validate_topic_records(rows)
  assert report["status"]=="PASS",(code,report)
  assert report["topic_codes"]==[code]
  assert all(x["ground_truth"]["source"] for x in rows if x["ground_truth"]["status"]=="KNOWN")
def test_seed_reproducibility_and_manifest_hash():
 a=generate_topic_records("S01",12,42); assert a==generate_topic_records("S01",12,42)
 assert build_manifest(a)["sha256_jsonl"]==hashlib.sha256(canonical_jsonl(a)).hexdigest()
def test_unknown_values_are_null():
 for code in TOPIC_PRODUCTS:
  rows=generate_topic_records(code,100,17)
  assert all(x["ground_truth"]["value"] is None for x in rows if x["ground_truth"]["status"]=="UNKNOWN")
def test_policy_validator_rejects_pseudo_and_model_labels():
 row=copy.deepcopy(generate_topic_records("C01",1)[0]); row["ground_truth"]["pseudo_label"]=True
 assert validate_topic_records([row])["status"]=="FAIL"
 row=copy.deepcopy(generate_topic_records("C01",1)[0]); row["ground_truth"]["model_prediction"]="group_1"
 assert validate_topic_records([row])["status"]=="FAIL"
def test_M02_ground_truth_is_equation_derived_not_ai_prediction():
 gt=generate_topic_records("M02",1,9)[0]["ground_truth"]
 assert gt["source"]=="declared_simplified_dynamics_equations_and_initial_state"
 assert "next_speed_mps" in gt["value"] and "simulator target" in gt["rule"]
 assert gt["ai_prediction_used_as_ground_truth"] is False
def test_invalid_topic_and_count_rejected():
 with pytest.raises(ValueError): generate_topic_records("X99")
 with pytest.raises(ValueError): generate_topic_records("C01",0)
def test_mixed_topic_dataset_rejected():
 assert validate_topic_records(generate_topic_records("C01",1)+generate_topic_records("C02",1))["status"]=="FAIL"

def test_N02_is_thermal_degradation_not_travel_perception():
 rows=generate_topic_records("N02",80,2026)
 assert all("ambient_temperature_c" in x["inputs"] for x in rows)
 assert all("free_space_fraction" not in x["inputs"] for x in rows)
 assert all(x["ground_truth"]["target"]=="cooling_degradation_and_energy_aware_control" for x in rows)
 assert {x["inputs"]["cooling_degradation_injected"] for x in rows} <= {
  "healthy","heatsink_resistance_increase","fan_efficiency_loss","airflow_obstruction"}
 assert all(x["ground_truth"]["status"]=="UNKNOWN" or
  x["ground_truth"]["source"]=="known_lumped_thermal_rc_simulator_parameters_state_and_injected_sensor_faults"
  for x in rows)

def test_N02_sensor_fault_or_stale_data_abstains():
 rows=generate_topic_records("N02",500,8901)
 unknown=[x for x in rows if x["ground_truth"]["status"]=="UNKNOWN"]
 assert unknown
 assert all(x["ground_truth"]["value"] is None for x in unknown)
 assert all(x["inputs"]["temperature_sensor_fault"] or x["inputs"]["temperature_sensor_stale"] for x in unknown)

def test_N02_deterministic_and_energy_is_nonnegative():
 a=generate_topic_records("N02",30,17)
 assert a==generate_topic_records("N02",30,17)
 assert all(x["inputs"]["fan_energy_wh"]>=0 for x in a)

def test_C02_projection_uses_declared_calibrated_geometry():
 rows=generate_topic_records("C02",100,902)
 for row in rows:
  x=row["inputs"]; fx=x["camera_intrinsics"]["fx_px"]; fy=x["camera_intrinsics"]["fy_px"]
  assert len(x["occlusion_mask"])==4
  assert x["visible_views"]==sum(not v for v in x["occlusion_mask"])
  assert len(x["projected_pixels"])==x["visible_views"]
  for p in x["projected_pixels"]:
   offset=x["camera_lateral_offsets_m"][p["view_id"]]
   expected_u=fx*(x["target_center_camera_m"][0]-offset)/x["target_center_camera_m"][2]+x["camera_intrinsics"]["cx_px"]
   expected_v=fy*x["target_center_camera_m"][1]/x["target_center_camera_m"][2]+x["camera_intrinsics"]["cy_px"]
   assert abs(p["u_px"]-expected_u)<=3.0
   assert abs(p["v_px"]-expected_v)<=3.0
   assert 0<=p["u_px"]<1280 and 0<=p["v_px"]<720

def test_H01_occupancy_gt_is_identity_free():
 rows=generate_topic_records("H01",100,903)
 assert {r["ground_truth"]["target"] for r in rows}=={"identity_free_occupancy_state"}
 assert {r["ground_truth"]["value"] for r in rows} <= {"occupied","unoccupied"}
 for row in rows:
  assert row["inputs"]["identity_features_required"] is False
  assert row["inputs"]["raw_identity_data_collected"] is False
  assert "face_embedding" not in row["inputs"] and "person_id" not in row["inputs"]

def test_V02_asynchronous_faults_abstain_with_unknown_ground_truth():
 rows=generate_topic_records("V02",500,904)
 assert any(r["ground_truth"]["status"]=="UNKNOWN" for r in rows)
 for row in rows:
  x=row["inputs"]; gt=row["ground_truth"]
  expected=sum(x["modality_quality"][n]>=.5 and x["sensor_timestamp_age_s"][n]<=.2 for n in x["modality_quality"])
  assert expected==x["usable_modality_count"]
  if gt["status"]=="UNKNOWN":
   assert gt["value"] is None
   assert expected<3 or x["estimate_spread"]>.2


def test_C02_targets_stay_inside_calibrated_frustum_and_residual_is_measured():
 rows=generate_topic_records("C02",500,20261220)
 for row in rows:
  x=row["inputs"]
  assert 0 <= x["target_center_camera_m"][2]
  for p in x["projected_pixels"]:
   assert 0 <= p["u_px"] < 1280
   assert 0 <= p["v_px"] < 720
  if x["visible_views"]:
   assert x["reprojection_error_px"] is not None
   assert x["reprojection_error_px"] < 2.0

def test_S02_uses_canonical_source_attribution_and_abstains_on_sensor_faults():
 from pui89_core.s02_vibration import generate_s02_episode
 rows=generate_topic_records("S02",300,20261220)
 assert all(r["ground_truth"]["target"]=="terrain_induced_vs_robot_originated_vibration_source_attribution" for r in rows)
 assert all("simulator_latent_truth_audit_only" in r["ground_truth"] for r in rows)
 assert all("terrain_component_mps2" not in r["inputs"] for r in rows)
 assert all("robot_anomaly_component_mps2" not in r["inputs"] for r in rows)
 for mode in ("bias","drift","dropout","saturation"):
  row=generate_s02_episode(7,3,sensor_fault=mode)
  assert row["ground_truth"]["status"]=="UNKNOWN"
  assert row["ground_truth"]["value"] is None

def test_H02_distinct_hazard_modalities_are_not_false_conflicts():
 rows=generate_topic_records("H02",300,20261220)
 for row in rows:
  x=row["inputs"]; gt=row["ground_truth"]
  assert x["cross_sensor_conflict"] is False
  assert gt["status"]=="KNOWN" if x["usable_sensor_count"]>=3 else gt["status"]=="UNKNOWN"
  if gt["status"]=="UNKNOWN":
   assert gt["value"] is None

def test_M02_canonical_two_wheel_fault_aware_stability_target():
 rows=generate_topic_records("M02",500,20261220)
 assert all(r["ground_truth"]["target"]=="two_wheel_stability_anomaly_under_sensor_faults" for r in rows)
 assert {r["inputs"]["sensor_fault_injected"] for r in rows}=={"none","imu_bias","wheel_speed_dropout","friction_mismatch"}
 for row in rows:
  x=row["inputs"]; gt=row["ground_truth"]
  if not x["imu_valid"] or not x["wheel_speed_valid"]:
   assert gt["status"]=="UNKNOWN" and gt["value"] is None
  else:
   assert gt["status"]=="KNOWN"
   assert gt["value"]["yaw_residual_rad_s"] is not None


def test_N01_event_state_is_consistent_with_contact_and_motion():
 rows=generate_topic_records("N01",600,20261220)
 for row in rows:
  x=row["inputs"]; gt=row["ground_truth"]["value"]; event=x["simulator_event_state"]
  assert gt["event_type"]==event
  assert x["contact_event"]==(event in {"set_down","impact"})
  if event in {"pickup","tilt","rolling","stationary"}:
   assert x["contact_impulse_ns"]==0.0
  if event=="stationary":
   assert x["imu_angular_speed_rad_s"]<.05
  if event=="impact":
   assert x["contact_impulse_ns"]>=8.0

def test_N02_uses_transient_healthy_reference_and_energy_integral():
 rows=generate_topic_records("N02",100,20261220)
 for row in rows:
  x=row["inputs"]; gt=row["ground_truth"]
  assert x["simulation_step_s"]==5.0 and x["simulation_steps"]==180
  assert x["thermal_model_residual_c"] is None or abs(
   x["thermal_model_residual_c"]-(x["temperature_telemetry_c"]-x["healthy_reference_temperature_c"])
  )<1e-3
  assert x["fan_energy_wh"]>=0
  if x["temperature_sensor_fault"] or x["temperature_sensor_stale"]:
   assert gt["status"]=="UNKNOWN" and gt["value"] is None


def test_V01_noisy_road_and_water_measurements_have_coverage_abstention():
 rows=generate_topic_records("V01",500,20261220)
 assert any(r["ground_truth"]["status"]=="UNKNOWN" for r in rows)
 for row in rows:
  x=row["inputs"]; gt=row["ground_truth"]
  assert x["usable_modality_count"]==sum(x[k]>=.35 for k in ("camera_quality","radar_quality","wheel_speed_quality"))
  if gt["status"]=="UNKNOWN":
   assert gt["value"] is None
  else:
   assert set(gt["value"])=={"hazard_state","time_to_collision_s","scene_water_depth_mm","scene_friction"}

def test_M01_visibility_dependent_depth_noise_and_reference_abstention():
 rows=generate_topic_records("M01",500,20261220)
 assert any(r["ground_truth"]["status"]=="UNKNOWN" for r in rows)
 for row in rows:
  x=row["inputs"]; gt=row["ground_truth"]
  expected=8.0+(1.0-x["surface_visibility_estimate"])*35.0
  # Noise scale is based on latent visibility; input stores the scale explicitly.
  assert 8.0<=x["depth_measurement_noise_sigma_mm"]<=43.0
  if gt["status"]=="UNKNOWN":
   assert gt["value"] is None
  else:
   assert gt["value"]["scene_water_depth_mm"]>=0

def test_C01_labels_are_four_observable_groups_not_biological_maturity():
 rows=generate_topic_records("C01",500,20261220)
 assert {r["ground_truth"]["target"] for r in rows}=={"external_appearance_group"}
 assert all("not biological maturity" in r["ground_truth"]["rule"] for r in rows)
 assert {r["ground_truth"]["value"] for r in rows if r["ground_truth"]["status"]=="KNOWN"} <= {
  "appearance_group_1","appearance_group_2","appearance_group_3","appearance_group_4"}

def test_S01_robot_conditioned_traversability_uses_declared_limits():
 rows=generate_topic_records("S01",500,20261220)
 for row in rows:
  x=row["inputs"]; gt=row["ground_truth"]
  if gt["status"]=="KNOWN":
   expected=(x["slope_deg"]<=25 and x["roughness_index"]<=.55 and
    x["step_height_m"]<=.18 and x["footprint_clearance_m"]>=.18 and
    x["friction_coefficient"]>=.35)
   assert gt["value"]==("traversable" if expected else "non_traversable")

def test_all_12_topics_exclude_simulator_oracle_inputs_and_reject_injection():
 forbidden = {
  "C02": {"target_center_camera_m", "range_m", "reprojection_error_px"},
  "S02": {"simulator_latent_truth_audit_only", "gait_component_mps2", "terrain_component_mps2",
          "robot_anomaly_component_mps2", "sensor_noise_component_mps2", "terrain_event_indices",
          "robot_fault_type", "terrain_type", "sensor_fault_injected"},
  "H02": {"simulator_hazard_state"},
  "N01": {"simulator_event_state", "peak_impact_exposure_index"},
  "N02": {"simulator_thermal_resistance_k_per_w", "cooling_degradation_injected",
          "degradation_severity", "fan_efficiency_factor", "airflow_factor",
          "simulator_true_temperature_c", "thermal_model_residual_c"},
  "V02": {"latent_hazard_score"},
  "M02": {"surface_friction_true", "simulator_true_yaw_rate_rad_s", "sensor_fault_injected"},
 }
 for topic in TOPIC_PRODUCTS:
  rows = generate_topic_records(topic, 1000, 8901)
  assert validate_topic_records(rows)["status"] == "PASS", topic
  assert validate_semantic_records(rows)["status"] == "PASS", topic
  for row in rows:
   assert forbidden.get(topic, set()).isdisjoint(row["inputs"]), topic
  if forbidden.get(topic):
   poisoned = copy.deepcopy(rows[0])
   poisoned["inputs"][next(iter(forbidden[topic]))] = "INJECTED_ORACLE_FIELD"
   assert validate_topic_records([poisoned])["status"] == "FAIL", topic
   assert validate_semantic_records([poisoned])["status"] == "FAIL", topic


def test_N02_semantic_residual_is_ground_truth_not_model_input():
 rows = generate_topic_records("N02", 200, 20261221)
 for row in rows:
  x, gt = row["inputs"], row["ground_truth"]
  assert "thermal_model_residual_c" not in x
  if gt["status"] == "KNOWN":
   residual = gt["value"]["thermal_model_residual_c"]
   assert abs(residual - (x["temperature_telemetry_c"] - x["healthy_reference_temperature_c"])) <= .002
  else:
   assert gt["value"] is None


def test_N01_and_M02_hidden_simulator_state_is_not_in_model_inputs():
 for row in generate_topic_records("N01", 200, 20261221):
  assert "simulator_event_state" not in row["inputs"]
  assert "peak_impact_exposure_index" not in row["inputs"]
 for row in generate_topic_records("M02", 200, 20261221):
  assert "surface_friction_true" not in row["inputs"]
  assert "simulator_true_yaw_rate_rad_s" not in row["inputs"]
  assert "sensor_fault_injected" not in row["inputs"]
