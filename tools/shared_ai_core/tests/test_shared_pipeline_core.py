import unittest
from tools.shared_ai_core.pipeline_registry import validate_registry, get_route
from tools.shared_ai_core.pipeline_runtime import run_metadata_pipeline
from tools.shared_ai_core.pipeline_contracts import PipelineBlocked
from tools.shared_ai_core.sensor_fusion import synchronize
from tools.shared_ai_core.experiment_runner import prepare_experiment
class SharedPipelineTests(unittest.TestCase):
 def test_registry_covers_six_families_twelve_topics_six_products(self): self.assertEqual(validate_registry(),{"pipeline_families":6,"workstreams":12,"products":6})
 def test_routes_use_shared_families(self): self.assertIn("video",get_route("P09").pipeline_families); self.assertIn("temporal",get_route("P12").pipeline_families)
 def test_video_frame_metadata(self): self.assertEqual(run_metadata_pipeline("video",[{"uri":"synthetic://frame1","timestamp_ms":0}],synthetic_smoke=True).output_count,1)
 def test_segmentation_requires_mask_and_label_map(self):
  with self.assertRaises(PipelineBlocked): run_metadata_pipeline("segmentation",[{"image_ref":"x"}])
 def test_temporal_rejects_duplicate_timestamps(self):
  with self.assertRaises(PipelineBlocked): run_metadata_pipeline("temporal",[{"sequence_id":"s","timestamp_ms":1},{"sequence_id":"s","timestamp_ms":1}])
 def test_depth_requires_metric_unit_and_calibration(self):
  with self.assertRaises(PipelineBlocked): run_metadata_pipeline("depth",[{"depth_ref":"d","unit":"pixels"}])
 def test_lidar_requires_frame_and_calibration(self):
  with self.assertRaises(PipelineBlocked): run_metadata_pipeline("lidar",[{"pointcloud_ref":"p","unit":"m"}])
 def test_rosbag_requires_topic_allowlist(self):
  with self.assertRaises(PipelineBlocked): run_metadata_pipeline("rosbag",[{"uri":"synthetic://bag","format":"mcap"}])
 def test_fusion_rejects_skew(self):
  rows=[{"timestamp_ms":0,"modality":"rgb","frame_id":"base","data_ref":"r","sync_group":"a"},{"timestamp_ms":50,"modality":"imu","frame_id":"base","data_ref":"i","sync_group":"a"}]
  self.assertEqual(synchronize(rows,max_skew_ms=10,required_modalities=("rgb","imu"))["dropped"][0]["reason"],"timestamp_skew_exceeded")
 def test_fusion_requires_transform(self):
  rows=[{"timestamp_ms":0,"modality":"rgb","frame_id":"cam","data_ref":"r","sync_group":"a"},{"timestamp_ms":1,"modality":"lidar","frame_id":"lidar","data_ref":"l","sync_group":"a"}]
  self.assertEqual(synchronize(rows,max_skew_ms=10,required_modalities=("rgb","lidar"))["dropped"][0]["reason"],"coordinate_transform_missing")
 def test_experiment_runner_maps_and_requires_records(self):
  with self.assertRaisesRegex(ValueError,"missing_required_pipeline_records"): prepare_experiment("P01",{})
if __name__=="__main__": unittest.main()
