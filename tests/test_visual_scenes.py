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

def test_H02_is_human_aware_navigation_safe_hold_not_home_anomaly():
 rec=generate_topic_records("H02",1,89)[0]
 assert rec["ground_truth"]["target"]=="human_aware_navigation_safe_hold"
 assert "nearest_person_distance_m" in rec["inputs"]
 assert "sensor_age_ms" in rec["inputs"]
 assert rec["ground_truth"]["ai_prediction_used_as_ground_truth"] is False
