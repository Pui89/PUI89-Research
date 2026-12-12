import unittest
from tools.shared_ai_core.cpu_experiment_cli import run_payload

def row(family, split, label, x):
    common={"split":split,"real_or_synthetic":"SYNTHETIC"}
    if family=="video": return {**common,"clip_features":[x,x],"label":label,"clip_sampling":True,"timestamp_preservation":True,"codec_provenance":"fixture"}
    if family=="segmentation": return {**common,"pixel_features":[[x,x],[x+.1,x]],"mask_labels":[label,label],"semantic_or_instance_masks":True,"class_map_version":"v1","annotation_qc":"synthetic"}
    if family=="temporal": return {**common,"window_features":[x,x],"future_label":label,"causal_windowing":True,"grouped_sequence_split":True,"future_target_isolation":True}
    if family=="depth": return {**common,"depth_features":[x],"target":float(x+1),"unit":"m","calibration_id":"cal-v1","validity_mask_ref":"mask"}
    if family=="lidar": return {**common,"point_format":"xyz_float32","frame_id":"lidar","extrinsics_id":"ex-v1","point_features":[x,x+1],"label":label}
    if family=="rosbag": return {**common,"topic_allowlist":["/imu"],"topic":"/imu","message_schema":"sensor_msgs/msg/Imu","clock_policy":"bag_record_timestamp_ns","message_features":[x,x+1],"label":label}
    if family=="sensor_fusion": return {**common,"calibration_id":"rig-v1","common_frame_id":"base_link","max_skew_ms":20,"observed_skew_ms":5,"modality_features":{"camera":{"frame_id":"base_link","features":[x]},"lidar":{"frame_id":"base_link","features":[x+1]}},"label":label}
    raise AssertionError(family)

class CpuCliTests(unittest.TestCase):
    def test_p04_runs_all_seven_registered_cpu_families(self):
        families=("video","segmentation","temporal","depth","lidar","rosbag","sensor_fusion")
        records={}
        for family in families:
            rows=[]
            for split in ("train","validation","test"):
                for label,x in (("safe",0.0),("hazard",8.0)): rows.append(row(family,split,label,x))
            records[family]=rows
        payload={"workstream_id":"P04","real_data":False,"training_manifest":{"synthetic_only":True,"synthetic_data_only_approval":True,"files":[]},"family_records":records}
        result=run_payload(payload)
        self.assertEqual(result["status"],"TRAINED_AND_EVALUATED_BY_REGISTERED_BACKENDS")
        self.assertEqual(set(result["family_reports"]),set(families))

if __name__=="__main__": unittest.main()
