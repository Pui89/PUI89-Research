import unittest
from tools.shared_ai_core.cpu_experiment_cli import run_payload

def records(family):
    rows=[]
    for split in ("train","validation","test"):
        for label,base in (("safe",0.0),("hazard",5.0)):
            common={"split":split,"real_or_synthetic":"SYNTHETIC"}
            if family=="video":
                row={**common,"clip_features":[base,base],"label":label,
                     "clip_sampling":True,"timestamp_preservation":True,"codec_provenance":"fixture"}
            elif family=="segmentation":
                row={**common,"pixel_features":[[base,base],[base+.1,base]],"mask_labels":[label,label],
                     "semantic_or_instance_masks":True,"class_map_version":"fixture-v1","annotation_qc":"synthetic-smoke"}
            else:
                row={**common,"window_features":[base,base],"future_label":label,
                     "causal_windowing":True,"grouped_sequence_split":True,"future_target_isolation":True}
            rows.append(row)
    return rows

class CpuCliTests(unittest.TestCase):
    def test_cli_payload_trains_all_first_wave_families(self):
        payload={"workstream_id":"P01","real_data":False,
                 "training_manifest":{"synthetic_only":True,"synthetic_data_only_approval":True,"files":[]},
                 "family_records":{name:records(name) for name in ("video","segmentation","temporal")}}
        result=run_payload(payload)
        self.assertEqual(result["status"],"TRAINED_AND_EVALUATED_BY_REGISTERED_BACKENDS")
        self.assertEqual(set(result["family_reports"]),{"video","segmentation","temporal"})

if __name__=="__main__": unittest.main()
