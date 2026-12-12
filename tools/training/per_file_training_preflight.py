#!/usr/bin/env python3
"""Fail-closed per-file training preflight. It never starts a trainer."""
from __future__ import annotations
import argparse,importlib.util,json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parents[1]/"data_intake"/"validate_asset_use_rights.py"
spec=importlib.util.spec_from_file_location("pui89_asset_use_gate",HERE)
gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate)

def read(path):
 value=json.loads(path.read_text(encoding="utf-8"))
 return value
def evaluate(rights_rows,annotation,split,approval):
 blockers=[]
 if not isinstance(rights_rows,list) or not rights_rows:blockers.append("NO_RIGHTS_RECORDS")
 else:
  train_rows=[]
  for i,row in enumerate(rights_rows,1):
   errors=gate.validate_record(row,i)
   blockers.extend(f"RIGHTS:{x}" for x in errors)
   if row.get("use_type")=="train":
    train_rows.append(row)
    if row.get("status")!="TRAIN-READY":
     blockers.append(f"NOT_TRAIN_READY:{row.get('asset_id')}:{row.get('subset_id')}")
  if not train_rows:blockers.append("NO_TRAIN_USE_RECORDS")
 if not isinstance(annotation,dict) or annotation.get("status")!="APPROVED" or annotation.get("annotation_quality_review")!="PASS":
  blockers.append("ANNOTATION_HUMAN_QA_NOT_APPROVED")
 if not isinstance(split,dict) or not isinstance(split.get("assignments"),list):
  blockers.append("SPLIT_ASSIGNMENTS_MISSING")
 else:
  groups={};seen=set();splits=set()
  for i,row in enumerate(split["assignments"]):
   if not isinstance(row,dict):blockers.append(f"SPLIT_ROW_INVALID:{i}");continue
   path=row.get("path");group=row.get("group_id");part=row.get("split")
   if not path or not group or part not in {"train","validation","test"}:
    blockers.append(f"SPLIT_ROW_FIELDS_INVALID:{i}");continue
   if path in seen:blockers.append(f"DUPLICATE_SPLIT_PATH:{path}")
   seen.add(path);splits.add(part);groups.setdefault(group,set()).add(part)
  if splits!={"train","validation","test"}:blockers.append("ALL_THREE_SPLITS_REQUIRED")
  for group,parts in groups.items():
   if len(parts)>1:blockers.append(f"GROUP_LEAKAGE:{group}")
 if not isinstance(approval,dict) or approval.get("approval_status")!="APPROVED":
  blockers.append("EXPLICIT_TRAINING_APPROVAL_MISSING")
 else:
  for field in ("approved_by","approved_at_utc","purpose","model_id","dataset_version"):
   if not isinstance(approval.get(field),str) or not approval[field].strip():blockers.append(f"APPROVAL_FIELD_MISSING:{field}")
  train_pairs={(r.get("asset_id"),r.get("subset_id")) for r in rights_rows if isinstance(r,dict) and r.get("use_type")=="train" and r.get("status")=="TRAIN-READY"}
  approved_rows=approval.get("approved_asset_subsets",[]) if isinstance(approval.get("approved_asset_subsets"),list) else []
  approved_pairs={(x.get("asset_id"),x.get("subset_id")) for x in approved_rows if isinstance(x,dict) and x.get("use_type")=="train"}
  if not train_pairs or not train_pairs.issubset(approved_pairs):blockers.append("APPROVAL_DOES_NOT_COVER_ALL_TRAIN_ASSET_SUBSETS")
 return {"status":"BLOCKED" if blockers else "READY_FOR_EXPLICIT_TRAINER_HANDOFF",
         "blocker_count":len(blockers),"blockers":blockers,
         "trainer_started":False,"training_authorized_by_this_tool":False,
         "notice":"Preflight only. A human must approve the exact run; this tool does not execute training."}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for arg in ("rights-manifest","annotation-review","split-report","approval-record"):p.add_argument("--"+arg,required=True,type=Path)
 p.add_argument("--out",type=Path,required=True);a=p.parse_args()
 try:
  rows=[json.loads(x) for x in a.rights_manifest.read_text(encoding="utf-8").splitlines() if x.strip() and not x.lstrip().startswith("#")]
  result=evaluate(rows,read(a.annotation_review),read(a.split_report),read(a.approval_record))
 except (OSError,json.JSONDecodeError,ValueError) as ex:
  print(f"BLOCKED: {ex}",file=sys.stderr);return 2
 a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2),encoding="utf-8")
 print(json.dumps(result,indent=2));return 0 if result["blocker_count"]==0 else 3
if __name__=="__main__":raise SystemExit(main())
