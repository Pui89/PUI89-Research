from pathlib import Path
import json
import pytest
from pui89_core.temporal_sequences import generate_temporal_dataset

@pytest.mark.parametrize("topic", ["C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02"])
def test_temporal_export_is_complete(tmp_path, topic):
    result=generate_temporal_dataset(topic,3,89,tmp_path)
    root=Path(result["output_dir"]); manifest=json.loads((root/"manifest.json").read_text())
    assert result["record_count"]==3 and result["training_authorized"] is False
    assert result["ros2_bag_created"] is False
    assert (root/"sensor_sync.csv").exists() and (root/"ros2_compatible_topics.jsonl").exists()
    assert (root/"lidar_geometry_proxy.jsonl").exists() and (root/"ground_truth.jsonl").exists()
    assert manifest["human_annotation"] is False and manifest["pseudo_labels"] is False
    assert manifest["sequence_semantics"] == "independent_single_sample_scenes_not_temporal_trajectories"
    gt_rows = [json.loads(line) for line in (root/"ground_truth.jsonl").read_text().splitlines()]
    assert len({row["sequence_id"] for row in gt_rows}) == 3
    assert len(manifest["files"])==4

def test_sync_failures_are_reported(tmp_path):
    result=generate_temporal_dataset("N01",10,89,tmp_path,sync_tolerance_s=0.001)
    assert result["sync_fail_count"]>0

def test_reproducible_export(tmp_path):
    a=generate_temporal_dataset("V01",4,123,tmp_path/"a")
    b=generate_temporal_dataset("V01",4,123,tmp_path/"b")
    assert a["manifest_sha256"]==b["manifest_sha256"]

def test_invalid_tolerance_rejected(tmp_path):
    with pytest.raises(ValueError):
        generate_temporal_dataset("C01",3,89,tmp_path,0.1,0.06)
