"""Fail-closed train -> inference -> held-out evaluation CLI for CPU baselines.

Input JSON: {workstream_id, mode, target_key, rows, training_manifest}.
Rows contain approved numeric feature vectors and explicit train/validation/test splits.
This is not a raw image/video deep-learning pipeline.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

from .multitask_baseline_trainer import run_training, validate_sample
from .training_gate import validate_training_manifest_data
from .inference_evaluation import run_inference, evaluate_predictions


def run_payload(payload, allow_synthetic=False):
    if not isinstance(payload, dict):
        raise ValueError("payload_must_be_object")
    workstream_id=payload.get("workstream_id")
    mode=payload.get("mode")
    target_key=payload.get("target_key", "target")
    rows=payload.get("rows")
    if not isinstance(workstream_id,str) or not workstream_id:
        raise ValueError("workstream_id_required")
    if mode not in {"classification","regression"}:
        raise ValueError("mode_must_be_classification_or_regression")
    if not isinstance(rows,list) or not rows:
        raise ValueError("nonempty_rows_required")
    manifest_errors=validate_training_manifest_data(
        payload.get("training_manifest"), allow_synthetic=allow_synthetic)
    if manifest_errors:
        raise ValueError("TRAINING_GATE_BLOCKED:"+",".join(manifest_errors))
    errors=[]
    for index,row in enumerate(rows):
        errors.extend(validate_sample(row,index,workstream_id))
    if errors:
        raise ValueError("ROW_VALIDATION_BLOCKED:"+",".join(errors))
    # Prevent group leakage across train/validation/test.
    group_splits={}
    for row in rows:
        group=row["group_id"]
        split=row["split"]
        previous=group_splits.setdefault(group,split)
        if previous != split:
            raise ValueError("GROUP_LEAKAGE:"+str(group))
    artifact, split_metrics=run_training(rows,mode,target_key)
    test_rows=[r for r in rows if r["split"]=="test"]
    predictions=run_inference(artifact,[
        {"sample_id":r["sample_id"],"feature_vector":r["feature_vector"]}
        for r in test_rows])
    heldout=evaluate_predictions(test_rows,predictions,mode,target_key)
    return {
        "status":"COMPLETED_CPU_NUMERIC_FEATURE_BASELINE",
        "workstream_id":workstream_id,
        "mode":mode,
        "artifact":artifact,
        "split_metrics":split_metrics,
        "heldout_test_metrics":heldout,
        "test_predictions":predictions,
        "limitations":[
            "numeric_feature_records_only",
            "no_raw_image_or_video_decoding",
            "no_deep_neural_network_training",
            "not_product_or_field_validation",
        ],
    }


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",required=True,type=Path)
    parser.add_argument("--output",required=True,type=Path)
    parser.add_argument("--allow-synthetic",action="store_true",
        help="Allow a synthetic-only manifest with explicit synthetic_data_only_approval=true")
    args=parser.parse_args(argv)
    payload=json.loads(args.input.read_text(encoding="utf-8"))
    result=run_payload(payload,allow_synthetic=args.allow_synthetic)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+"\\n",encoding="utf-8")
    print(json.dumps({"status":result["status"],"workstream_id":result["workstream_id"],
                      "heldout_test_metrics":result["heldout_test_metrics"]},ensure_ascii=False))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
