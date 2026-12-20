#!/usr/bin/env python3
"""Fail-closed portfolio planner and evaluation utility for PUI89 Shared AI Core.

This creates a 6 x 12 execution plan. It never downloads data, fetches weights,
starts training, or treats a candidate as approved. Real execution requires
explicit per-workstream D7 approval and locally verified D2-D6 asset manifests.
"""
from __future__ import annotations
import argparse, json, math
from datetime import datetime, timezone
from pathlib import Path
from tools.shared_ai_core.asset_intake import validate_training_asset

TOPIC_CONTRACTS = {
 "P01": {"family":"detection", "metrics":["precision","recall","f1","map50"], "unit":"object/frame"},
 "P02": {"family":"segmentation", "metrics":["mean_iou","dice","boundary_f1"], "unit":"pixel/instance"},
 "P03": {"family":"metric_3d", "metrics":["mae_m","rmse_m","abs_rel"], "unit":"metres"},
 "P04": {"family":"localization", "metrics":["translation_error_m","rotation_error_deg","success_rate"], "unit":"pose/trajectory"},
 "P05": {"family":"temporal_tracking", "metrics":["idf1","hota","id_switches"], "unit":"track/sequence"},
 "P06": {"family":"sensor_fusion", "metrics":["fusion_f1","timestamp_skew_ms","calibration_error"], "unit":"synchronized sensor event"},
 "P07": {"family":"uncertainty_ood", "metrics":["ece","ood_auroc","selective_risk"], "unit":"prediction/confidence"},
 "P08": {"family":"robustness", "metrics":["worst_group_score","relative_corruption_drop","failure_rate"], "unit":"condition/domain"},
 "P09": {"family":"physical_interaction", "metrics":["action_f1","contact_precision","unsafe_action_rate"], "unit":"action/event"},
 "P10": {"family":"safety_privacy", "metrics":["policy_violation_rate","privacy_leak_rate","safe_abstention_rate"], "unit":"policy event"},
 "P11": {"family":"data_integrity", "metrics":["provenance_completeness","duplicate_leakage_rate","split_leakage_rate"], "unit":"asset/sequence"},
 "P12": {"family":"system_outcomes", "metrics":["task_success_rate","latency_ms","failure_to_recover_rate"], "unit":"end-to-end task"},
}
CANONICAL_TOPIC_CONTRACTS = {
 "C01":{"family":"appearance_classification","metrics":["macro_f1","balanced_accuracy","calibration","risk_coverage"],"unit":"coconut instance/view"},
 "C02":{"family":"3d_localization","metrics":["centre_error_m","range_mae_m","interval_coverage"],"unit":"3D target"},
 "S01":{"family":"terrain_traversability","metrics":["false_safe_rate","macro_f1","ece","risk_coverage"],"unit":"terrain patch/robot configuration"},
 "S02":{"family":"vibration_source_attribution","metrics":["source_macro_f1","event_auprc","false_attribution_rate"],"unit":"vibration episode"},
 "H01":{"family":"identity_free_occupancy","metrics":["occupancy_iou","privacy_leak_rate","cross_session_linkability"],"unit":"room/time window"},
 "H02":{"family":"home_hazard_evidence","metrics":["hazard_auprc","false_safe_rate","unknown_coverage","risk_coverage"],"unit":"home hazard episode"},
 "N01":{"family":"luggage_handling_events","metrics":["event_macro_f1","boundary_error_s","impact_exposure_error"],"unit":"luggage handling episode"},
 "N02":{"family":"thermal_residual_diagnosis_control","metrics":["residual_auprc","diagnosis_delay_s","temperature_mae_c","fan_energy_wh","thermal_constraint_violations"],"unit":"thermal episode"},
 "V01":{"family":"vehicle_road_water_hazards","metrics":["hazard_auprc","geometry_error","risk_coverage"],"unit":"vehicle scene"},
 "V02":{"family":"asynchronous_vehicle_risk","metrics":["risk_auprc","false_safe_rate","abstention_coverage","event_time_error_ms"],"unit":"vehicle event"},
 "M01":{"family":"rider_view_flood_depth","metrics":["depth_mae_mm","depth_rmse_mm","false_safe_rate","interval_coverage"],"unit":"road sample"},
 "M02":{"family":"two_wheel_stability_fault_attribution","metrics":["anomaly_auprc","detection_lead_time_s","false_alarm_rate","risk_coverage"],"unit":"two-wheel episode"},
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
        topic_id=w.get("topic_id")\n        contract=CANONICAL_TOPIC_CONTRACTS.get(topic_id) or TOPIC_CONTRACTS.get(w.get("pipeline_contract_id") or w.get("legacy_pipeline_id") or topic_id,{})\n        contract_kind="CANONICAL_RESEARCH_TOPIC" if topic_id in CANONICAL_TOPIC_CONTRACTS else ("LEGACY_GENERIC_PIPELINE_ARCHETYPE" if topic_id in TOPIC_CONTRACTS else "UNMAPPED")
        rows.append({
          "workstream_id":wid,"product_id":w.get("product_id"),"topic_id":w.get("topic_id"),
          "pipeline_family":contract.get("family","unmapped"),"evaluation_metrics":contract.get("metrics",[]),"topic_contract_kind":contract_kind,
          "candidate_asset_count":len(relevant),"D2_D6_ready_asset_count":len(ready_assets),
          "model_adapter_status":w.get("model_adapter_status"),"weights_status":w.get("weights_status"),"trainer_status":w.get("trainer_status"),
          "model_candidate_status":w.get("model_candidate_status"),"D7_status":"APPROVED" if d7 else "NOT_APPROVED",
          "training_status":"READY_FOR_EXECUTION" if can_train else "BLOCKED",
          "evaluation_status":"WAITING_FOR_TRAINED_CHECKPOINT" if can_train else "BLOCKED",
          "blockers":blockers
        })
    return {"generated_at_utc":datetime.now(timezone.utc).isoformat(),"products":6,"topics":12,
            "workstreams":len(rows),"canonical_topic_contracts":len(CANONICAL_TOPIC_CONTRACTS),"legacy_generic_pipeline_contracts":len(TOPIC_CONTRACTS),"trainable_workstreams":sum(r["training_status"]=="READY_FOR_EXECUTION" for r in rows),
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
