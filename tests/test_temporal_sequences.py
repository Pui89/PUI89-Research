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
    assert manifest["clock_offset_bound_s"] <= manifest["frame_period_s"] * 0.2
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


def test_sensor_stream_timestamps_remain_monotonic_at_minimum_frame_period(tmp_path):
    result = generate_temporal_dataset("V02", 100, 91, tmp_path,
                                       frame_period_s=0.001,
                                       sync_tolerance_s=0.0001)
    root = Path(result["output_dir"])
    streams = [json.loads(line) for line in
               (root / "ros2_compatible_topics.jsonl").read_text().splitlines()]
    for sensor in ("camera", "depth", "lidar_proxy", "imu_proxy"):
        times = [row["timestamp_ns"] for row in streams
                 if row["topic"].endswith("/" + sensor)]
        assert all(b > a for a, b in zip(times, times[1:]))


@pytest.mark.parametrize("kwargs", [
    {"count": True},
    {"frame_period_s": float("nan")},
    {"frame_period_s": float("inf")},
    {"sync_tolerance_s": float("nan")},
    {"sync_tolerance_s": float("inf")},
    {"frame_period_s": True},
    {"sync_tolerance_s": False},
    {"seed": True},
])
def test_invalid_temporal_parameters_are_rejected(tmp_path, kwargs):
    params = {"count": 3, "seed": 89, "out_dir": tmp_path}
    params.update(kwargs)
    with pytest.raises(ValueError):
        generate_temporal_dataset("C01", **params)


def test_n01_stationary_is_no_event_reference_not_unobservable_active_label():
    from pui89_core.section1_temporal_trajectories import generate_n01_trajectory, validate_temporal_trajectories
    stationary = next(generate_n01_trajectory(89, i) for i in range(1000)
                       if generate_n01_trajectory(89, i)["ground_truth"]["event_type"] == "stationary")
    gt = stationary["ground_truth"]
    assert gt["event_onset_s"] is None
    assert gt["event_offset_s"] is None
    assert set(gt["frame_event_state"]) == {"background"}
    assert validate_temporal_trajectories([stationary])["status"] == "PASS"


def test_n01_active_event_interval_matches_frame_labels():
    from pui89_core.section1_temporal_trajectories import generate_n01_trajectory, validate_temporal_trajectories
    active = next(row for row in (generate_n01_trajectory(91, i) for i in range(100))
                  if row["ground_truth"]["event_type"] != "stationary")
    gt = active["ground_truth"]
    indices = [i for i, label in enumerate(gt["frame_event_state"]) if label != "background"]
    assert indices
    assert gt["event_onset_s"] == active["time_s"][indices[0]]
    assert gt["event_offset_s"] == active["time_s"][indices[-1]]
    assert validate_temporal_trajectories([active])["status"] == "PASS"
