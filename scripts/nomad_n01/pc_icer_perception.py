#!/usr/bin/env python3
"""Deterministic physics-grounded interaction-state perception prototype."""
from __future__ import annotations
import argparse,csv,json,math
from pathlib import Path
STATES=("SUPPORTED_REST","SUPPORTED_MOTION","LIFTED_OR_AIRBORNE","TIPPING_OR_ROTATING","IMPACT_CONTACT","UNKNOWN")
def val(r,k):
    try:
        x=float(r[k]); return x if math.isfinite(x) else None
    except (KeyError,TypeError,ValueError): return None
def infer_state(r,t):
    v=val(r,"sensor_valid"); c=val(r,"contact"); n=val(r,"normal_force_n")
    vz=val(r,"vz_mps"); sp=val(r,"speed_mps"); pitch=val(r,"pitch_rate_rps"); acc=val(r,"accel_norm_mps2")
    if v is None or v<.5 or None in (c,n,vz,sp,pitch,acc): return "UNKNOWN",0.0,["missing_or_invalid_observation"]
    if c>=.5 and n>=t["impact_force_n"]: return "IMPACT_CONTACT",.95,["contact","high_normal_force"]
    if c<.5 and (abs(vz)>=t["airborne_vz_mps"] or acc<t["low_g_mps2"]): return "LIFTED_OR_AIRBORNE",.85,["no_contact","vertical_motion_or_low_g"]
    if c>=.5 and abs(pitch)>=t["pitch_rate_rps"]: return "TIPPING_OR_ROTATING",.8,["contact","high_pitch_rate"]
    if c>=.5 and sp>=t["motion_speed_mps"]: return "SUPPORTED_MOTION",.8,["contact","translational_motion"]
    if c>=.5 and sp<t["motion_speed_mps"] and abs(pitch)<t["pitch_rate_rps"]: return "SUPPORTED_REST",.75,["contact","low_motion"]
    return "UNKNOWN",0.0,["conflicting_or_unresolved_evidence"]
def attribute(r,state,t):
    ext=val(r,"external_force_norm_n"); normal=val(r,"normal_force_n"); contact=val(r,"contact")
    if state=="UNKNOWN" or None in (ext,normal,contact): return "UNKNOWN",0.0,["insufficient_evidence"]
    if state=="IMPACT_CONTACT":
        if ext>=t["external_force_n"]: return "EXTERNAL_HANDLING_OR_COLLISION_SUPPORTED",.7,["external_force","contact_impulse"]
        return "CONTACT_IMPACT_CAUSE_UNRESOLVED",.45,["contact_impulse_without_measured_external_force"]
    if state=="LIFTED_OR_AIRBORNE" and ext>=t["external_force_n"]: return "APPLIED_HANDLING_FORCE_SUPPORTED",.7,["external_force","loss_of_contact"]
    if state in ("SUPPORTED_MOTION","TIPPING_OR_ROTATING") and ext>=t["external_force_n"]: return "APPLIED_HANDLING_FORCE_SUPPORTED",.65,["external_force","motion_state"]
    if state=="SUPPORTED_REST": return "NO_MAJOR_INTERACTION_EVIDENCE",.65,["supported_low_motion"]
    return "UNKNOWN",0.0,["cause_not_identifiable"]
def process(rows,thresholds=None,min_confidence=.6):
    t={"impact_force_n":18.,"airborne_vz_mps":.45,"low_g_mps2":5.,"pitch_rate_rps":.65,"motion_speed_mps":.12,"external_force_n":4.}
    if thresholds:t.update(thresholds)
    out=[]
    for i,r in enumerate(rows):
        s,sc,se=infer_state(r,t); c,cc,ce=attribute(r,s,t)
        out.append({"sample_index":i,"time_s":val(r,"time_s"),
         "interaction_state":s if sc>=min_confidence else "UNKNOWN","rule_margin_score":round(sc,4),
         "cause_hypothesis":c if cc>=min_confidence else "UNKNOWN","cause_rule_score":round(cc,4),
         "state_evidence":";".join(se),"cause_evidence":";".join(ce)})
    return out
def segments(ps):
    if not ps:return []
    out=[]; start=0; state=ps[0]["interaction_state"]
    for i,p in enumerate(ps[1:],1):
        if p["interaction_state"]!=state:
            out.append({"state":state,"start_index":start,"end_index":i-1,"start_time_s":ps[start]["time_s"],"end_time_s":ps[i-1]["time_s"]})
            start=i;state=p["interaction_state"]
    out.append({"state":state,"start_index":start,"end_index":len(ps)-1,"start_time_s":ps[start]["time_s"],"end_time_s":ps[-1]["time_s"]})
    return out
def main():
    p=argparse.ArgumentParser();p.add_argument("--input",required=True);p.add_argument("--output",default="n01_pc_icer_predictions.csv");p.add_argument("--segments",default="n01_pc_icer_segments.json");p.add_argument("--min-confidence",type=float,default=.6);a=p.parse_args()
    with Path(a.input).open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
    pred=process(rows,min_confidence=a.min_confidence)
    if pred:
        with Path(a.output).open("w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(pred[0]));w.writeheader();w.writerows(pred)
    Path(a.segments).write_text(json.dumps(segments(pred),indent=2),encoding="utf-8")
    print(json.dumps({"input_rows":len(rows),"output_rows":len(pred),"unknown_count":sum(x["interaction_state"]=="UNKNOWN" for x in pred),"status":"RULE_BASELINE_NOT_VALIDATED_AI"},indent=2))
if __name__=="__main__":main()
