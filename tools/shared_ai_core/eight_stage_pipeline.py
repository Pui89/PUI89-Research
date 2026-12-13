#!/usr/bin/env python3
"""PUI89 eight-stage Shared AI Core workflow controller (offline, fail-closed).

This is a control plane, not a downloader or a claim that training has run.
It records evidence references and blocks transitions until required evidence exists.
State files belong in private storage, never in Git with raw media.
"""
from __future__ import annotations
import argparse, csv, json, sys
from datetime import datetime, timezone
from pathlib import Path

PRODUCTS = {
    "PR01": "Coconut Harvest AI", "PR02": "PUI89 Sentinel",
    "PR03": "AI HOME", "PR04": "AI NOMAD",
    "PR05": "PUI89 AI Global SUV", "PR06": "PUI89 AI Step-Through Scooter",
}
TOPICS = {f"P{i:02d}": name for i, name in enumerate([
    "Detection & recognition", "Segmentation & boundaries", "Metric geometry & 3D",
    "Spatial reasoning & localization", "Temporal perception & tracking", "Sensor fusion",
    "Uncertainty, OOD & failure detection", "Adverse conditions & robustness",
    "Physical interaction & action context", "Safety, privacy & human-aware operation",
    "Generalisation, data integrity & provenance", "Decision quality & system-level outcomes"
], 1)}
STAGES = ("Discover", "Preview", "Rights Gate", "Intake", "Automatic Labels", "Train", "Inference", "Evaluation")
REQUIRED = {
 "Discover": ("source_url", "source_title", "source_owner", "capture_country"),
 "Preview": ("preview_ref", "metadata_ref", "sample_review"),
 "Rights Gate": ("license_id", "commercial_rights_ref", "ai_training_rights_ref", "rights_reviewer", "rights_decision"),
 "Intake": ("quarantine_manifest", "local_quarantine_path", "sha256", "intake_receipt"),
 "Automatic Labels": ("label_manifest", "label_schema_version", "label_provenance_ref", "label_validation_report", "label_generator_registry_ref", "label_validation_decision"),
 "Train": ("preflight_report", "weights_id", "weights_license_ref", "trainer_id", "compute_profile", "training_run_id"),
 "Inference": ("checkpoint_ref", "heldout_data_ref", "inference_run_id"),
 "Evaluation": ("evaluation_report", "metric_set", "evaluator_id", "evaluation_decision"),
}
PASS_VALUES = {"PASS", "APPROVED", "CLEARED"}
def now(): return datetime.now(timezone.utc).isoformat()
def workstream(wid):
    try: product, topic = wid.split("-")
    except ValueError: raise ValueError("workstream_id must look like PR01-P01")
    if product not in PRODUCTS or topic not in TOPICS: raise ValueError("unknown product/topic workstream")
    return product, topic
def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
def save(path, obj):
    p=Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    tmp=p.with_suffix(p.suffix+".tmp")
    tmp.write_text(json.dumps(obj, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    tmp.replace(p)
def blank(wid):
    product, topic=workstream(wid)
    return {"schema_version":"1.0","workstream_id":wid,"product_id":product,
            "product":PRODUCTS[product],"topic_id":topic,"topic":TOPICS[topic],
            "current_stage":None,"stages":{},"history":[],"created_at_utc":now()}
def check_transition(state, stage, evidence):
    if stage not in STAGES: return ["unknown stage"]
    current=state.get("current_stage")
    expected=0 if current is None else STAGES.index(current)+1
    if expected>=len(STAGES) or STAGES[expected]!=stage:
        return [f"stage order violation: expected {STAGES[expected] if expected<len(STAGES) else 'complete'}"]
    errors=[]
    for key in REQUIRED[stage]:
        if evidence.get(key) in (None,"",False):
            errors.append("missing:"+key)
    if stage=="Rights Gate":
        if evidence.get("rights_decision") not in PASS_VALUES:
            errors.append("rights_decision must be explicitly PASS/APPROVED/CLEARED")
        if evidence.get("commercial_use") is not True or evidence.get("ai_training_use") is not True:
            errors.append("commercial_use and ai_training_use must both be true")
        if evidence.get("adaptation_allowed") is not True:
            errors.append("adaptation_allowed must be true")
    if stage=="Preview" and evidence.get("sample_review") not in PASS_VALUES:
        errors.append("sample_review must be PASS/APPROVED/CLEARED")
    if stage=="Intake":
        if evidence.get("intake_decision") not in PASS_VALUES:
            errors.append("intake_decision must be explicitly PASS/APPROVED/CLEARED")
        if len(str(evidence.get("sha256","")))!=64:
            errors.append("sha256 must be a 64-character digest")
    if stage=="Automatic Labels":
        allowed={"SENSOR_DERIVED","GEOMETRY_DERIVED","DETERMINISTIC_RULE","PHYSICS_DERIVED","TRACEABLE_METADATA"}
        sources=evidence.get("label_source_types")
        if not isinstance(sources,list) or not sources or not set(sources).issubset(allowed):
            errors.append("label_source_types must be a non-empty subset of the five Founder-approved sources")
        if evidence.get("label_validation_decision") not in PASS_VALUES:
            errors.append("label_validation_decision must be PASS/APPROVED/CLEARED")
        if evidence.get("human_annotation_used") is not False:
            errors.append("human_annotation_used must be explicitly false")
        if evidence.get("pseudo_labels_used") is not False:
            errors.append("pseudo_labels_used must be explicitly false")
        if evidence.get("unknown_abstain_supported") is not True:
            errors.append("unknown_abstain_supported must be true")
        if evidence.get("independent_evaluation_reference_ref") in (None,""):
            errors.append("independent_evaluation_reference_ref is required; generated labels cannot validate themselves")
    if stage=="Train":
        if evidence.get("preflight_status")!="READY_FOR_FOUNDER_RUN_APPROVAL":
            errors.append("preflight_status must be READY_FOR_FOUNDER_RUN_APPROVAL")
        if evidence.get("weights_status")!="APPROVED":
            errors.append("weights_status must be APPROVED")
        if evidence.get("trainer_status")!="REGISTERED":
            errors.append("trainer_status must be REGISTERED")
        if evidence.get("compute_profile") not in ("CPU","APPROVED_LOCAL_ACCELERATOR"):
            errors.append("compute_profile must be CPU or an approved local accelerator")
        if evidence.get("china_technology_dependency") is not False:
            errors.append("china_technology_dependency must be explicitly false")
        if evidence.get("paid_compute") is not False:
            errors.append("paid_compute must be explicitly false")
    if stage=="Inference":
        if evidence.get("checkpoint_status")!="VERIFIED":
            errors.append("checkpoint_status must be VERIFIED")
        if evidence.get("heldout_split") not in ("TEST","EXTERNAL_TEST"):
            errors.append("heldout_split must be TEST or EXTERNAL_TEST")
    if stage=="Evaluation":
        if evidence.get("evaluation_decision") not in ("PASS","CONDITIONAL","HOLD","FAIL"):
            errors.append("evaluation_decision must use PASS/CONDITIONAL/HOLD/FAIL")
        if evidence.get("evaluation_decision")=="PASS" and evidence.get("limitations_ref") in (None,""):
            errors.append("limitations_ref required even for PASS")
    return errors
def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest="cmd",required=True)
    q=sub.add_parser("plan"); q.add_argument("--out",required=True,type=Path)
    q=sub.add_parser("init"); q.add_argument("--workstream",required=True); q.add_argument("--state",required=True,type=Path)
    q=sub.add_parser("status"); q.add_argument("--state",required=True,type=Path)
    q=sub.add_parser("advance"); q.add_argument("--state",required=True,type=Path); q.add_argument("--stage",required=True,choices=STAGES); q.add_argument("--evidence",required=True,type=Path)
    a=p.parse_args()
    if a.cmd=="plan":
        a.out.parent.mkdir(parents=True,exist_ok=True)
        with a.out.open("w",newline="",encoding="utf-8") as f:
            w=csv.writer(f); w.writerow(["workstream_id","product","topic_id","topic"]+list(STAGES))
            for pr,name in PRODUCTS.items():
                for topic,title in TOPICS.items():
                    w.writerow([f"{pr}-{topic}",name,topic,title]+["NOT_STARTED"]*8)
        print(json.dumps({"status":"CREATED","workstreams":72,"stages":8,"out":str(a.out)})); return 0
    if a.cmd=="init":
        if a.state.exists(): raise FileExistsError("refusing to overwrite existing workflow state")
        save(a.state,blank(a.workstream)); print(json.dumps({"status":"INITIALIZED","workstream_id":a.workstream,"state":str(a.state)})); return 0
    state=load(a.state)
    if a.cmd=="status":
        print(json.dumps(state,indent=2,ensure_ascii=False)); return 0
    evidence=load(a.evidence)
    errors=check_transition(state,a.stage,evidence)
    if errors:
        print(json.dumps({"status":"BLOCKED","stage":a.stage,"errors":errors},indent=2)); return 3
    record={"stage":a.stage,"status":"RECORDED","at_utc":now(),"evidence":evidence}
    state["stages"][a.stage]=record; state["history"].append(record); state["current_stage"]=a.stage
    save(a.state,state)
    print(json.dumps({"status":"RECORDED","workstream_id":state["workstream_id"],"stage":a.stage,
                      "next_stage":STAGES[STAGES.index(a.stage)+1] if STAGES.index(a.stage)<7 else "COMPLETE",
                      "notice":"Recording evidence only. This command does not download, train, run inference, or evaluate."},indent=2))
    return 0
if __name__=="__main__":
    try: raise SystemExit(main())
    except (OSError,ValueError,KeyError,json.JSONDecodeError) as exc:
        print(json.dumps({"status":"ERROR","error":str(exc)}),file=sys.stderr); raise SystemExit(2)
