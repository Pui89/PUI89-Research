#!/usr/bin/env python3
"""Train/evaluate a standard-library nearest-centroid baseline on PUI89 synthetic data.

This is a transparent classical ML baseline, not a deep neural network. It must
never be reported as physical validation or real-world model performance.
"""
from __future__ import annotations
import argparse, json, math, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

TARGETS = {
    "C01": "appearance_group", "C02": "visibility_state",
    "S01": "traversability", "S02": "vibration_source",
    "H01": "zone_occupied", "H02": "hazard_state",
    "N01": "handling_event", "N02": "cooling_state",
    "V01": "water_hazard", "V02": "risk_state",
    "M01": "mobility_hazard", "M02": "stability_state",
}

def flatten(value, prefix=""):
    out = {}
    if isinstance(value, bool):
        out[prefix] = float(value)
    elif isinstance(value, (int, float)) and math.isfinite(float(value)):
        out[prefix] = float(value)
    elif isinstance(value, dict):
        for k, v in value.items():
            out.update(flatten(v, f"{prefix}.{k}" if prefix else str(k)))
    elif isinstance(value, list):
        for i, v in enumerate(value):
            out.update(flatten(v, f"{prefix}[{i}]"))
    return out

def load_rows(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]

def fit_predict(rows):
    train = [r for r in rows if r["split"] == "train"]
    test = [r for r in rows if r["split"] == "test"]
    if not train or not test:
        raise ValueError("train and test splits are both required")
    feature_maps = [flatten(r["features"]) for r in rows]
    keys = sorted(set().union(*(x.keys() for x in feature_maps)))
    if not keys:
        raise ValueError("no numeric or boolean features found")
    by_id = {r["sample_id"]: x for r, x in zip(rows, feature_maps)}
    def vector(r):
        x = by_id[r["sample_id"]]
        return [x.get(k, 0.0) for k in keys]
    xtrain = [vector(r) for r in train]
    means = [sum(x[j] for x in xtrain)/len(xtrain) for j in range(len(keys))]
    stds = []
    for j, mean in enumerate(means):
        var = sum((x[j]-mean)**2 for x in xtrain)/len(xtrain)
        stds.append(math.sqrt(var) or 1.0)
    def norm(r):
        x=vector(r)
        return [(x[j]-means[j])/stds[j] for j in range(len(keys))]
    target = TARGETS[rows[0]["topic_id"]]
    def label(r):
        value=r["ground_truth"]
        if target not in value: raise ValueError(f"missing target {target}")
        return str(value[target])
    classes=sorted({label(r) for r in train})
    centroids={}
    for cls in classes:
        xs=[norm(r) for r in train if label(r)==cls]
        centroids[cls]=[sum(x[j] for x in xs)/len(xs) for j in range(len(keys))]
    predictions=[]
    for r in test:
        x=norm(r)
        pred=min(classes,key=lambda c:sum((x[j]-centroids[c][j])**2 for j in range(len(keys))))
        predictions.append((label(r),pred))
    if not predictions: raise ValueError("test split has no records")
    counts=Counter(y for y,_ in predictions)
    correct=sum(y==p for y,p in predictions)
    per_class={}
    f1s=[]
    for cls in sorted(set(y for y,_ in predictions)|set(p for _,p in predictions)):
        tp=sum(y==cls and p==cls for y,p in predictions)
        fp=sum(y!=cls and p==cls for y,p in predictions)
        fn=sum(y==cls and p!=cls for y,p in predictions)
        precision=tp/(tp+fp) if tp+fp else 0.0
        recall=tp/(tp+fn) if tp+fn else 0.0
        f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
        per_class[cls]={"support":counts.get(cls,0),"precision":round(precision,6),"recall":round(recall,6),"f1":round(f1,6)}
        f1s.append(f1)
    return {"target":target,"train_records":len(train),"test_records":len(test),
            "feature_count":len(keys),"classes_in_train":classes,
            "accuracy":round(correct/len(predictions),6),
            "macro_f1":round(sum(f1s)/len(f1s),6) if f1s else 0.0,
            "per_class":per_class,"predictions_correct":correct}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dataset-dir",default="datasets/synthetic/structured_v1")
    ap.add_argument("--output",default="reports/benchmarks/pui89_synthetic_centroid_v1.json")
    args=ap.parse_args()
    root=Path(args.dataset_dir); started=time.perf_counter()
    result={"schema_version":"1.0","created_utc":datetime.now(timezone.utc).isoformat(),
            "status":"SYNTHETIC_BASELINE_BENCHMARK","model":"standardized_nearest_centroid",
            "training":"fit class centroids on train split only","evaluation_split":"test",
            "topics":{},"limitations":["Classical ML baseline only; not a deep model.",
            "Scores measure fit to synthetic generator labels, not real-world accuracy.",
            "C02 evaluates visibility-state classification only, not 3D reconstruction.",
            "No physical validation, safety evidence or novelty claim."]}
    for topic,target in TARGETS.items():
        rows=load_rows(root/f"{topic}.jsonl")
        if not rows: raise ValueError(f"empty dataset for {topic}")
        if any(r["topic_id"]!=topic for r in rows): raise ValueError(f"topic mismatch in {topic}")
        if any(r["evidence_class"]!="SYNTHETIC_ONLY" for r in rows): raise ValueError(f"non-synthetic row in {topic}")
        groups={}
        for r in rows: groups.setdefault(r["scenario_group_id"],set()).add(r["split"])
        if any(len(v)>1 for v in groups.values()): raise ValueError(f"scenario leakage in {topic}")
        result["topics"][topic]=fit_predict(rows)
    result["duration_seconds"]=round(time.perf_counter()-started,6)
    result["status"]="COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY"
    out=Path(args.output); out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2,ensure_ascii=False))
    return 0
if __name__=="__main__": raise SystemExit(main())
