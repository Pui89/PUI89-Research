"""One-command gated media -> features -> CPU train -> inference -> evaluation.

Requires Pillow for images and OpenCV (cv2) for videos. This is a handcrafted
feature baseline, not a deep-learning image/video model.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
from .media_feature_extractor import extract_manifest
from .train_infer_eval_cli import run_payload


def run_pipeline(manifest, data_root, workstream_id, mode, target_key="target"):
    rows=extract_manifest(manifest,data_root,workstream_id)
    result=run_payload({
        "workstream_id":workstream_id,
        "mode":mode,
        "target_key":target_key,
        "training_manifest":manifest,
        "rows":rows,
    })
    result["feature_extractor"]="pui89.handcrafted_rgb_temporal.v1"
    result["input_media_count"]=len(rows)
    return result


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest",required=True,type=Path)
    parser.add_argument("--data-root",required=True,type=Path)
    parser.add_argument("--workstream-id",required=True)
    parser.add_argument("--mode",choices=("classification","regression"),required=True)
    parser.add_argument("--target-key",default="target")
    parser.add_argument("--output",required=True,type=Path)
    args=parser.parse_args(argv)
    manifest=json.loads(args.manifest.read_text(encoding="utf-8"))
    result=run_pipeline(manifest,args.data_root,args.workstream_id,args.mode,args.target_key)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False)+"\\n",encoding="utf-8")
    print(json.dumps({"status":result["status"],"workstream_id":args.workstream_id,
                      "input_media_count":result["input_media_count"],
                      "heldout_test_metrics":result["heldout_test_metrics"]},ensure_ascii=False))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
