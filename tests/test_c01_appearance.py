import json
from pathlib import Path
import pytest
from pui89_core.c01_appearance import appearance_group, appearance_score, generate_c01_dataset, render_coconut, _scene

def test_four_group_rule_and_boundary_unknown():
 assert appearance_group(.10)=="appearance_group_1"
 assert appearance_group(.37)=="appearance_group_2"
 assert appearance_group(.62)=="appearance_group_3"
 assert appearance_group(.90)=="appearance_group_4"
 assert appearance_group(.25) is None
 assert appearance_group(.50) is None
 assert appearance_group(.75) is None

def test_scene_generation_is_deterministic_and_image_aligned():
 a=_scene(8901,3); b=_scene(8901,3)
 assert a==b
 rgb,mask=render_coconut(a,8901,3)
 assert rgb.startswith(b"P6\n96 96\n255\n")
 assert mask.startswith(b"P5\n96 96\n255\n")
 assert len(rgb)>96*96*3 and len(mask)>96*96
 assert rgb.split(b"\n",3)[:3] == [b"P6", b"96 96", b"255"]
 assert mask.split(b"\n",3)[:3] == [b"P5", b"96 96", b"255"]
 assert len(rgb.split(b"\n",3)[3]) == 96*96*3
 assert len(mask.split(b"\n",3)[3]) == 96*96

def test_dataset_has_hashes_family_splits_and_zero_human_labels(tmp_path):
 result=generate_c01_dataset(80,8901,tmp_path)
 manifest=json.loads(Path(result["manifest"]).read_text())
 assert manifest["topic_code"]=="C01"
 assert Path(result["manifest"]).read_bytes().endswith(b"\n")
 assert manifest["training_authorized"] is False
 assert manifest["split_unit"]=="family_id"
 assert sum(manifest["split_counts"].values())==len({x["family_id"] for x in manifest["samples"]})
 assert all(x["ground_truth"]["human_annotation"] is False for x in manifest["samples"])
 assert all(x["ground_truth"]["pseudo_label"] is False for x in manifest["samples"])
 assert all(x["ground_truth"]["ai_prediction_used_as_ground_truth"] is False for x in manifest["samples"])
 assert all(len(v["sha256"])==64 for x in manifest["samples"] for v in x["files"].values())
 assert all(x["split"]==next(y["split"] for y in manifest["samples"] if y["family_id"]==x["family_id"]) for x in manifest["samples"])

def test_c01_unknown_only_at_ambiguous_boundaries(tmp_path):
 result=generate_c01_dataset(300,12,tmp_path)
 manifest=json.loads(Path(result["manifest"]).read_text())
 for row in manifest["samples"]:
  score=row["scene_parameters"]["appearance_score"]
  status=row["ground_truth"]["status"]
  if min(abs(score-t) for t in (.25,.50,.75))<.012:
   assert status=="UNKNOWN" and row["ground_truth"]["value"] is None
  else:
   assert status=="KNOWN" and row["ground_truth"]["value"] is not None

def test_invalid_count_rejected(tmp_path):
 with pytest.raises(ValueError):
  generate_c01_dataset(0,1,tmp_path)
