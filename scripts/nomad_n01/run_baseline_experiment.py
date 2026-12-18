#!/usr/bin/env python3
"""Episode-grouped baseline experiment for PUI89 AI NOMAD N01.
Uses inertial channels only; excludes labels, IDs, timestamps and scripted contact proxies.
Requires scikit-learn. No dependency installation is performed.
"""
from __future__ import annotations
import argparse, csv, json, math, random, statistics
from collections import Counter, defaultdict
from pathlib import Path

CHANNELS = ("accel_x_mps2","accel_y_mps2","accel_z_mps2",
            "gyro_x_rps","gyro_y_rps","gyro_z_rps")

def read_episode(path):
    with Path(path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def features(rows):
    out=[]
    for ch in CHANNELS:
        vals=[]
        for r in rows:
            try:
                x=float(r[ch])
                if math.isfinite(x): vals.append(x)
            except (ValueError, TypeError, KeyError): pass
        miss=1-len(vals)/max(1,len(rows))
        if vals:
            mean=statistics.fmean(vals)
            sd=statistics.pstdev(vals) if len(vals)>1 else 0.0
            rms=math.sqrt(statistics.fmean(x*x for x in vals))
            out.extend([mean,sd,min(vals),max(vals),rms,miss])
        else: out.extend([float("nan")]*5+[1.0])
    return out

def windows(rows, nwin, nhop):
    out=[]
    for start in range(0,max(0,len(rows)-nwin+1),nhop):
        part=rows[start:start+nwin]
        counts=Counter(r["event_label"] for r in part)
        label,count=counts.most_common(1)[0]
        if label=="UNKNOWN" or count/len(part)<0.80: continue
        out.append((features(part),label))
    return out

def macro_f1(y,pred,labels):
    vals=[]
    for c in labels:
        tp=sum(a==c and b==c for a,b in zip(y,pred))
        fp=sum(a!=c and b==c for a,b in zip(y,pred))
        fn=sum(a==c and b!=c for a,b in zip(y,pred))
        pr=tp/(tp+fp) if tp+fp else 0.0
        re=tp/(tp+fn) if tp+fn else 0.0
        vals.append(2*pr*re/(pr+re) if pr+re else 0.0)
    return sum(vals)/len(vals) if vals else 0.0

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--dataset-dir",required=True)
    ap.add_argument("--window-seconds",type=float,default=1.0)
    ap.add_argument("--hop-seconds",type=float,default=0.25)
    ap.add_argument("--bootstrap",type=int,default=500)
    ap.add_argument("--seed",type=int,default=8901)
    ap.add_argument("--output",default="n01_baseline_results.json")
    a=ap.parse_args()
    try:
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.dummy import DummyClassifier
        from sklearn.impute import SimpleImputer
        from sklearn.pipeline import make_pipeline
        from sklearn.metrics import accuracy_score,confusion_matrix
    except ImportError as e:
        raise SystemExit("scikit-learn is required; install it in your own environment.") from e
    root=Path(a.dataset_dir)
    manifest=json.loads((root/"manifest.json").read_text(encoding="utf-8"))
    rate=int(manifest["sample_rate_hz"])
    nw=max(2,round(a.window_seconds*rate)); nh=max(1,round(a.hop_seconds*rate))
    splits=manifest["split_by_episode"]
    data=defaultdict(lambda: ([],[],[]))
    for eid,split in splits.items():
        for x,y in windows(read_episode(root/"episodes"/(eid+".csv")),nw,nh):
            data[split][0].append(x); data[split][1].append(y); data[split][2].append(eid)
    Xtr,ytr,_=data["train"]; Xv,yv,_=data["validation"]; Xt,yt,groups=data["test"]
    if not Xtr or not Xv or not Xt:
        raise SystemExit("A split has no eligible windows; increase episode count or inspect labels.")
    labels=sorted(set(ytr)|set(yv)|set(yt))
    rf=make_pipeline(SimpleImputer(strategy="median"),
        RandomForestClassifier(n_estimators=300,class_weight="balanced_subsample",
                               min_samples_leaf=2,random_state=a.seed,n_jobs=-1))
    dummy=make_pipeline(SimpleImputer(strategy="median"),DummyClassifier(strategy="most_frequent"))
    rf.fit(Xtr,ytr); dummy.fit(Xtr,ytr)
    pv=rf.predict(Xv); pt=rf.predict(Xt); pd=dummy.predict(Xt)
    grouped=defaultdict(lambda:([],[]))
    for y,p,g in zip(yt,pt,groups):
        grouped[g][0].append(y); grouped[g][1].append(p)
    ids=sorted(grouped); rng=random.Random(a.seed); boots=[]
    for _ in range(max(0,a.bootstrap)):
        if len(ids)<2: break
        sample=[rng.choice(ids) for _ in ids]
        by=[v for e in sample for v in grouped[e][0]]
        bp=[v for e in sample for v in grouped[e][1]]
        boots.append(macro_f1(by,bp,labels))
    boots.sort()
    ci=[boots[int(.025*(len(boots)-1))],boots[int(.975*(len(boots)-1))]] if boots else None
    result={
      "status":"EXECUTED_SYNTHETIC_BASELINE_ONLY",
      "dataset":manifest.get("dataset_name"),"generator_version":manifest.get("generator_version"),
      "seed":a.seed,"sample_rate_hz":rate,"window_seconds":a.window_seconds,"hop_seconds":a.hop_seconds,
      "features":list(CHANNELS),
      "excluded_fields":["event_label","episode_id","timestamp_s","contact_flag","impact_impulse_proxy_ns"],
      "window_rule":"dominant label >=80%; UNKNOWN and ambiguous windows excluded",
      "split_rule":"whole-episode train/validation/test from generator manifest",
      "episode_counts":{k:len(set(v[2])) for k,v in data.items()},
      "window_counts":{k:len(v[1]) for k,v in data.items()},
      "labels":labels,
      "random_forest":{"validation_macro_f1":macro_f1(yv,pv,labels),
        "test_accuracy":accuracy_score(yt,pt),"test_macro_f1":macro_f1(yt,pt,labels),
        "episode_cluster_bootstrap_95pct_ci_macro_f1":ci,
        "confusion_matrix":confusion_matrix(yt,pt,labels=labels).tolist()},
      "dummy_most_frequent":{"test_accuracy":accuracy_score(yt,pd),"test_macro_f1":macro_f1(yt,pd,labels)},
      "limitations":["Kinematic synthetic data only; not validated physics or real sensor data.",
        "Window classification is not complete event-boundary reconstruction.",
        "Payload/orientation/clock drift/asynchronous sampling robustness is not tested by this runner.",
        "One seed and fixed settings are a smoke baseline, not publication-grade evidence.",
        "No test-set tuning is performed."]
    }
    Path(a.output).write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps(result,indent=2))

if __name__=="__main__": main()
