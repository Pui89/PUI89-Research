import json
from pathlib import Path
import pytest
from pui89_core.topic_generators import TOPIC_PRODUCTS,generate_topic_records
from pui89_core.visual_scenes import WIDTH,HEIGHT,render_scene,generate_visual_dataset

def test_every_topic_renders_aligned_modalities():
 for code in TOPIC_PRODUCTS:
  rec=generate_topic_records(code,1,89)[0]
  files=render_scene(code,rec)
  assert set(files)=={"rgb.ppm","depth.pgm","semantic_mask.pgm","geometry.json"}
  assert files["rgb.ppm"].startswith(f"P6\n{WIDTH} {HEIGHT}\n255\n".encode())
  assert files["depth.pgm"].startswith(f"P5\n{WIDTH} {HEIGHT}\n65535\n".encode())
  assert files["semantic_mask.pgm"].startswith(f"P5\n{WIDTH} {HEIGHT}\n255\n".encode())
  assert len(files["rgb.ppm"])>WIDTH*HEIGHT*3
  assert len(files["depth.pgm"])>WIDTH*HEIGHT*2
  assert len(files["semantic_mask.pgm"])>WIDTH*HEIGHT
  geo=json.loads(files["geometry.json"])
  assert geo["topic_code"]==code and geo["objects"]

def test_visual_generation_writes_manifest_and_hashes(tmp_path):
 result=generate_visual_dataset("H02",2,7,tmp_path)
 manifest=json.loads(Path(result["manifest"]).read_text())
 assert result["record_count"]==2 and manifest["training_authorized"] is False
 for sample in manifest["samples"]:
  for item in sample["files"].values():
   path=Path(item["path"]); assert path.is_file() and len(path.read_bytes())==item["bytes"]
def test_visual_seed_is_deterministic(tmp_path):
 a=generate_visual_dataset("C01",1,42,tmp_path/"a")
 b=generate_visual_dataset("C01",1,42,tmp_path/"b")
 ma=json.loads(Path(a["manifest"]).read_text()); mb=json.loads(Path(b["manifest"]).read_text())
 assert ma["samples"][0]["files"]["rgb.ppm"]["sha256"]==mb["samples"][0]["files"]["rgb.ppm"]["sha256"]
def test_unknown_topic_and_count_rejected(tmp_path):
 with pytest.raises(ValueError): generate_visual_dataset("Z99",1,1,tmp_path)
 with pytest.raises(ValueError): generate_visual_dataset("C01",0,1,tmp_path)

def test_H02_is_sensor_fault_aware_multimodal_home_hazard_assessment():
 rec=generate_topic_records("H02",1,89)[0]
 assert rec["ground_truth"]["target"]=="multimodal_home_hazard_evidence_state"
 assert {"sensor_quality","sensor_fault","sensor_age_ms","observed_hazard_flags"} <= rec["inputs"].keys()
 assert rec["ground_truth"]["status"] in {"KNOWN","UNKNOWN"}
 assert rec["ground_truth"]["ai_prediction_used_as_ground_truth"] is False
 assert "human_aware_navigation" not in rec["ground_truth"]["target"]

def test_N01_is_luggage_handling_event_reconstruction_not_wheel_terrain():
 rec=generate_topic_records("N01",8,89)
 assert all(x["ground_truth"]["target"]=="luggage_handling_event_reconstruction" for x in rec)
 assert all({"contact_impulse_ns","imu_accel_xyz_mps2","sensor_timestamp_offset_s"} <= x["inputs"].keys() for x in rec)
 assert all("simulator_event_state" not in x["inputs"] for x in rec)
 assert all(x["ground_truth"]["simulator_state"]["event_type"] == x["ground_truth"]["value"]["event_type"] for x in rec)
 assert all("wheel_angular_speed_rad_s" not in x["inputs"] for x in rec)
 assert all("damage" not in str(x["ground_truth"]["value"]).lower() for x in rec)

def test_N02_is_thermal_degradation_not_travel_environment_perception():
 rec=generate_topic_records("N02",8,89)
 assert all(x["ground_truth"]["target"]=="cooling_degradation_and_energy_aware_control" for x in rec)
 assert all({"ambient_temperature_c","temperature_telemetry_c","fan_rpm","fan_energy_wh"} <= x["inputs"].keys() for x in rec)
 assert all("cooling_degradation_injected" not in x["inputs"] and "thermal_model_residual_c" not in x["inputs"] for x in rec)
 assert all(x["ground_truth"]["simulator_state"]["cooling_degradation_injected"] is (x["ground_truth"]["simulator_state"]["degradation_state"] != "healthy") for x in rec)
 assert all(x["ground_truth"]["status"] in {"KNOWN","UNKNOWN"} for x in rec)
 assert all("free_space_fraction" not in x["inputs"] for x in rec)


def test_H02_visual_scene_contains_home_hazard_evidence_not_robot_navigation():
 rec=generate_topic_records("H02",1,89)[0]
 geo=json.loads(render_scene("H02",rec)["geometry.json"])
 names={x["object_name"] for x in geo["objects"]}
 assert "home_floor" in names
 assert not any("planned_route" in x for x in names)
 assert any("sensor" in x or "hazard" in x for x in names)

def test_N01_visual_scene_represents_smart_luggage_and_contact_event():
 rec=generate_topic_records("N01",1,89)[0]
 geo=json.loads(render_scene("N01",rec)["geometry.json"])
 names={x["object_name"] for x in geo["objects"]}
 assert any(x.startswith("smart_suitcase_body_") for x in names)
 assert "inertial_sensor_module" in names
 if rec["ground_truth"]["simulator_state"]["contact_event"]:
  assert "simulated_contact_impact_marker" in names

def test_N02_visual_scene_represents_thermal_module_and_cooling():
 rec=generate_topic_records("N02",1,89)[0]
 geo=json.loads(render_scene("N02",rec)["geometry.json"])
 names={x["object_name"] for x in geo["objects"]}
 assert "mobile_edge_ai_compute_module" in names
 assert "passive_heat_sink" in names
 assert "variable_speed_cooling_fan" in names
 assert "temperature_sensor_telemetry" in names
 assert not any("dynamic_obstacle" in x or "free_space" in x for x in names)
