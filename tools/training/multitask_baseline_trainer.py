"""Dependency-free synthetic baseline trainer. Never loads real product media."""
from __future__ import annotations
import math

ALLOWED_SPLITS = {"train", "validation", "test"}

def validate_sample(row, index, workstream_id):
    errors = []
    if not isinstance(row, dict):
        return [f"{workstream_id} sample {index}: not an object"]
    for key in ("sample_id", "group_id", "split", "feature_vector", "target"):
        if key not in row:
            errors.append(f"{workstream_id} sample {index}: missing {key}")
    if errors:
        return errors
    if row.get("workstream_id") != workstream_id:
        errors.append(f"{workstream_id} sample {index}: wrong workstream_id")
    if row.get("split") not in ALLOWED_SPLITS:
        errors.append(f"{workstream_id} sample {index}: invalid split")
    if row.get("commercial_training") is not True:
        errors.append(f"{workstream_id} sample {index}: training flag not true")
    for key, expected in (("rights_review", "approved"), ("provenance_review", "verified"),
                          ("china_control_review", "pass"), ("privacy_review", "pass")):
        if row.get(key) != expected:
            errors.append(f"{workstream_id} sample {index}: {key} not cleared")
    vector = row.get("feature_vector")
    if not isinstance(vector, list) or not vector:
        errors.append(f"{workstream_id} sample {index}: invalid feature_vector")
    elif any(not isinstance(x, (int, float)) or isinstance(x, bool) or not math.isfinite(x) for x in vector):
        errors.append(f"{workstream_id} sample {index}: non-finite/non-numeric feature")
    target = row.get("target")
    if not isinstance(target, (str, int, float)) or isinstance(target, float) and not math.isfinite(target):
        errors.append(f"{workstream_id} sample {index}: invalid target")
    return errors

def _dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def _sigmoid(z):
    z = max(-40.0, min(40.0, z))
    return 1.0 / (1.0 + math.exp(-z))

def _features(row):
    return [1.0] + [float(x) for x in row["feature_vector"]]

def run_training(rows, mode, target_key="target", seed=89):
    """Fit a tiny deterministic linear/logistic model on train split only."""
    if mode not in {"classification", "regression"}:
        raise ValueError(f"unsupported starter mode: {mode}")
    rows = list(rows)
    if not rows:
        raise ValueError("no rows")
    widths = {len(r.get("feature_vector", [])) for r in rows}
    if len(widths) != 1 or 0 in widths:
        raise ValueError("feature width mismatch or empty features")
    train = [r for r in rows if r.get("split") == "train"]
    val = [r for r in rows if r.get("split") == "validation"]
    test = [r for r in rows if r.get("split") == "test"]
    if not train or not val or not test:
        raise ValueError("train, validation and test partitions are all required")
    x_train = [_features(r) for r in train]
    dim = len(x_train[0])
    weights = [0.0] * dim
    if mode == "classification":
        classes = sorted({r[target_key] for r in train})
        if len(classes) != 2 or any(r[target_key] not in classes for r in val + test):
            raise ValueError("starter classifier requires exactly two train classes present in all splits")
        positive = classes[1]
        y_train = [1.0 if r[target_key] == positive else 0.0 for r in train]
        for _ in range(500):
            grad = [0.0] * dim
            for x, y in zip(x_train, y_train):
                err = _sigmoid(_dot(weights, x)) - y
                for j, value in enumerate(x):
                    grad[j] += err * value
            for j in range(dim):
                weights[j] -= 0.08 * grad[j] / len(train)
        def predict(row):
            return positive if _sigmoid(_dot(weights, _features(row))) >= 0.5 else classes[0]
        def evaluate(part):
            truth = [r[target_key] for r in part]
            pred = [predict(r) for r in part]
            accuracy = sum(a == b for a, b in zip(truth, pred)) / len(part)
            f1s = []
            for cls in classes:
                tp = sum(a == cls and b == cls for a, b in zip(truth, pred))
                fp = sum(a != cls and b == cls for a, b in zip(truth, pred))
                fn = sum(a == cls and b != cls for a, b in zip(truth, pred))
                denom = 2*tp + fp + fn
                f1s.append((2*tp/denom) if denom else 0.0)
            return {"accuracy": round(accuracy, 6), "macro_f1": round(sum(f1s)/len(f1s), 6), "samples": len(part)}
        metrics = {"validation": evaluate(val), "test": evaluate(test)}
        model_type = "synthetic_logistic_regression"
    else:
        y_train = [float(r[target_key]) for r in train]
        for _ in range(1200):
            grad = [0.0] * dim
            for x, y in zip(x_train, y_train):
                err = _dot(weights, x) - y
                for j, value in enumerate(x):
                    grad[j] += err * value
            for j in range(dim):
                weights[j] -= 0.015 * grad[j] / len(train)
        def evaluate(part):
            errors = [_dot(weights, _features(r)) - float(r[target_key]) for r in part]
            mae = sum(abs(e) for e in errors) / len(errors)
            rmse = math.sqrt(sum(e*e for e in errors) / len(errors))
            return {"mae": round(mae, 6), "rmse": round(rmse, 6), "samples": len(part)}
        metrics = {"validation": evaluate(val), "test": evaluate(test)}
        model_type = "synthetic_linear_regression"
    return {"model_type": model_type, "weights": [round(w, 8) for w in weights], "seed": seed}, metrics
