#!/usr/bin/env python3
"""Fail-closed CPU RGB baseline using only approved, traceable machine-derived targets.

This is a narrow classification baseline, not a general detector/segmenter or
production model. Human annotations and pseudo-labels are rejected.
"""
from __future__ import annotations
import argparse,csv,hashlib,json,sys
from pathlib import Path
import numpy as np
from PIL import Image
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score,f1_score,classification_report,confusion_matrix
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
import joblib

REQUIRED=("image_path","label","asset_id","subset_id","source_sha256","capture_group_id","split",
          "label_source_type","label_source_ref","label_generator_id","label_generator_version",
          "label_config_sha256","label_state","human_annotation_used","pseudo_label_used",
          "independent_reference_id","independent_reference_source_ref",
          "independent_reference_sha256","independent_reference_independent")
ALLOWED_LABEL_SOURCES={"SENSOR_DERIVED","GEOMETRY_DERIVED","DETERMINISTIC_RULE","PHYSICS_DERIVED","TRACEABLE_METADATA"}
def read_jsonl(path):
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
def truth(value):
    return str(value).strip().lower() in {"true","1","yes"}
def feature(path):
    with Image.open(path) as im:
        im=im.convert("RGB").resize((16,16))
        return np.asarray(im,dtype=np.float32).reshape(-1)/255.0
def run(machine_labels:Path,rights_jsonl:Path,approval_path:Path,model_path:Path,metrics_path:Path):
    rights=read_jsonl(rights_jsonl); approval=json.loads(approval_path.read_text(encoding="utf-8"))
    train_rights={(r.get("asset_id"),r.get("subset_id")):r for r in rights if r.get("use_type")=="train"}
    if approval.get("approval_status")!="APPROVED":
        raise PermissionError("explicit Founder training approval missing")
    approved={(x.get("asset_id"),x.get("subset_id")) for x in approval.get("approved_asset_subsets",[]) if x.get("use_type")=="train"}
    rows=list(csv.DictReader(machine_labels.open(encoding="utf-8",newline="")))
    if not rows: raise ValueError("no machine-derived target records")
    missing=[x for x in REQUIRED if x not in rows[0]]
    if missing: raise ValueError("machine-label manifest missing fields: "+", ".join(missing))
    groups={}; seen=set()
    for i,r in enumerate(rows,2):
        if r["label_source_type"] not in ALLOWED_LABEL_SOURCES:
            raise PermissionError(f"row {i}: label source is not one of the five Founder-approved sources")
        if r["label_state"]!="VALID":
            raise ValueError(f"row {i}: only VALID records may enter this classifier; UNKNOWN/ABSTAIN are excluded")
        if truth(r["human_annotation_used"]):
            raise PermissionError(f"row {i}: human annotation is prohibited")
        if truth(r["pseudo_label_used"]):
            raise PermissionError(f"row {i}: pseudo-labels are prohibited")
        if not r["label_source_ref"] or not r["label_generator_id"] or not r["label_generator_version"]:
            raise ValueError(f"row {i}: missing label provenance/generator version")
        if len(r["label_config_sha256"])!=64:
            raise ValueError(f"row {i}: label_config_sha256 must be a 64-character digest")
        if r["split"] not in {"train","validation","test"}:
            raise ValueError(f"row {i}: invalid split")
        key=(r["asset_id"],r["subset_id"]); right=train_rights.get(key)
        if not right or right.get("status")!="TRAIN-READY":
            raise PermissionError(f"row {i}: exact asset/subset is not TRAIN-READY")
        for flag in ("commercial_use","ai_training_permission","evaluation_permission","derivative_permission","download_permission"):
            if right.get(flag) is not True: raise PermissionError(f"row {i}: {flag} not approved")
        for flag in ("rights_review","license_review","privacy_review","provenance_review","technology_exclusion_review"):
            if right.get(flag)!="PASS": raise PermissionError(f"row {i}: {flag} not PASS")
        if key not in approved: raise PermissionError(f"row {i}: Founder approval does not cover exact asset/subset")
        if right.get("file_sha256")!=r["source_sha256"]:
            raise ValueError(f"row {i}: source SHA-256 differs from rights record")
        if r["split"] in {"validation","test"}:
            if not truth(r["independent_reference_independent"]):
                raise PermissionError(f"row {i}: evaluation reference must be independent")
            if not r["independent_reference_id"] or not r["independent_reference_source_ref"]:
                raise ValueError(f"row {i}: independent evaluation reference is missing")
            if r["independent_reference_source_ref"]==r["label_source_ref"]:
                raise PermissionError(f"row {i}: evaluation reference cannot be the operational label source")
            if len(r["independent_reference_sha256"])!=64:
                raise ValueError(f"row {i}: independent reference SHA-256 is invalid")
        group=r["capture_group_id"];groups.setdefault(group,set()).add(r["split"])
        root=machine_labels.parent.resolve(); path=(root/r["image_path"]).resolve()
        if root not in path.parents: raise PermissionError(f"row {i}: image path escapes machine-label root")
        if not path.is_file(): raise FileNotFoundError(path)
        actual_hash=hashlib.sha256(path.read_bytes()).hexdigest()
        if actual_hash.lower()!=r["source_sha256"].lower():
            raise ValueError(f"row {i}: actual image bytes do not match source_sha256")
        identity=(str(path),r["split"])
        if identity in seen: raise ValueError(f"duplicate machine-label path: {path}")
        seen.add(identity);r["_path"]=str(path)
    if any(len(parts)>1 for parts in groups.values()):
        raise ValueError("capture-group leakage across splits")
    if {r["split"] for r in rows}!={"train","validation","test"}:
        raise ValueError("train, validation and test splits all required")
    labels={s:{x["label"] for x in rows if x["split"]==s} for s in ("train","validation","test")}
    if len(labels["train"])<2: raise ValueError("training split requires at least two classes")
    X={s:np.stack([feature(Path(r["_path"])) for r in rows if r["split"]==s]) for s in ("train","validation","test")}
    y={s:[r["label"] for r in rows if r["split"]==s] for s in ("train","validation","test")}
    model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500,class_weight="balanced",random_state=89))
    model.fit(X["train"],y["train"])
    val_pred=model.predict(X["validation"]); test_pred=model.predict(X["test"])
    model_path.parent.mkdir(parents=True,exist_ok=True);joblib.dump(model,model_path)
    hashes=sorted({r["source_sha256"] for r in rows})
    inference_path=metrics_path.with_name("inference_test.jsonl")
    test_rows=[r for r in rows if r["split"]=="test"]
    inference_rows=[{"asset_id":r["asset_id"],"subset_id":r["subset_id"],"source_sha256":r["source_sha256"],
        "split":"test","independent_reference_id":r["independent_reference_id"],"reference_label":r["label"],
        "prediction":str(pred),"correct":str(pred)==r["label"],"model_type":"RGB_16x16_LogisticRegression"}
        for r,pred in zip(test_rows,test_pred)]
    inference_path.parent.mkdir(parents=True,exist_ok=True)
    inference_path.write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in inference_rows),encoding="utf-8")
    metrics={"status":"MACHINE_TARGET_CPU_BASELINE_TRAINED_INFERRED_AND_EVALUATED",
      "model_type":"RGB_16x16_LogisticRegression","label_source_types":sorted({r["label_source_type"] for r in rows}),
      "human_annotation_used":False,"pseudo_labels_used":False,"inference_file":str(inference_path),
      "inference_rows":len(inference_rows),"machine_label_rows":len(rows),
      "class_names":sorted(set(y["train"]+y["validation"]+y["test"])),
      "validation":{"accuracy":float(accuracy_score(y["validation"],val_pred)),
        "macro_f1":float(f1_score(y["validation"],val_pred,average="macro",zero_division=0))},
      "test":{"accuracy":float(accuracy_score(y["test"],test_pred)),
        "macro_f1":float(f1_score(y["test"],test_pred,average="macro",zero_division=0)),
        "confusion_matrix":confusion_matrix(y["test"],test_pred,labels=sorted(set(y["train"]+y["test"]))).tolist(),
        "classification_report":classification_report(y["test"],test_pred,output_dict=True,zero_division=0)},
      "source_file_sha256":hashes,"model_file":str(model_path),
      "training_approval_record":approval.get("approval_id"),
      "limitations":["CPU baseline only; RGB downsample features; not an object detector, VLM, segmenter or production model.",
        "Metrics apply only to this approved dataset/split and do not prove physical product validation.",
        "Independent references are required for validation/test; operational labels are not treated as biological or universal ground truth."]}
    metrics_path.parent.mkdir(parents=True,exist_ok=True)
    metrics_path.write_text(json.dumps(metrics,indent=2)+"\n",encoding="utf-8")
    return metrics
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--machine-labels",type=Path,required=True)
    p.add_argument("--rights",type=Path,required=True);p.add_argument("--approval",type=Path,required=True)
    p.add_argument("--model",type=Path,required=True);p.add_argument("--metrics",type=Path,required=True)
    a=p.parse_args()
    try: print(json.dumps(run(a.machine_labels,a.rights,a.approval,a.model,a.metrics),indent=2))
    except Exception as e: print(json.dumps({"status":"BLOCKED","error":str(e)},indent=2),file=sys.stderr);return 2
    return 0
if __name__=="__main__": raise SystemExit(main())
