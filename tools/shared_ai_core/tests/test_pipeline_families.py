import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pipeline_families import (run_family,validate_video,evaluate_segmentation,evaluate_temporal,
 evaluate_depth,validate_lidar,validate_ros_bag_inventory,fuse_events)
class FamilyTests(unittest.TestCase):
 def test_video_timestamps(self):
  r=validate_video({"duration_s":2,"fps":30,"width":640,"height":480,"frames":[{"timestamp_s":0},{"timestamp_s":1}]})
  self.assertEqual(r["indexed_frames"],2)
 def test_video_rejects_nonmonotonic(self):
  with self.assertRaises(ValueError): validate_video({"duration_s":2,"fps":30,"width":1,"height":1,"frames":[{"timestamp_s":1},{"timestamp_s":0}]})
 def test_segmentation_iou(self):
  r=evaluate_segmentation({"class_ids":[1],"ground_truth":[{"class_id":1,"pixels":[1,2]}],"predictions":[{"class_id":1,"pixels":[2,3]}]})
  self.assertAlmostEqual(r["mean_iou"],1/3)
 def test_temporal_id_f1(self):
  r=evaluate_temporal({"ground_truth_tracks":[{"track_id":"a","timestamp_s":0}],"predicted_tracks":[{"track_id":"a","timestamp_s":0}]})
  self.assertEqual(r["observation_id_f1"],1)
 def test_depth_metrics(self):
  r=evaluate_depth({"ground_truth_m":[1,2],"predictions_m":[2,2]})
  self.assertEqual(r["mae_m"],0.5)
 def test_lidar_validation(self):
  self.assertEqual(validate_lidar({"points":[[0,1,2]],"coordinate_frame":"lidar","units":"m"})["point_count"],1)
 def test_rosbag_inventory(self):
  r=validate_ros_bag_inventory({"ros_version":"ros2","start_time_s":0,"end_time_s":2,"topics":[{"name":"/imu","type":"sensor_msgs/Imu","message_count":4}]})
  self.assertEqual(r["message_count"],4)
 def test_fusion_alignment(self):
  r=fuse_events({"tolerance_s":0.1,"streams":{"cam":[{"timestamp_s":1,"value":"frame"}],"imu":[{"timestamp_s":1.05,"value":"state"}]}})
  self.assertEqual(len(r["rows"][0]["sensors"]),2)
 def test_family_dispatch(self):
  r=run_family("PF-05",{"points":[[1,2,3]],"coordinate_frame":"map","units":"m"})
  self.assertEqual(r["family"],"lidar")
 def test_unknown_family_blocked(self):
  with self.assertRaises(ValueError): run_family("PF-99",{})
if __name__=="__main__": unittest.main()
