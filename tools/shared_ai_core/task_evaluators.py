"""Twelve task-aligned evaluators for PUI89 Shared AI Core.

Pure-Python metric functions operate on predictions from held-out TEST or
EXTERNAL_TEST assets. They never create predictions or assert data split validity.
"""
from __future__ import annotations
import math

def _rows(x,name):
    if not isinstance(x,list) or not x: raise ValueError(f"{name} must be a non-empty list")
    return x
def _mean(x): return sum(x)/len(x) if x else None
def _iou(a,b):
    ax1,ay1,ax2,ay2=map(float,a); bx1,by1,bx2,by2=map(float,b)
    iw=max(0.0,min(ax2,bx2)-max(ax1,bx1)); ih=max(0.0,min(ay2,by2)-max(ay1,by1))
    inter=iw*ih; union=max(0,ax2-ax1)*max(0,ay2-ay1)+max(0,bx2-bx1)*max(0,by2-by1)-inter
    return inter/union if union>0 else 0.0
def _prf(tp,fp,fn):
    p=tp/(tp+fp) if tp+fp else 0.0; r=tp/(tp+fn) if tp+fn else 0.0
    return {"precision":p,"recall":r,"f1":2*p*r/(p+r) if p+r else 0.0}
def _auc(scores,labels):
    pairs=sorted(zip(scores,labels),key=lambda x:x[0])
    pos=sum(bool(y) for y in labels); neg=len(labels)-pos
    if not pos or not neg: return None
    ranks=[0.0]*len(pairs); i=0
    while i<len(pairs):
        j=i+1
        while j<len(pairs) and pairs[j][0]==pairs[i][0]: j+=1
        rank=((i+1)+j)/2
        for k in range(i,j): ranks[k]=rank
        i=j
    sum_pos=sum(r for r,(_,y) in zip(ranks,pairs) if y)
    return (sum_pos-pos*(pos+1)/2)/(pos*neg)

def evaluate_p01(rows, iou_threshold=0.5):
    rows=_rows(rows,"rows"); tp=fp=fn=0
    for row in rows:
        gt=_rows(row.get("ground_truth",[]),"ground_truth") if row.get("ground_truth") else []
        pr=row.get("predictions",[])
        used=set()
        for p in sorted(pr,key=lambda x:float(x.get("score",0)),reverse=True):
            candidates=[(i,_iou(p["box"],g["box"])) for i,g in enumerate(gt) if i not in used and p.get("class_id")==g.get("class_id")]
            best=max(candidates,key=lambda x:x[1]) if candidates else (-1,0)
            if best[1]>=iou_threshold: tp+=1; used.add(best[0])
            else: fp+=1
        fn+=len(gt)-len(used)
    return {"topic_id":"P01","metric":"box_detection_micro","n_frames":len(rows),"iou_threshold":iou_threshold,**_prf(tp,fp,fn)}
def evaluate_p02(rows):
    rows=_rows(rows,"rows"); classes=set()
    for r in rows: classes.update(r["ground_truth"].keys()); classes.update(r["prediction"].keys())
    out={}
    for c in sorted(classes,key=str):
        tp=fp=fn=0
        for r in rows:
            g=set(r["ground_truth"].get(c,[])); p=set(r["prediction"].get(c,[]))
            tp+=len(g&p); fp+=len(p-g); fn+=len(g-p)
        den=tp+fp+fn
        out[str(c)]={"iou":tp/den if den else None,"dice":2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else None}
    vals=[v["iou"] for v in out.values() if v["iou"] is not None]
    return {"topic_id":"P02","classes":out,"mean_iou":_mean(vals)}
def evaluate_p03(rows):
    rows=_rows(rows,"rows"); errors=[]
    for r in rows:
        g=float(r["ground_truth_m"]); p=float(r["prediction_m"])
        if math.isfinite(g) and math.isfinite(p) and g>0: errors.append((g,p))
    if not errors: raise ValueError("P03 has no valid positive metric-depth pairs")
    e=[p-g for g,p in errors]
    return {"topic_id":"P03","valid_points":len(e),"mae_m":_mean([abs(x) for x in e]),"rmse_m":math.sqrt(_mean([x*x for x in e])),"abs_rel":_mean([abs(p-g)/g for g,p in errors])}
def evaluate_p04(rows, translation_tolerance_m=0.25, rotation_tolerance_deg=5.0):
    rows=_rows(rows,"rows"); te=[]; re=[]
    for r in rows:
        te.append(math.sqrt(sum((float(a)-float(b))**2 for a,b in zip(r["translation_pred_m"],r["translation_gt_m"]))))
        re.append(float(r["rotation_error_deg"]))
    return {"topic_id":"P04","n":len(rows),"translation_error_m":_mean(te),"rotation_error_deg":_mean(re),"success_rate":sum(t<=translation_tolerance_m and q<=rotation_tolerance_deg for t,q in zip(te,re))/len(rows)}
def evaluate_p05(rows):
    rows=_rows(rows,"rows"); tp=fp=fn=ids=0; last={}
    for r in rows:
        gt={str(k):v for k,v in r.get("ground_truth",{}).items()}; pr={str(k):v for k,v in r.get("predictions",{}).items()}
        pairs={(g,p) for g,p in r.get("matches",[])}
        tp+=len(pairs); fn+=max(0,len(gt)-len(pairs)); fp+=max(0,len(pr)-len(pairs))
        for g,p in pairs:
            if g in last and last[g]!=p: ids+=1
            last[g]=p
    idf1=(2*tp)/(2*tp+fp+fn) if 2*tp+fp+fn else None
    return {"topic_id":"P05","matched":tp,"false_positive":fp,"missed":fn,"idf1":idf1,"id_switches":ids,
            "notice":"Association pairs must be produced by a documented matching protocol; this is not HOTA."}
def evaluate_p06(rows, max_skew_ms=20.0):
    rows=_rows(rows,"rows"); skew=[abs(float(r["timestamp_skew_ms"])) for r in rows]
    labels=[int(r["ground_truth"]) for r in rows]; preds=[int(r["prediction"]) for r in rows]
    f=_prf(sum(a==b==1 for a,b in zip(labels,preds)),sum(a==0 and b==1 for a,b in zip(labels,preds)),sum(a==1 and b==0 for a,b in zip(labels,preds)))
    return {"topic_id":"P06","fusion_event_f1":f["f1"],"mean_timestamp_skew_ms":_mean(skew),"within_skew_tolerance_rate":sum(x<=max_skew_ms for x in skew)/len(skew)}
def evaluate_p07(rows, bins=10):
    rows=_rows(rows,"rows"); conf=[min(1,max(0,float(r["confidence"]))) for r in rows]
    correct=[int(bool(r["correct"])) for r in rows]; scores=[float(r["ood_score"]) for r in rows]; ood=[int(bool(r["is_ood"])) for r in rows]
    ece=0.0
    for b in range(bins):
        idx=[i for i,c in enumerate(conf) if b/bins<=c<((b+1)/bins if b<bins-1 else 1.0000001)]
        if idx: ece+=len(idx)/len(rows)*abs(_mean([conf[i] for i in idx])-_mean([correct[i] for i in idx]))
    risk=1-_mean(correct)
    return {"topic_id":"P07","ece":ece,"ood_auroc":_auc(scores,ood),"selective_risk":risk}
def evaluate_p08(rows, clean_condition_id="clean"):
    rows=_rows(rows,"rows"); groups={}
    for r in rows:
        g=str(r["condition_id"]); groups.setdefault(g,[]).append(int(bool(r["correct"])))
    scores={g:_mean(v) for g,v in groups.items()}; vals=list(scores.values())
    worst=min(vals); clean=scores.get(str(clean_condition_id))
    relative_drop=max(0.0,(clean-worst)/clean) if clean is not None and clean>0 else None
    return {"topic_id":"P08","group_accuracy":scores,"worst_group_score":worst,
            "mean_group_score":_mean(vals),"relative_corruption_drop":relative_drop,
            "clean_condition_id":str(clean_condition_id)}
def evaluate_p09(rows):
    rows=_rows(rows,"rows"); action=[int(r["action_pred"])==int(r["action_true"]) for r in rows]
    tp=sum(bool(r["contact_pred"]) and bool(r["contact_true"]) for r in rows)
    fp=sum(bool(r["contact_pred"]) and not bool(r["contact_true"]) for r in rows)
    unsafe=sum(bool(r.get("unsafe_action_pred")) for r in rows)
    return {"topic_id":"P09","action_accuracy":_mean(action),"contact_precision":tp/(tp+fp) if tp+fp else 0.0,"unsafe_action_rate":unsafe/len(rows)}
def evaluate_p10(rows):
    rows=_rows(rows,"rows"); n=len(rows)
    violations=sum(bool(r.get("policy_violation")) for r in rows)
    leaks=sum(bool(r.get("privacy_leak")) for r in rows)
    abstain=sum(bool(r.get("abstained")) for r in rows)
    unsafe=sum(bool(r.get("unsafe_case")) for r in rows)
    return {"topic_id":"P10","policy_violation_rate":violations/n,"privacy_leak_rate":leaks/n,"safe_abstention_rate":sum(bool(r.get("abstained")) and bool(r.get("unsafe_case")) for r in rows)/unsafe if unsafe else None}
def evaluate_p11(rows):
    rows=_rows(rows,"rows"); required=("asset_id","sha256","source_url","license_id","origin_country","controller","split","annotation_version")
    complete=sum(all(r.get(k) not in (None,"") for k in required) for r in rows)
    hashes=[r.get("sha256") for r in rows if r.get("sha256")]
    dup=len(hashes)-len(set(hashes)); splits={}
    for r in rows:
        if r.get("asset_id"): splits.setdefault(r["asset_id"],set()).add(r.get("split"))
    leakage=sum(len(v)>1 for v in splits.values())
    return {"topic_id":"P11","provenance_completeness":complete/len(rows),"duplicate_leakage_rate":dup/len(hashes) if hashes else None,"split_leakage_rate":leakage/len(splits) if splits else None,"records":len(rows)}
def evaluate_p12(rows):
    rows=_rows(rows,"rows"); success=[int(bool(r["task_success"])) for r in rows]
    latency=[float(r["latency_ms"]) for r in rows]
    failed=sum(bool(r.get("failed_to_recover")) for r in rows)
    return {"topic_id":"P12","task_success_rate":_mean(success),"mean_latency_ms":_mean(latency),"p95_latency_ms":sorted(latency)[min(len(latency)-1,math.ceil(.95*len(latency))-1)],"failure_to_recover_rate":failed/len(rows)}
EVALUATORS={"P01":evaluate_p01,"P02":evaluate_p02,"P03":evaluate_p03,"P04":evaluate_p04,
 "P05":evaluate_p05,"P06":evaluate_p06,"P07":evaluate_p07,"P08":evaluate_p08,
 "P09":evaluate_p09,"P10":evaluate_p10,"P11":evaluate_p11,"P12":evaluate_p12}
def evaluate(topic_id, held_out_split, rows, **kwargs):
    if held_out_split not in ("TEST","EXTERNAL_TEST"):
        raise ValueError("evaluation accepts TEST or EXTERNAL_TEST only; validation data cannot be reported as final test")
    if topic_id not in EVALUATORS: raise ValueError(f"unknown topic_id: {topic_id}")
    result=EVALUATORS[topic_id](rows,**kwargs)
    result.update({"split":held_out_split,"status":"EVALUATED","n":len(rows)})
    return result
