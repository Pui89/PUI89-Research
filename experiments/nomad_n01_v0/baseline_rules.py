#!/usr/bin/env python3
"""Transparent per-sample rule baseline for NOMAD N01 synthetic telemetry.

This is a deliberately simple comparison baseline, not a learned model or a
validated luggage event detector. It never reads event labels to predict.
"""
from __future__ import annotations
import argparse, csv, json, math
from collections import Counter, defaultdict
from pathlib import Path

def number(row,key,default=0.0):
    value=row.get(key,"")
    try: return float(value) if value not in ("",None) else default
    except (TypeError,ValueError): return default

def predict_row(row):
    imu_valid=str(row.get("imu_valid","0"))=="1"
    contact_valid=str(row.get("contact_valid","0"))=="1"
    if not imu_valid and not contact_valid: return "UNKNOWN"
    ax,ay=number(row,"ax_m_s2"),number(row,"ay_m_s2")
    az=number(row,"az_m_s2")-9.80665 if imu_valid else 0.0
    gx,gy,gz=(number(row,k) for k in ("gx_rad_s","gy_rad_s","gz_rad_s")) if imu_valid else (0.,0.,0.)
    dynamic=math.sqrt(ax*ax+ay*ay+az*az)
    angular=math.sqrt(gx*gx+gy*gy+gz*gz)
    force=number(row,"contact_force_n") if contact_valid else 0.0
    wheel=number(row,"wheel_speed_m_s") if imu_valid else 0.0
    # Ordered thresholds are fixed before evaluation; no labels or time are read.
    if (contact_valid and force>=12.0) or (imu_valid and dynamic>=3.5): return "IMPACT"
    if contact_valid and force>=5.0: return "STACKING_CONTACT"
    if imu_valid and az<=-0.22 and contact_valid and force>=1.0: return "SET_DOWN"
    if imu_valid and (az>=0.22 or angular>=0.10): return "LIFTING"
    if imu_valid and dynamic>=0.16 and wheel<=0.10: return "VIBRATION"
    if imu_valid and wheel>0.10: return "ROLLING"
    return "IDLE"

def score(rows, split="test"):
    selected=[r for r in rows if r.get("split")==split]
    if not selected: raise ValueError(f"No rows found for split={split!r}")
    confusion=defaultdict(Counter)
    for row in selected: confusion[row["event_gt"]][predict_row(row)]+=1
    labels=sorted(set(r["event_gt"] for r in selected))
    per_class={}; f1s=[]; total=len(selected); correct=0
    for label in labels:
        tp=confusion[label][label]
        fp=sum(confusion[other][label] for other in labels if other!=label)
        fn=sum(confusion[label].values())-tp
        precision=tp/(tp+fp) if tp+fp else 0.0
        recall=tp/(tp+fn) if tp+fn else 0.0
        f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
        per_class[label]={"precision":precision,"recall":recall,"f1":f1,"support":tp+fn}
        f1s.append(f1); correct+=tp
    return {"baseline":"ordered_handwritten_threshold_rules_v1","split":split,
      "rows":total,"accuracy":correct/total,"macro_f1":sum(f1s)/len(f1s) if f1s else 0.0,
      "per_class":per_class,
      "unknown_prediction_rows":sum(confusion[t]["UNKNOWN"] for t in labels),
      "confusion_matrix":{k:dict(v) for k,v in confusion.items()},
      "limitations":["Per-sample rules; no temporal smoothing or event-boundary reconstruction.",
        "Thresholds are provisional and must be frozen using train/validation only.",
        "Synthetic generator validity is not established; metrics are not real-world performance."]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--split",default="test",choices=("train","validation","test"))
    p.add_argument("--output",type=Path,default=None)
    a=p.parse_args()
    with a.input.open(newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    result=score(rows,a.split); payload=json.dumps(result,indent=2,sort_keys=True)
    if a.output:
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(payload+"\n",encoding="utf-8")
    print(payload)

if __name__=="__main__": main()
