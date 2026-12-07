#!/usr/bin/env python3
"""Local, dependency-free PUI89 feature-vector baseline trainer.

This is a tabular/feature-vector research baseline, NOT an image/video encoder,
object detector, robotics controller, or product-ready perception system.
Every sample must carry explicit, passing rights/provenance/privacy metadata.
"""
import argparse
import json
import math
import random
import sys
from pathlib import Path

PASS = {"pass", "approved", "verified"}
UNKNOWN = {"", "unknown", "not disclosed", "n/a", "tbd"}
CHINA = ("china", "prc", "people's republic of china", "mainland china")

def validate_sample(row, line_no, workstream_id):
    errors = []
    if not isinstance(row, dict):
        return [f"line {line_no}: sample must be an object"]
    required = ("sample_id","workstream_id","group_id","split","commercial_training",
                "rights_review","provenance_review","china_control_review","privacy_review",
                "origin_country","beneficial_owner_country","processing_country",
                "feature_vector","target")
    for key in required:
        if key not in row or row[key] in (None, ""):
            errors.append(f"line {line_no}: missing {key}")
    if errors:
        return errors
    if row["workstream_id"] != workstream_id:
        errors.append(f"line {line_no}: wrong workstream_id")
    if row["commercial_training"] is not True:
        errors.append(f"line {line_no}: commercial_training must be true")
    for key in ("rights_review","provenance_review","china_control_review","privacy_review"):
        if str(row[key]).strip().lower() not in PASS:
            errors.append(f"line {line_no}: {key} is not PASS")
    for key in ("origin_country","beneficial_owner_country","processing_country"):
        value = str(row[key]).strip().lower()
        if value in UNKNOWN:
            errors.append(f"line {line_no}: unresolved {key}")
        if any(token in value for token in CHINA):
            errors.append(f"line {line_no}: prohibited China value in {key}")
    if row["split"] not in ("train","validation","test"):
        errors.append(f"line {line_no}: invalid split")
    vector = row["feature_vector"]
    if not isinstance(vector, list) or not vector:
        errors.append(f"line {line_no}: feature_vector must be a non-empty numeric array")
    else:
        for value in vector:
            if isinstance(value, bool) or not isinstance(value, (int,float)) or not math.isfinite(value):
                errors.append(f"line {line_no}: feature_vector contains non-finite/non-numeric value")
                break
    return errors

def load_dataset(path, workstream_id):
    rows, errors, ids, groups = [], [], set(), {}
    with path.open(encoding="utf-8") as handle:
        for line_no, raw in enumerate(handle, 1):
            if not raw.strip() or raw.lstrip().startswith("#"):
                continue
            try:
                row = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"line {line_no}: invalid JSON: {exc}")
                continue
            errors.extend(validate_sample(row, line_no, workstream_id))
            if isinstance(row, dict):
                sid = row.get("sample_id")
                if sid in ids:
                    errors.append(f"line {line_no}: duplicate sample_id {sid}")
                ids.add(sid)
                group, split = row.get("group_id"), row.get("split")
                if group and split in ("train","validation","test"):
                    groups.setdefault(group, set()).add(split)
                if row.get("workstream_id") == workstream_id:
                    rows.append(row)
    for group, splits in groups.items():
        if len(splits) > 1:
            errors.append(f"group leakage: {group} appears in {sorted(splits)}")
    if not rows:
        errors.append("no records found for requested workstream")
    if errors:
        raise ValueError("\n".join(errors))
    return rows

def standardize(train_x, other_x):
    width = len(train_x[0])
    if any(len(row) != width for row in train_x + other_x):
        raise ValueError("feature_vector dimensions are inconsistent")
    means = [sum(row[j] for row in train_x)/len(train_x) for j in range(width)]
    scales = []
    for j in range(width):
        variance = sum((row[j]-means[j])**2 for row in train_x)/len(train_x)
        scales.append(math.sqrt(variance) or 1.0)
    def transform(rows):
        return [[(row[j]-means[j])/scales[j] for j in range(width)] for row in rows]
    return transform(train_x), transform(other_x), means, scales

def softmax_train(x, y, epochs=1200, learning_rate=0.08, l2=0.0005):
    classes = sorted(set(y))
    if len(classes) < 2:
        raise ValueError("classification requires at least two classes in train split")
    index = {label:i for i,label in enumerate(classes)}
    k, d = len(classes), len(x[0])
    weights = [[0.0]*d for _ in range(k)]
    biases = [0.0]*k
    n = len(x)
    for _ in range(epochs):
        gw = [[0.0]*d for _ in range(k)]
        gb = [0.0]*k
        for row, label in zip(x,y):
            logits = [sum(weights[c][j]*row[j] for j in range(d))+biases[c] for c in range(k)]
            peak = max(logits)
            exps = [math.exp(max(-60.0, min(60.0, z-peak))) for z in logits]
            denom = sum(exps)
            probs = [v/denom for v in exps]
            probs[index[label]] -= 1.0
            for c in range(k):
                gb[c] += probs[c]
                for j in range(d):
                    gw[c][j] += probs[c]*row[j]
        for c in range(k):
            biases[c] -= learning_rate*gb[c]/n
            for j in range(d):
                weights[c][j] -= learning_rate*(gw[c][j]/n + l2*weights[c][j])
    return {"classes":classes,"weights":weights,"biases":biases}

def softmax_predict(model, x):
    classes, weights, biases = model["classes"], model["weights"], model["biases"]
    out = []
    for row in x:
        logits = [sum(weights[c][j]*row[j] for j in range(len(row)))+biases[c] for c in range(len(classes))]
        out.append(classes[max(range(len(classes)), key=lambda i:logits[i])])
    return out

def linear_train(x, y, epochs=1800, learning_rate=0.035, l2=0.0005):
    mean_y = sum(y)/len(y)
    scale_y = math.sqrt(sum((v-mean_y)**2 for v in y)/len(y)) or 1.0
    z = [(v-mean_y)/scale_y for v in y]
    d, n = len(x[0]), len(x)
    weights, bias = [0.0]*d, 0.0
    for _ in range(epochs):
        gw, gb = [0.0]*d, 0.0
        for row, target in zip(x,z):
            error = (sum(weights[j]*row[j] for j in range(d))+bias)-target
            gb += error
            for j in range(d):
                gw[j] += error*row[j]
        bias -= learning_rate*gb/n
        for j in range(d):
            weights[j] -= learning_rate*(gw[j]/n + l2*weights[j])
    return {"weights":weights,"bias":bias,"target_mean":mean_y,"target_scale":scale_y}

def linear_predict(model, x):
    return [model["target_mean"] + model["target_scale"]*(sum(model["weights"][j]*row[j] for j in range(len(row)))+model["bias"]) for row in x]

def classification_metrics(actual, predicted):
    labels = sorted(set(actual) | set(predicted))
    accuracy = sum(a==p for a,p in zip(actual,predicted))/len(actual)
    f1s = []
    for label in labels:
        tp=sum(a==label and p==label for a,p in zip(actual,predicted))
        fp=sum(a!=label and p==label for a,p in zip(actual,predicted))
        fn=sum(a==label and p!=label for a,p in zip(actual,predicted))
        precision=tp/(tp+fp) if tp+fp else 0.0
        recall=tp/(tp+fn) if tp+fn else 0.0
        f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
        f1s.append(f1)
    return {"accuracy":accuracy,"macro_f1":sum(f1s)/len(f1s),"n":len(actual)}

def regression_metrics(actual, predicted):
    mse=sum((a-p)**2 for a,p in zip(actual,predicted))/len(actual)
    mae=sum(abs(a-p) for a,p in zip(actual,predicted))/len(actual)
    return {"mae":mae,"rmse":math.sqrt(mse),"n":len(actual)}

def run_training(rows, mode, target_field, seed=89):
    random.seed(seed)
    train=[r for r in rows if r["split"]=="train"]
    validation=[r for r in rows if r["split"]=="validation"]
    test=[r for r in rows if r["split"]=="test"]
    if len(train)<4 or len(test)<2:
        raise ValueError("need at least 4 train and 2 test samples; use group-separated splits")
    x_train=[r["feature_vector"] for r in train]
    x_val=[r["feature_vector"] for r in validation]
    x_test=[r["feature_vector"] for r in test]
    x_all=x_val+x_test
    x_train_s, x_other_s, means, scales=standardize(x_train,x_all)
    x_val_s=x_other_s[:len(x_val)]
    x_test_s=x_other_s[len(x_val):]
    y_train=[r[target_field] for r in train]
    y_val=[r[target_field] for r in validation]
    y_test=[r[target_field] for r in test]
    if mode=="classification":
        if any(not isinstance(v,str) for v in y_train+y_val+y_test):
            raise ValueError("classification target values must be strings")
        model=softmax_train(x_train_s,y_train)
        predict=lambda x:softmax_predict(model,x)
        metric_fn=classification_metrics
        model_type="softmax_logistic_regression"
    elif mode=="regression":
        if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) for v in y_train+y_val+y_test):
            raise ValueError("regression target values must be finite numbers")
        model=linear_train(x_train_s,y_train)
        predict=lambda x:linear_predict(model,x)
        metric_fn=regression_metrics
        model_type="ridge_regularized_linear_regression"
    else:
        raise ValueError("mode must be classification or regression")
    metrics={"train":metric_fn(y_train,predict(x_train_s)),"test":metric_fn(y_test,predict(x_test_s))}
    if validation:
        metrics["validation"]=metric_fn(y_val,predict(x_val_s))
    artifact={"format":"pui89-feature-baseline-v1","model_type":model_type,"mode":mode,
              "target_field":target_field,"feature_dimension":len(means),"feature_mean":means,
              "feature_scale":scales,"model":model,"seed":seed,
              "training_samples":len(train),"validation_samples":len(validation),"test_samples":len(test),
              "warning":"Feature-vector baseline only. Not an end-to-end perception model or product validation."}
    return artifact,metrics

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset",type=Path,required=True,help="Rights-cleared feature-vector JSONL; local file only")
    parser.add_argument("--workstream",required=True,choices=[f"P{i:02d}" for i in range(1,13)])
    parser.add_argument("--mode",required=True,choices=["classification","regression"])
    parser.add_argument("--target-field",default="target")
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--seed",type=int,default=89)
    args=parser.parse_args()
    if not args.dataset.is_file():
        parser.error("dataset file does not exist")
    if args.output.exists():
        parser.error("refusing to overwrite model artifact")
    try:
        rows=load_dataset(args.dataset,args.workstream)
        artifact,metrics=run_training(rows,args.mode,args.target_field,args.seed)
    except (ValueError,KeyError) as exc:
        print(f"HOLD: {exc}",file=sys.stderr)
        return 2
    artifact["workstream_id"]=args.workstream
    artifact["dataset_path_name"]=args.dataset.name
    artifact["metrics"]=metrics
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open("x",encoding="utf-8") as handle:
        json.dump(artifact,handle,ensure_ascii=False,indent=2,sort_keys=True)
        handle.write("\n")
    print(json.dumps({"status":"TRAINED_BASELINE","workstream":args.workstream,"model_type":artifact["model_type"],"metrics":metrics,"artifact":str(args.output)},indent=2))
    print("Reminder: feature-vector research baseline only; not raw-image perception, product validation, or deployment.")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
