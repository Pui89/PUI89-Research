"""End-to-end synthetic CPU smoke test through the existing P01 route and backend registry."""
import unittest
from tools.shared_ai_core.cpu_baseline_adapters import build_initial_cpu_registry
from tools.shared_ai_core.train_and_evaluate import train_and_evaluate
from tools.shared_ai_core.pipeline_contracts import PipelineBlocked

def family_rows(family, split):
    common={"split":split,"real_or_synthetic":"SYNTHETIC"}
    labels=("normal","hazard")
    rows=[]
    for i,label in enumerate(labels):
        if family=="video":
            row={**common,"clip_features":[float(i*5),float(i*5)],"label":label,
                 "clip_sampling":True,"timestamp_preservation":True,"codec_provenance":"synthetic-generator"}
        elif family=="segmentation":
            row={**common,"pixel_features":[[float(i*5),float(i*5)],[float(i*5)+.1,float(i*5)]],
                 "mask_labels":[label,label],"semantic_or_instance_masks":True,
                 "class_map_version":"synthetic-v1","annotation_qc":"synthetic-smoke"}
        else:
            row={**common,"window_features":[float(i*5),float(i*5)],"future_label":label,
                 "causal_windowing":True,"grouped_sequence_split":True,"future_target_isolation":True}
        rows.append(row)
    return rows

class CpuExperimentDispatchTests(unittest.TestCase):
    def test_p01_train_and_evaluate_uses_existing_registry(self):
        family_records={f:sum((family_rows(f,s) for s in ("train","validation","test")),[]) for f in ("video","segmentation","temporal")}
        registry=build_initial_cpu_registry()
        manifest={"synthetic_only":True,"synthetic_data_only_approval":True,"files":[]}
        backend_ids={f:f"pui89.cpu.{f}.centroid.v1" for f in family_records}
        result=train_and_evaluate("P01",family_records,registry,backend_ids,
                                  training_manifest=manifest,real_data=False,config={})
        self.assertEqual(result["status"],"TRAINED_AND_EVALUATED_BY_REGISTERED_BACKENDS")
        self.assertEqual(set(result["family_reports"]),{"video","segmentation","temporal"})

    def test_synthetic_manifest_cannot_authorize_real_training(self):
        family_records={f:family_rows(f,"train")+family_rows(f,"validation")+family_rows(f,"test")
                        for f in ("video","segmentation","temporal")}
        with self.assertRaises(PipelineBlocked):
            train_and_evaluate("P01",family_records,build_initial_cpu_registry(),
                {f:f"pui89.cpu.{f}.centroid.v1" for f in family_records},
                training_manifest={"synthetic_only":True,"synthetic_data_only_approval":True,"files":[]},
                real_data=True)

if __name__=="__main__": unittest.main()
