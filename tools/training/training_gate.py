#!/usr/bin/env python3
"""Fail-closed manifest gate before any PUI89 training backend is called."""
import argparse, json, re, sys
from pathlib import Path

REQUIRED = (
 "rights_reviewed","commercial_ml_cleared","asset_provenance_reviewed",
 "privacy_reviewed","training_approved","founder_approval",
 "annotation_approved","split_approved","origin_control_passed",
 "zero_cost_compute_approved",
)
PROHIBITED={"china","prc","mainland china","people's republic of china"}

def validate_training_manifest_data(data):
    if not isinstance(data,dict): return ["manifest_not_object"]
    missing=[k for k in REQUIRED if data.get(k) is not True]
    files=data.get("files")
    if not isinstance(files,list) or not files: missing.append("nonempty_file_inventory")
    else:
        for i,item in enumerate(files):
            if not isinstance(item,dict): missing.append(f"file_{i}_not_object"); continue
            if item.get("status")!="TRAIN-READY": missing.append(f"file_{i}_not_train_ready")
            if not re.fullmatch(r"[0-9a-fA-F]{64}",str(item.get("sha256",""))): missing.append(f"file_{i}_sha256_invalid")
            for key in ("source_country","beneficial_owner_country","processing_country"):
                if str(item.get(key,"")).strip().lower() in PROHIBITED: missing.append(f"file_{i}_prohibited_{key}")
            if item.get("commercial_use_permission")!="verified" or item.get("training_permission")!="verified": missing.append(f"file_{i}_commercial_training_rights_unverified")
    return sorted(set(missing))

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--manifest",required=True,type=Path); args=ap.parse_args()
    if not args.manifest.is_file(): print("BLOCKED: intake manifest not found",file=sys.stderr); return 2
    try: data=json.loads(args.manifest.read_text(encoding="utf-8"))
    except Exception as exc: print(f"BLOCKED: invalid manifest: {exc}",file=sys.stderr); return 2
    missing=validate_training_manifest_data(data)
    if missing: print("BLOCKED: training prerequisites are not cleared: "+", ".join(missing),file=sys.stderr); return 3
    print("PASS: manifest gates marked clear. Human/legal evidence remains subject to independent review.")
    return 0
if __name__=="__main__": raise SystemExit(main())
