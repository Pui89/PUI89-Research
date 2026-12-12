"""Dependency-free synthetic baseline trainer used only to test P01-P12 plumbing.

This module consumes generated numeric vectors only. It is not a raw-perception model,
does not load pretrained weights, and must never be reported as product validation.
"""
from __future__ import annotations
import math
from collections import defaultdict

def validate_sample(row, index, workstream_id):
    errors=[]
    if not isinstance(row,dict): return [f"row {index}: sample must be an object"]
    for field in ("sample_id","group_id","split","feature_vector","target","workstream_id"):
        if field not in row: errors.append(f"row {index}: missing {field}")
    if errors: return errors
    if row["workstream_id"] != workstream_id: errors.append(f"row {index}: workstream mismatch")
    if row["split"] not in {"train","validation","test"}: errors.append(f"row {index}: invalid split")
    vector=row["feature_vector"]
    if not isinstance(vector,list) or not vector: errors.append(f"row {index}: feature_vector must be nonempty")
    else:
        for value in vector:
            if not isinstance(value,(int,float)) or not math.isfinite(value):
                errors.append(f"row {index}: feature_vector values must be finite numbers")
                break
    if row["target"] is None: errors.append(f"row {index}: target is required")
    if not row["group_id"]: errors.append(f"row {index}: group_id is required")
    return errors

def _partition(rows):
    result={name:[] for name in ("train","validation","test")}
    for row in rows:
        if row["split"] not in result: raise ValueError(f"invalid split: {row['split']}")
        result[row["split"]].append(row)
    if any(not result[name] for name in result): raise ValueError("train, validation and test splits must all be nonempty")
    return result

def _classification(rows, model):
    labels=sorted(model)
    correct=0
    confusion={label:{pred:0 for pred in labels} for label in labels}
    for row in rows:
        vector=row["feature_vector"]
        pred=min(labels,key=lambda label:sum((a-b)**2 for a,b in zip(vector,model[label])))
        actual=row["target"]
        if actual not in confusion: raise ValueError(f"unseen class label: {actual}")
        confusion[actual][pred]+=1
        correct+=int(pred==actual)
    n=len(rows)
    recalls=[]
    for label in labels:
        support=sum(confusion[label].values())
        recalls.append(confusion[label][label]/support if support else 0.0)
    return {"n":n,"accuracy":correct/n,"macro_recall":sum(recalls)/len(recalls),"confusion_matrix":confusion}

def _fit_classifier(train):
    sums=defaultdict(list)
    for row in train: sums[row["target"]].append(row["feature_vector"])
    model={}
    for label,vectors in sums.items():
        width=len(vectors[0])
        if any(len(v)!=width for v in vectors): raise ValueError("inconsistent feature dimensions")
        model[label]=[sum(v[i] for v in vectors)/len(vectors) for i in range(width)]
    if len(model)<2: raise ValueError("classification smoke requires at least two classes")
    return model

def _fit_regressor(train, seed):
    width=len(train[0]["feature_vector"])
    if any(len(r["feature_vector"])!=width for r in train): raise ValueError("inconsistent feature dimensions")
    weights=[0.0]*(width+1)
    x=[[1.0]+[float(v) for v in r["feature_vector"]] for r in train]
    y=[float(r["target"]) for r in train]
    rate=0.04
    for _ in range(1200):
        grad=[0.0]*len(weights)
        for xi,yi in zip(x,y):
            err=sum(w*v for w,v in zip(weights,xi))-yi
            for j,v in enumerate(xi): grad[j]+=err*v
        scale=2.0/len(x)
        weights=[w-rate*scale*g for w,g in zip(weights,grad)]
    return weights

def _regression_metrics(rows,weights):
    actual=[float(r["target"]) for r in rows]
    pred=[weights[0]+sum(w*float(x) for w,x in zip(weights[1:],r["feature_vector"])) for r in rows]
    errors=[p-y for p,y in zip(pred,actual)]
    mae=sum(abs(e) for e in errors)/len(errors)
    rmse=math.sqrt(sum(e*e for e in errors)/len(errors))
    mean=sum(actual)/len(actual)
    denom=sum((y-mean)**2 for y in actual)
    r2=1.0-sum(e*e for e in errors)/denom if denom else 0.0
    return {"n":len(rows),"mae":mae,"rmse":rmse,"r2":r2}

def run_training(rows, mode, target_key, seed=89):
    parts=_partition(rows)
    if mode=="classification":
        model=_fit_classifier(parts["train"])
        metrics={name:_classification(values,model) for name,values in parts.items()}
        artifact={"model_type":"synthetic-nearest-centroid","labels":sorted(model),"centroids":model,"seed":seed}
    elif mode=="regression":
        weights=_fit_regressor(parts["train"],seed)
        metrics={name:_regression_metrics(values,weights) for name,values in parts.items()}
        artifact={"model_type":"synthetic-linear-regression","weights":weights,"seed":seed}
    else:
        raise ValueError(f"unsupported synthetic smoke mode: {mode}")
    return artifact,metrics
