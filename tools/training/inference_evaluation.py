"""Inference and held-out evaluation for PUI89 numeric-feature CPU baselines.

This module consumes feature vectors produced by an approved preprocessing stage.
It does not decode raw images/video or bypass the real-data training gate.
"""
from __future__ import annotations
import math

def _distance_sq(a, b):
    return sum((float(x)-float(y))**2 for x,y in zip(a,b))

def predict_one(artifact, feature_vector):
    if not isinstance(artifact, dict) or not isinstance(feature_vector, list) or not feature_vector:
        raise ValueError("artifact_and_nonempty_feature_vector_required")
    model_type=artifact.get("model_type")
    model=artifact.get("model")
    width=artifact.get("feature_width")
    if len(feature_vector)!=width:
        raise ValueError("feature_width_mismatch")
    values=[float(x) for x in feature_vector]
    if any(not math.isfinite(x) for x in values):
        raise ValueError("non_finite_feature")
    if model_type in {"nearest_centroid_cpu_baseline","nearest_centroid_synthetic_baseline"}:
        if not isinstance(model,dict) or not model:
            raise ValueError("invalid_centroid_model")
        return min(model,key=lambda label:_distance_sq(values,model[label]))
    if model_type in {"ordinary_least_squares_cpu_baseline","ordinary_least_squares_synthetic_baseline"}:
        if not isinstance(model,list) or len(model)!=len(values):
            raise ValueError("invalid_regression_model")
        return sum(float(w)*x for w,x in zip(model,values))
    raise ValueError("unsupported_model_type")

def run_inference(artifact, rows):
    if not isinstance(rows,list) or not rows:
        raise ValueError("nonempty_inference_rows_required")
    results=[]
    for index,row in enumerate(rows):
        if not isinstance(row,dict) or not isinstance(row.get("sample_id"),str):
            raise ValueError(f"row_{index}_sample_id_required")
        prediction=predict_one(artifact,row.get("feature_vector"))
        results.append({"sample_id":row["sample_id"],"prediction":prediction})
    return results

def evaluate_predictions(rows, predictions, mode, target_key="target"):
    if mode not in {"classification","regression"}:
        raise ValueError("unsupported_evaluation_mode")
    if len(rows)!=len(predictions) or not rows:
        raise ValueError("rows_predictions_length_mismatch_or_empty")
    actual=[row[target_key] for row in rows]
    predicted=[item["prediction"] for item in predictions]
    if mode=="classification":
        labels=sorted(set(actual)|set(predicted),key=str)
        accuracy=sum(a==p for a,p in zip(actual,predicted))/len(actual)
        f1=[]
        for label in labels:
            tp=sum(a==label and p==label for a,p in zip(actual,predicted))
            fp=sum(a!=label and p==label for a,p in zip(actual,predicted))
            fn=sum(a==label and p!=label for a,p in zip(actual,predicted))
            denom=2*tp+fp+fn
            f1.append(2*tp/denom if denom else 0.0)
        return {"accuracy":accuracy,"macro_f1":sum(f1)/len(f1) if f1 else 0.0,"n":len(rows)}
    errors=[float(p)-float(a) for a,p in zip(actual,predicted)]
    return {"mae":sum(abs(e) for e in errors)/len(errors),
            "rmse":math.sqrt(sum(e*e for e in errors)/len(errors)),"n":len(rows)}
