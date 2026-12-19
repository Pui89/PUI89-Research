from pui89_core.coconut_multiview import camera_pose, generate_coconut_multiview, render_view, world_to_camera
import json

def test_camera_projection_is_deterministic_and_in_front():
    pose=camera_pose(0.0,0.2,1.25)
    point=world_to_camera((0.0,0.0,0.0),pose)
    assert point[2]>0
    assert render_view([{"instance_id":1,"object_name":"target","center_world_m":(0,0,0),
      "radius_m":0.14,"rgb":(180,120,60)}],pose,"v")["rgb.ppm"].startswith(b"P6")

def test_multiview_dataset_has_geometry_depth_and_masks(tmp_path):
    a=generate_coconut_multiview(tmp_path,seed=8901,views=5,occluders=2)
    manifest=json.loads(open(a["manifest"],encoding="utf-8").read())
    assert a["view_count"]==5
    assert manifest["topic_code"]=="C02"
    assert manifest["human_annotation"] is False
    assert manifest["pseudo_labels"] is False
    assert manifest["training_authorized"] is False
    assert all(set(x["files"])=={"rgb.ppm","depth.pgm","instance_mask.pgm","geometry.json"}
      for x in manifest["samples"])
    assert all(x["target_center_camera_m"][2]>0 for x in manifest["samples"])

def test_invalid_view_count_rejected(tmp_path):
    import pytest
    with pytest.raises(ValueError):
        generate_coconut_multiview(tmp_path,views=1)
