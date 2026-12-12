import unittest
from tools.shared_ai_core.cpu_baseline_adapters import (
    VideoCpuAdapter, SegmentationCpuAdapter, TemporalCpuAdapter,
    build_initial_cpu_registry,
)
from tools.shared_ai_core.pipeline_contracts import PipelineBlocked

class CpuAdapterTrainingTests(unittest.TestCase):
    def test_registry_registers_first_three_cpu_families(self):
        self.assertEqual({d.family for d in build_initial_cpu_registry().list()},
                         {"video","segmentation","temporal"})

    def test_video_trains_and_evaluates(self):
        adapter=VideoCpuAdapter()
        train=[{"clip_features":[0,0],"label":"safe","clip_sampling":True,"timestamp_preservation":True,"codec_provenance":"h264"},
               {"clip_features":[0.1,0],"label":"safe","clip_sampling":True,"timestamp_preservation":True,"codec_provenance":"h264"},
               {"clip_features":[5,5],"label":"hazard","clip_sampling":True,"timestamp_preservation":True,"codec_provenance":"h264"},
               {"clip_features":[5.1,5],"label":"hazard","clip_sampling":True,"timestamp_preservation":True,"codec_provenance":"h264"}]
        model=adapter.train(train,train,{})
        report=adapter.evaluate(model,train,("accuracy","macro_f1"))
        self.assertEqual(report["accuracy"],1.0)

    def test_segmentation_pixel_classifier_and_miou(self):
        adapter=SegmentationCpuAdapter()
        row={"pixel_features":[[0,0],[0.1,0],[5,5],[5.1,5]],"mask_labels":["background","background","hazard","hazard"],
             "semantic_or_instance_masks":True,"class_map_version":"v1","annotation_qc":"pass"}
        model=adapter.train([row],[row],{})
        report=adapter.evaluate(model,[row],("miou",))
        self.assertEqual(report["mean_iou"],1.0)

    def test_temporal_causal_window_classifier(self):
        adapter=TemporalCpuAdapter()
        def row(x,label):
            return {"window_features":x,"future_label":label,"causal_windowing":True,
                    "grouped_sequence_split":True,"future_target_isolation":True}
        train=[row([0,0],"stable"),row([0.1,0],"stable"),row([5,5],"slip"),row([5.1,5],"slip")]
        model=adapter.train(train,train,{})
        self.assertEqual(adapter.evaluate(model,train,())["accuracy"],1.0)

    def test_feature_dimension_mismatch_fails_closed(self):
        adapter=VideoCpuAdapter()
        train=[{"clip_features":[0,0],"label":"a"},{"clip_features":[1,1],"label":"b"}]
        model=adapter.train(train,train,{})
        with self.assertRaises(PipelineBlocked):
            adapter.evaluate(model,[{"clip_features":[1],"label":"a"}],())

if __name__=="__main__": unittest.main()
