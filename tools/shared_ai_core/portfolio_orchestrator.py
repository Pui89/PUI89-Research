#!/usr/bin/env python3
"""Fail-closed portfolio planner and evaluation utility for PUI89 Shared AI Core.

This creates a 6 x 12 execution plan keyed by canonical C/S/H/N/V/M topic IDs. It never downloads data, fetches weights,
starts training, or treats a candidate as approved. Real execution requires
explicit per-workstream D7 approval and locally verified D2-D6 asset manifests.
"""
from __future__ import annotations
import argparse, json, math
from datetime import datetime, timezone
from pathlib import Path
from tools.shared_ai_core.asset_intake import validate_training_asset

TOPIC_CONTRACTS = {
 "C01": {"family":"appearance_classification", "metrics":["macro_f1","balanced_accuracy","classwise_ece","abstention_coverage"], "unit":"appearance_group"},
 "C02": {"family":"3d_localization", "metrics":["translation_error_m","reprojection_error_px","geometric_consistency","uncertainty_coverage"], "unit":"3d_position"},
 "S01": {"family":"robot_conditioned_traversability", "metrics":["traversability_pr_auc","false_safe_rate","physics_violation_rate","risk_calibration_error"], "unit":"terrain_cell_or_path"},
 "S02": {"family":"vibration_anomaly_attribution", "metrics":["event_f1","detection_delay_ms","cause_attribution_accuracy","anomaly_ece"], "unit":"event_or_sequence"},
 "H01": {"family":"identity_free_occupancy", "metrics":["occupancy_f1","occupancy_mae","privacy_leak_rate","calibration_error"], "unit":"room_or_time_window"},
 "H02": {"family":"sensor_fault_aware_hazard_evidence", "metrics":["hazard_precision","hazard_recall","lead_time_s","false_alert_rate","safe_abstention_rate"], "unit":"hazard_event"},
 "N01": {"family":"luggage_handling_event_reconstruction", "metrics":["event_f1","event_time_error_ms","impact_exposure_mae","unknown_rate"], "unit":"handling_event"},
 "N02": {"family":"privacy_preserving_travel_perception", "metrics":["free_space_iou","obstacle_ap","identity_leakage_rate","risk_coverage"], "unit":"scene_or_sequence"},
 "V01": {"family":"vehicle_road_water_perception", "metrics":["hazard_f1","water_depth_mae","road_water_geometry_error","abstention_rate"], "unit":"road_scene_or_hazard"},
 "V02": {"family":"asynchronous_fault_aware_vehicle_risk", "metrics":["risk_state_mae","timestamp_skew_ms","calibration_error","fault_detection_rate"], "unit":"time_aligned_vehicle_state"},
 "M01": {"family":"rider_view_flood_depth_hazard", "metrics":["water_iou","depth_mae","road_profile_error","two_wheel_hazard_f1"], "unit":"rider_view_road_segment"},
 "M02": {"family":"physics_guided_two_wheel_stability_anomaly", "metrics":["state_mae","anomaly_f1","detection_delay_ms","sensor_fault_misclassification_rate"], "unit":"vehicle_state_or_event"},
}
REQUIRED = ("d2_rights","d3_privacy","d4_integrity","d5_annotation","d6_split")
def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
def write_json(path, obj):
    p=Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
def asset_ready(asset, quarantine_root=None):
    if asset.get("decision") != "PASS": return False, "asset decision is not PASS"
    missing=[k for k in REQUIRED if asset.get(k) is not True]
    for k in ("asset_id","sha256","rights_evidence_ref","privacy_evidence_ref",
              "provenance_evidence_ref","annotation_version","split","reviewer"):
        if not asset.get(k): missing.append(k)
    if asset.get("split") not in ("TRAIN","VALIDATION","TEST","EXTERNAL_TEST"):
        missing.append("valid_split")
    digest=str(asset.get("sha256",""))
    if len(digest)!=64 or any(c not in "0123456789abcdefABCDEF" for c in digest):
        missing.append("valid_sha256")
    if missing:
        return False, "missing/invalid: "+", ".join(missing)
    if not quarantine_root:
        return False, "quarantine_root_missing: cannot bind manifest evidence to actual file bytes"
    gate=validate_training_asset(asset,quarantine_root)
    if gate["status"] != "PASS":
        return False, "combined D2-D6/hash gate blocked: "+", ".join(gate["errors"])
    return True, "D2-D6 evidence and current local SHA-256 verified"
def d7_ready(approval, workstream_id):
    if not isinstance(approval,dict): return False, "D7 approval record missing"
    approver = approval.get("approver") or approval.get("approver_role")
    if not approval.get("approval_id") or not approver or not approval.get("approved_at_utc"):
        return False, "D7 approval identity/timestamp incomplete"
    approved = set(approval.get("approved_workstreams", []))
    approved.update(item.get("workstream_id") for item in approval.get("workstreams", [])
                    if isinstance(item, dict) and item.get("approval") == "D7_APPROVED_CONDITIONAL_ON_D2_D6_AND_MODEL_READINESS")
    if workstream_id not in approved: return False, "workstream not explicitly approved in D7"
    return True, "explicit D7 approval found"
def build_plan(registry, assets=None, approvals=None, quarantine_root=None):
    assets=assets or []; approvals=approvals or {}
    rows=[]
    for w in registry.get("workstreams",[]):
        wid=w["workstream_id"]; relevant=[a for a in assets if wid in a.get("workstreams",[])]
        ready_assets=[a for a in relevant if asset_ready(a,quarantine_root)[0]]
        approval_record = approvals.get(wid, approvals) if isinstance(approvals, dict) else None
        d7, d7_reason=d7_ready(approval_record,wid)
        model_ok=(w.get("model_adapter_status") in ("REGISTERED","IMPLEMENTED")
                  and w.get("trainer_status") in ("IMPLEMENTED","READY")
                  and w.get("weights_status") in ("APPROVED","PASS")
                  and w.get("model_candidate_status") in ("APPROVED","PASS"))
        can_train=bool(ready_assets and d7 and model_ok)
        blockers=[]
        if not ready_assets: blockers.append("no D2-D6 approved workstream asset")
        if not d7: blockers.append(d7_reason)
        if not model_ok: blockers.append("no approved adapter/trainer/model candidate")
        contract=TOPIC_CONTRACTS.get(w.get("topic_id"),{})
        rows.append({
          "workstream_id":wid,"product_id":w.get("product_id"),"topic_id":w.get("topic_id"),
          "pipeline_family":contract.get("family","unmapped"),"evaluation_metrics":contract.get("metrics",[]),
          "candidate_asset_count":len(relevant),"D2_D6_ready_asset_count":len(ready_assets),
          "model_adapter_status":w.get("model_adapter_status"),"weights_status":w.get("weights_status"),"trainer_status":w.get("trainer_status"),
          "model_candidate_status":w.get("model_candidate_status"),"D7_status":"APPROVED" if d7 else "NOT_APPROVED",
          "training_status":"READY_FOR_EXECUTION" if can_train else "BLOCKED",
          "evaluation_status":"WAITING_FOR_TRAINED_CHECKPOINT" if can_train else "BLOCKED",
          "blockers":blockers
        })
    return {"generated_at_utc":datetime.now(timezone.utc).isoformat(),"products":6,"topics":12,
            "workstreams":len(rows),"trainable_workstreams":sum(r["training_status"]=="READY_FOR_EXECUTION" for r in rows),
            "real_training_started":False,"real_evaluation_started":False,"quarantine_root_supplied":bool(quarantine_root),"rows":rows}
def _mean(xs): return sum(xs)/len(xs) if xs else None
def evaluate_scalar_records(records, task):
    """Evaluate held-out scalar records; caller must supply untouched TEST/EXTERNAL_TEST data."""
    if not records: raise ValueError("evaluation records are empty")
    if task not in ("classification","regression"): raise ValueError("task must be classification or regression")
    if any("y_true" not in r or "y_pred" not in r for r in records): raise ValueError("every record needs y_true and y_pred")
    if task=="regression":
        errors=[float(r["y_pred"])-float(r["y_true"]) for r in records]
        return {"task":task,"n":len(records),"mae":_mean([abs(e) for e in errors]),
                "rmse":math.sqrt(_mean([e*e for e in errors])),"bias":_mean(errors),
                "warning":"generic scalar benchmark only; not perception/product validation"}
    labels=sorted({str(r["y_true"]) for r in records}|{str(r["y_pred"]) for r in records})
    correct=sum(str(r["y_true"])==str(r["y_pred"]) for r in records)
    per={}
    for label in labels:
        tp=sum(str(r["y_true"])==label and str(r["y_pred"])==label for r in records)
        fp=sum(str(r["y_true"])!=label and str(r["y_pred"])==label for r in records)
        fn=sum(str(r["y_true"])==label and str(r["y_pred"])!=label for r in records)
        precision=tp/(tp+fp) if tp+fp else 0.0
        recall=tp/(tp+fn) if tp+fn else 0.0
        per[label]={"precision":precision,"recall":recall,"f1":2*precision*recall/(precision+recall) if precision+recall else 0.0}
    return {"task":task,"n":len(records),"accuracy":correct/len(records),"per_class":per,
            "warning":"generic scalar benchmark only; not detection mAP, segmentation IoU, tracking HOTA, or product validation"}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--registry",default="tools/shared_ai_core/model_registry.json")
    p.add_argument("--assets",help="JSON array of workstream-linked asset manifests")
    p.add_argument("--quarantine-root",help="Local quarantine directory; required to verify current bytes before an asset can pass D2-D6")
    p.add_argument("--approvals",help="JSON object keyed by workstream_id with D7 approval records")
    p.add_argument("--out",default="reports/shared_ai_core/PUI89_PORTFOLIO_EXECUTION_PLAN.json")
    a=p.parse_args()
    registry=read_json(a.registry); assets=read_json(a.assets) if a.assets else []
    approvals=read_json(a.approvals) if a.approvals else {}
    plan=build_plan(registry,assets,approvals,a.quarantine_root); write_json(a.out,plan)
    print(json.dumps({k:v for k,v in plan.items() if k!="rows"},indent=2))
    return 0
if __name__=="__main__": raise SystemExit(main())
