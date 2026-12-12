"""JSON CLI for CPU Shared AI Core experiments; no network or cloud calls."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from .cpu_baseline_adapters import build_initial_cpu_registry
from .experiment_runner import run_cpu_experiment

FAMILIES=("video","segmentation","temporal")

def run_payload(payload):
    if not isinstance(payload,dict): raise ValueError("experiment_payload_must_be_object")
    records=payload.get("family_records")
    manifest=payload.get("training_manifest")
    if not isinstance(records,dict) or not isinstance(manifest,dict):
        raise ValueError("family_records_and_training_manifest_required")
    real_data=payload.get("real_data",True)
    if not isinstance(real_data,bool): raise ValueError("real_data_must_be_boolean")
    backend_ids={family:f"pui89.cpu.{family}.centroid.v1" for family in FAMILIES}
    registry=build_initial_cpu_registry()
    return run_cpu_experiment(payload.get("workstream_id",""),records,registry,backend_ids,
        training_manifest=manifest,real_data=real_data,config=payload.get("config",{}))

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",required=True,type=Path,help="JSON payload with family_records and training_manifest")
    parser.add_argument("--output",required=True,type=Path,help="Path for JSON model and evaluation report")
    args=parser.parse_args(argv)
    payload=json.loads(args.input.read_text(encoding="utf-8"))
    report=run_payload(payload)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2,allow_nan=False)+"\\n",encoding="utf-8")
    print(json.dumps({"status":report["status"],"workstream_id":report["workstream_id"],
                      "families":sorted(report["family_reports"])},ensure_ascii=False))
    return 0

if __name__=="__main__": raise SystemExit(main())
