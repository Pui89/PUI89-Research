import unittest
from tools.shared_ai_core.extended_cpu_adapters import build_full_cpu_registry
from tools.shared_ai_core.pipeline_contracts import PipelineBlocked

class ExtendedAdapterTests(unittest.TestCase):
    def test_registry_has_all_families(self):
        registry=build_full_cpu_registry()
        self.assertEqual({d.family for d in registry.list()},
                         {"video","segmentation","temporal","depth","lidar","rosbag","sensor_fusion"})
    def test_depth_regression_trains_and_evaluates(self):
        adapter=build_full_cpu_registry().get("depth","pui89.cpu.depth.knn.regression.v1")
        def row(x,y,split):
            return {"depth_features":[x],"target":y,"unit":"m","calibration_id":"cal-v1",
                    "validity_mask_ref":"mask","split":split}
        model=adapter.train([row(0,1,"train"),row(10,5,"train")],[row(1,1.4,"validation")],{})
        result=adapter.evaluate(model,[row(9,4.6,"test")],("mae","rmse"))
        self.assertGreaterEqual(result["mae"],0)
    def test_lidar_point_statistics(self):
        adapter=build_full_cpu_registry().get("lidar","pui89.cpu.lidar.knn.classification.v1")
        base={"point_format":"xyz_float32","frame_id":"lidar","extrinsics_id":"ex-v1"}
        train=[dict(base,points=[[0,0,0],[1,1,1]],label="flat"),
               dict(base,points=[[10,10,10],[11,11,11]],label="rough")]
        model=adapter.train(train,train[:1],{})
        test=adapter.evaluate(model,[dict(base,points=[[.1,.1,.1]],label="flat")],("accuracy",))
        self.assertEqual(test["accuracy"],1)
    def test_rosbag_requires_allowlisted_schema(self):
        adapter=build_full_cpu_registry().get("rosbag","pui89.cpu.rosbag.knn.classification.v1")
        def row(x,y): return {"topic_allowlist":["/imu"],"topic":"/imu","message_schema":"sensor_msgs/msg/Imu",
                              "clock_policy":"bag_record_timestamp_ns","message_features":[x],"label":y}
        model=adapter.train([row(0,"stable"),row(9,"unstable")],[row(1,"stable")],{})
        self.assertEqual(adapter.evaluate(model,[row(8,"unstable")],("accuracy",))["accuracy"],1)
    def test_fusion_requires_calibration_and_common_frame(self):
        adapter=build_full_cpu_registry().get("sensor_fusion","pui89.cpu.sensor_fusion.knn.classification.v1")
        def row(x,y):
            return {"calibration_id":"rig-v1","common_frame_id":"base_link","max_skew_ms":20,
                    "observed_skew_ms":5,"modality_features":{
                    "camera":{"frame_id":"base_link","features":[x]},
                    "lidar":{"frame_id":"base_link","features":[x+1]}}, "label":y}
        model=adapter.train([row(0,"safe"),row(10,"unsafe")],[row(1,"safe")],{})
        self.assertEqual(adapter.evaluate(model,[row(9,"unsafe")],("accuracy",))["accuracy"],1)
        bad=row(1,"safe"); bad["observed_skew_ms"]=50
        with self.assertRaises(PipelineBlocked): adapter.train([bad,row(10,"unsafe")],[row(1,"safe")],{})

if __name__=="__main__": unittest.main()
