#!/usr/bin/env python3
"""Fail-closed per-asset D2-D7 training preflight for Shared AI Core.

This tool does not launch training. It verifies that the manifest contains explicit
asset-level evidence and a registered trainer for the requested workstream.
"""
import argparse,json,sys
from pathlib import Path
REQUIRED = ("asset_id","sha256","rights_evidence_ref","privacy_evidence_ref",
 "provenance_evidence_ref","annotation_version","split","reviewer","decision",
 "d2_rights","d3_privacy","d4_integrity","d5_annotation","d6_split","d7_training_authorized")
APPROVED_SPLITS={"TRAIN","VALIDATION","TEST","EXTERNAL_TEST"}
def check(manifest,workstream,registry):
 errors=[]
 if not isinstance(manifest,dict) or not isinstance(manifest.get("assets"),list):
  return ["manifest must contain an assets list"]
 if not isinstance(registry,dict) or not isinstance(registry.get("workstreams"),list):
  return ["model registry must contain a workstreams list"]
 model=next((x for x in registry["workstreams"] if x.get("workstream_id")==workstream),None)
 if model is None: errors.append("workstream is absent from model registry")
 elif model.get("trainer_status")!="REGISTERED" or model.get("model_adapter_status")!="REGISTERED":
  errors.append("no reviewed trainer/model adapter is registered for this workstream")
 assets=manifest.get("assets",[])
 if not assets: errors.append("asset inventory is empty")
 for i,a in enumerate(assets):
  if not isinstance(a,dict): errors.append(f"assets[{i}] must be an object"); continue
  for key in REQUIRED:
   if a.get(key) in (None,"",False): errors.append(f"assets[{i}] missing/false {key}")
  if a.get("decision")!="PASS": errors.append(f"assets[{i}] decision must be PASS")
  if a.get("split") not in APPROVED_SPLITS: errors.append(f"assets[{i}] split is not approved")
  for gate in ("d2_rights","d3_privacy","d4_integrity","d5_annotation","d6_split","d7_training_authorized"):
   if a.get(gate) is not True: errors.append(f"assets[{i}] {gate} is not true")
  digest=a.get("sha256","")
  if len(digest)!=64 or any(ch not in "0123456789abcdefABCDEF" for ch in digest):
   errors.append(f"assets[{i}] sha256 is not a 64-character hex digest")
 return errors
def write_report(path, rendered):
 path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
 with path.open("x",encoding="utf-8") as stream: stream.write(rendered+"\n")

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--manifest",required=True,type=Path)
 p.add_argument("--registry",required=True,type=Path);p.add_argument("--workstream",required=True);p.add_argument("--out",type=Path)
 a=p.parse_args()
 try:
  m=json.loads(a.manifest.read_text(encoding="utf-8"));r=json.loads(a.registry.read_text(encoding="utf-8"))
  errors=check(m,a.workstream,r)
 except (OSError,json.JSONDecodeError) as e:
  errors=[f"cannot read input: {e}"]
 report={"workstream_id":a.workstream,"status":"READY_FOR_FOUNDER_RUN_APPROVAL" if not errors else "BLOCKED",
         "training_started":False,"errors":errors,
         "notice":"Preflight only. No model is trained and D7 approval is not inferred from this report."}
 rendered=json.dumps(report,indent=2)
 if a.out: write_report(a.out, rendered)
 print(rendered);return 0 if not errors else 3
if __name__=="__main__":raise SystemExit(main())
