#!/usr/bin/env python3
"""Episode-level event segment and boundary metrics for NOMAD N01."""
from __future__ import annotations
import argparse, csv, json
from collections import defaultdict
from pathlib import Path
from baseline_rules import predict_row

IGNORE={"IDLE","UNKNOWN"}

def segments(rows, label_key):
    ordered=sorted(rows,key=lambda r:float(r["timestamp_s"]))
    out=[]; current=None; start=end=None
    for row in ordered:
        label=row[label_key]
        t=float(row["timestamp_s"])
        if label in IGNORE:
            if current is not None: out.append((current,start,end)); current=None
            continue
        if label!=current:
            if current is not None: out.append((current,start,end))
            current,start,end=label,t,t
        else: end=t
    if current is not None: out.append((current,start,end))
    return out

def interval_iou(a,b,dt):
    left=max(a[1],b[1]); right=min(a[2]+dt,b[2]+dt)
    inter=max(0.0,right-left)
    union=max(a[2]+dt,b[2]+dt)-min(a[1],b[1])
    return inter/union if union>0 else 0.0

def score_event_segments(rows, split="test", sample_period_s=0.025, min_iou=0.10):
    selected=[dict(r) for r in rows if r.get("split")==split]
    if not selected: raise ValueError(f"No rows found for split={split!r}")
    episodes=defaultdict(list)
    for row in selected:
        row["_pred"]=predict_row(row)
        episodes[row["episode_id"]].append(row)
    truth=defaultdict(list); pred=defaultdict(list)
    for episode,ep_rows in episodes.items():
        for label,start,end in segments(ep_rows,"event_gt"):
            truth[label].append((episode,start,end))
        for label,start,end in segments(ep_rows,"_pred"):
            pred[label].append((episode,start,end))
    labels=sorted((set(truth)|set(pred))-IGNORE)
    result={}
    for label in labels:
        gt=truth[label]; pr=pred[label]; candidates=[]
        for pi,p in enumerate(pr):
            for gi,g in enumerate(gt):
                if p[0]!=g[0]: continue
                iou=interval_iou(p,g,sample_period_s)
                if iou>=min_iou: candidates.append((iou,pi,gi))
        candidates.sort(reverse=True)
        used_p=set(); used_g=set(); matches=[]
        for iou,pi,gi in candidates:
            if pi in used_p or gi in used_g: continue
            used_p.add(pi); used_g.add(gi)
            p,g=pr[pi],gt[gi]
            matches.append({"episode_id":g[0],"iou":iou,
                "onset_error_s":abs(p[1]-g[1]),"offset_error_s":abs(p[2]-g[2])})
        tp=len(matches); fp=len(pr)-tp; fn=len(gt)-tp
        precision=tp/(tp+fp) if tp+fp else 0.0
        recall=tp/(tp+fn) if tp+fn else 0.0
        f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
        result[label]={"ground_truth_events":len(gt),"predicted_events":len(pr),
            "tp":tp,"fp":fp,"fn":fn,"precision":precision,"recall":recall,"f1":f1,
            "onset_mae_s":sum(m["onset_error_s"] for m in matches)/tp if tp else None,
            "offset_mae_s":sum(m["offset_error_s"] for m in matches)/tp if tp else None,
            "matches":matches}
    active=[v for k,v in result.items() if k not in IGNORE]
    macro=sum(v["f1"] for v in active)/len(active) if active else 0.0
    return {"metric":"episode_grouped_event_segment_matching_v1","split":split,
        "episode_count":len(episodes),"sample_period_s":sample_period_s,
        "minimum_segment_iou":min_iou,"event_macro_f1":macro,"per_event":result,
        "matching":"Greedy maximum-IoU one-to-one matching within the same episode and event class.",
        "limitations":["Metrics inherit the synthetic generator and rule-baseline limitations.",
          "No physical validity or real-world baggage performance is established.",
          "Minimum IoU is a declared scoring convention, not a universal standard."]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--split",default="test",choices=("train","validation","test"))
    p.add_argument("--output",type=Path)
    p.add_argument("--min-iou",type=float,default=.10)
    a=p.parse_args()
    with a.input.open(newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
    result=score_event_segments(rows,a.split,min_iou=a.min_iou)
    payload=json.dumps(result,indent=2,sort_keys=True)
    if a.output:
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(payload+"\n",encoding="utf-8")
    print(payload)

if __name__=="__main__": main()
