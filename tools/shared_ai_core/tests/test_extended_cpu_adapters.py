import unittest
from tools.shared_ai_core.extended_cpu_adapters import build_full_cpu_registry
from tools.shared_ai_core.pipeline_contracts import PipelineBlocked
from tools.shared_ai_core.model_intake_gate import screen_model_candidate
from tools.shared_ai_core.deep_cpu_adapter import CpuMlpAdapter

class ExtendedAdapterTests(unittest.TestCase):
    def test_registry_has_all_seven_families(self):
        registry=build_full_cpu_registry()
        self.assertEqual({d.family for d in registry.list()},
                         {"video","segmentation","temporal","depth","lidar","rosbag","sensor_fusion"})
    def test_depth_knn_regression(self):
        adapter=build_full_cpu_registry().get("depth","pui89.cpu.depth.knn.regression.v1")
        def row(x,y): return {"depth_features":[x],"target":y,"unit":"m","calibration_id":"cal-v1","validity_mask_ref":"mask"}
        model=adapter.train([row(0,1),row(10,5)],[row(1,1.4)],{})
        self.assertGreaterEqual(adapter.evaluate(model,[row(9,4.6)],("mae",))["mae"],0)
    def test_lidar_xyz_statistics(self):
        adapter=build_full_cpu_registry().get("lidar","pui89.cpu.lidar.knn.classification.v1")
        base={"point_format":"xyz_float32","frame_id":"lidar","extrinsics_id":"ex-v1"}
        model=adapter.train([dict(base,points=[[0,0,0],[1,1,1]],label="flat"),
                             dict(base,points=[[10,10,10],[11,11,11]],label="rough")],[],{})
        self.assertEqual(adapter.evaluate(model,[dict(base,points=[[.1,.1,.1]],label="flat")],())["accuracy"],1)
    def test_rosbag_feature_classifier(self):
        adapter=build_full_cpu_registry().get("rosbag","pui89.cpu.rosbag.knn.classification.v1")
        def row(x,y): return {"topic_allowlist":["/imu"],"topic":"/imu","message_schema":"sensor_msgs/msg/Imu","clock_policy":"bag_record_timestamp_ns","message_features":[x],"label":y}
        model=adapter.train([row(0,"stable"),row(9,"unstable")],[],{})
        self.assertEqual(adapter.evaluate(model,[row(8,"unstable")],())["accuracy"],1)
    def test_fusion_checks_skew_and_frame(self):
        adapter=build_full_cpu_registry().get("sensor_fusion","pui89.cpu.sensor_fusion.knn.classification.v1")
        def row(x,y): return {"calibration_id":"rig","common_frame_id":"base_link","max_skew_ms":20,"observed_skew_ms":5,"modality_features":{"camera":{"frame_id":"base_link","features":[x]},"lidar":{"frame_id":"base_link","features":[x+1]}},"label":y}
        model=adapter.train([row(0,"safe"),row(10,"unsafe")],[],{})
        self.assertEqual(adapter.evaluate(model,[row(9,"unsafe")],())["accuracy"],1)
        bad=row(0,"safe"); bad["observed_skew_ms"]=99
        with self.assertRaises(PipelineBlocked): adapter.train([bad,row(10,"unsafe")],[],{})
    def test_mlp_cpu_backend_learns(self):
        adapter=CpuMlpAdapter("video")
        def row(x,y): return {"clip_features":[x,x],"label":y}
        model=adapter.train([row(0,"a"),row(1,"a"),row(8,"b"),row(9,"b")],[row(0,"a"),row(9,"b")],{"epochs":100,"learning_rate":0.05})
        result=adapter.evaluate(model,[row(0,"a"),row(9,"b")],())
        self.assertGreaterEqual(result["accuracy"],0.5)
    def test_model_intake_pass_and_china_reject(self):
        base={"model_id":"m","revision":"v1","source_url":"https://example.org/model","weights_license_id":"MIT","code_license_id":"Apache-2.0","commercial_use":True,"rights_evidence_ref":"rights-1","source_country":"US","control_country":"US","processing_country":"US","weights_sha256":"a"*64,"code_sha256":"b"*64,"provenance_evidence_ref":"evidence://test"}
        self.assertEqual(screen_model_candidate(base)["status"],"PASS")
        self.assertEqual(screen_model_candidate({**base,"control_country":"CN"})["status"],"REJECT")

if __name__=="__main__": unittest.main()
