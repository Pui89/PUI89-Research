"""Run isolated synthetic train/evaluate smoke checks for every PUI89 P01-P12 route.

No real files are read, no downloads occur, and this cannot authorize real-data training.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
from .pipeline_registry import ROUTES
from .cpu_experiment_cli import run_payload

def _record(family, split, label, x):
    base={"split":split,"real_or_synthetic":"SYNTHETIC"}
    if family=="video":
        return {**base,"clip_features":[x,x+0.01],"label":label,
                "clip_sampling":True,"timestamp_preservation":True,"codec_provenance":"synthetic-fixture"}
    if family=="segmentation":
        return {**base,"pixel_features":[[x,x],[x+0.01,x]],"mask_labels":[label,label],
                "semantic_or_instance_masks":True,"class_map_version":"synthetic-v1","annotation_qc":"synthetic-fixture"}
    if family=="temporal":
        return {**base,"window_features":[x,x+0.01],"future_label":label,
                "causal_windowing":True,"grouped_sequence_split":True,"future_target_isolation":True}
    if family=="depth":
        return {**base,"depth_features":[x],"target":float(x+1),"unit":"m",
                "calibration_id":"synthetic-cal-v1","validity_mask_ref":"synthetic-mask"}
    if family=="lidar":
        return {**base,"point_format":"xyz_float32","frame_id":"synthetic-lidar",
                "extrinsics_id":"synthetic-extrinsics-v1","point_features":[x,x+1],"label":label}
    if family=="rosbag":
        return {**base,"topic_allowlist":["/synthetic/imu"],"topic":"/synthetic/imu",
                "message_schema":"sensor_msgs/msg/Imu","clock_policy":"bag_record_timestamp_ns",
                "message_features":[x,x+1],"label":label}
    if family=="sensor_fusion":
        return {**base,"calibration_id":"synthetic-rig-v1","common_frame_id":"base_link",
                "max_skew_ms":20,"observed_skew_ms":5,
                "modality_features":{"camera":{"frame_id":"base_link","features":[x]},
                                     "lidar":{"frame_id":"base_link","features":[x+1]}},
                "label":label}
    raise ValueError("unknown_family:"+family)

def run_all_synthetic_smoke(model_backends=("classical","deep_mlp")):
    reports={}
    for workstream_id in sorted(ROUTES):
        families=ROUTES[workstream_id][2]
        family_records={}
        for family in families:
            rows=[]
            for split in ("train","validation","test"):
                rows.append(_record(family,split,"nominal",0.0))
                rows.append(_record(family,split,"hazard",8.0))
            family_records[family]=rows
        for backend in model_backends:
            payload={"workstream_id":workstream_id,"real_data":False,"model_backend":backend,
                     "training_manifest":{"synthetic_only":True,"synthetic_data_only_approval":True,"files":[]},
                     "family_records":family_records,
                     "config":{"epochs":30,"learning_rate":0.03,"hidden_size":8}}
            result=run_payload(payload)
            reports[f"{workstream_id}:{backend}"]={
                "status":result["status"],"product_id":result["product_id"],
                "family_count":len(result["family_reports"]),
                "families":sorted(result["family_reports"]),
                "test_metrics":{k:v["test_metrics"] for k,v in result["family_reports"].items()}}
    return {"status":"ALL_SYNTHETIC_ROUTES_COMPLETED","workstream_count":len(ROUTES),
            "backend_modes":list(model_backends),"experiment_count":len(reports),"reports":reports,
            "real_data_training":"NOT_RUN","product_validation":"NOT_CLAIMED"}

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path("artifacts/pui89_all_synthetic_smoke.json"))
    args=parser.parse_args(argv)
    result=run_all_synthetic_smoke()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps({k:result[k] for k in ("status","workstream_count","backend_modes","experiment_count","real_data_training")}))
    return 0
if __name__=="__main__": raise SystemExit(main())
