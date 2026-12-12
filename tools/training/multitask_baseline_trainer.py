"""Deterministic standard-library baseline trainer for SYNTHETIC SMOKE ONLY.

This module validates training-loop wiring. It is not a production perception
model and must not be used to claim product performance. Real data requires a
separate rights-cleared loader, modality-specific model, annotation protocol,
grouped splits and human-approved experiment manifest.
"""
from __future__ import annotations

import math
from collections import defaultdict


def validate_sample(row, index, workstream_id):
    errors = []
    if not isinstance(row, dict):
        return [f"sample_{index}:not_object"]
    required = {
        "sample_id": str, "workstream_id": str, "group_id": str,
        "split": str, "feature_vector": list,
    }
    for key, expected in required.items():
        if not isinstance(row.get(key), expected):
            errors.append(f"sample_{index}:{key}_missing_or_invalid")
    if errors:
        return errors
    if row["workstream_id"] != workstream_id:
        errors.append(f"sample_{index}:workstream_mismatch")
    if row["split"] not in {"train", "validation", "test"}:
        errors.append(f"sample_{index}:invalid_split")
    if not row["feature_vector"] or any(
        not isinstance(x, (int, float)) or not math.isfinite(float(x))
        for x in row["feature_vector"]
    ):
        errors.append(f"sample_{index}:invalid_feature_vector")
    if "target" not in row or not isinstance(row["target"], (str, int, float)):
        errors.append(f"sample_{index}:missing_or_invalid_target")
    if row.get("commercial_training") is not True:
        errors.append(f"sample_{index}:commercial_training_not_true")
    if row.get("rights_review") != "approved":
        errors.append(f"sample_{index}:rights_not_approved")
    if row.get("provenance_review") != "verified":
        errors.append(f"sample_{index}:provenance_not_verified")
    if row.get("china_control_review") != "pass":
        errors.append(f"sample_{index}:china_control_not_pass")
    if row.get("privacy_review") != "pass":
        errors.append(f"sample_{index}:privacy_not_pass")
    if str(row.get("origin_country", "")).strip().lower() in {"china", "prc", "mainland china"}:
        errors.append(f"sample_{index}:china_origin_prohibited")
    if str(row.get("beneficial_owner_country", "")).strip().lower() in {"china", "prc", "mainland china"}:
        errors.append(f"sample_{index}:china_control_prohibited")
    if str(row.get("processing_country", "")).strip().lower() in {"china", "prc", "mainland china"}:
        errors.append(f"sample_{index}:china_processing_prohibited")
    return errors


def _euclidean_sq(a, b):
    return sum((float(x) - float(y)) ** 2 for x, y in zip(a, b))


def _classification_fit(train, target_key):
    groups = defaultdict(list)
    for row in train:
        groups[row[target_key]].append([float(x) for x in row["feature_vector"]])
    if len(groups) < 2:
        raise ValueError("classification requires at least two training classes")
    centroids = {
        label: [sum(v[i] for v in vectors) / len(vectors) for i in range(len(vectors[0]))]
        for label, vectors in groups.items()
    }
    return centroids


def _classification_predict(centroids, vector):
    return min(centroids, key=lambda label: _euclidean_sq(vector, centroids[label]))


def _macro_f1(actual, predicted):
    labels = sorted(set(actual) | set(predicted), key=str)
    scores = []
    for label in labels:
        tp = sum(a == label and p == label for a, p in zip(actual, predicted))
        fp = sum(a != label and p == label for a, p in zip(actual, predicted))
        fn = sum(a == label and p != label for a, p in zip(actual, predicted))
        denom = 2 * tp + fp + fn
        scores.append((2 * tp / denom) if denom else 0.0)
    return sum(scores) / len(scores) if scores else 0.0


def _solve_linear(matrix, vector):
    n = len(vector)
    a = [list(map(float, matrix[i])) + [float(vector[i])] for i in range(n)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(a[r][col]))
        if abs(a[pivot][col]) < 1e-12:
            raise ValueError("singular normal equation")
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [v / scale for v in a[col]]
        for row in range(n):
            if row == col:
                continue
            factor = a[row][col]
            a[row] = [x - factor * y for x, y in zip(a[row], a[col])]
    return [a[i][-1] for i in range(n)]


def _regression_fit(train, target_key):
    width = len(train[0]["feature_vector"])
    xtx = [[0.0] * width for _ in range(width)]
    xty = [0.0] * width
    for row in train:
        x = [float(v) for v in row["feature_vector"]]
        y = float(row[target_key])
        for i in range(width):
            xty[i] += x[i] * y
            for j in range(width):
                xtx[i][j] += x[i] * x[j]
    # Tiny ridge stabilizer; do not penalize a constant feature when present.
    for i in range(width):
        xtx[i][i] += 1e-10
    return _solve_linear(xtx, xty)


def _evaluate(rows, mode, target_key, model):
    if not rows:
        raise ValueError("empty evaluation split")
    if mode == "classification":
        actual = [row[target_key] for row in rows]
        predicted = [
            _classification_predict(model, [float(x) for x in row["feature_vector"]])
            for row in rows
        ]
        accuracy = sum(a == p for a, p in zip(actual, predicted)) / len(actual)
        return {"accuracy": accuracy, "macro_f1": _macro_f1(actual, predicted), "n": len(rows)}
    actual = [float(row[target_key]) for row in rows]
    predicted = [
        sum(float(w) * float(x) for w, x in zip(model, row["feature_vector"]))
        for row in rows
    ]
    errors = [p - a for a, p in zip(predicted, actual)]
    return {
        "mae": sum(abs(e) for e in errors) / len(errors),
        "rmse": math.sqrt(sum(e * e for e in errors) / len(errors)),
        "n": len(rows),
    }


def run_training(rows, mode, target_key, seed=89):
    if mode not in {"classification", "regression"}:
        raise ValueError(f"unsupported starter mode: {mode}")
    splits = {
        name: [row for row in rows if row.get("split") == name]
        for name in ("train", "validation", "test")
    }
    if any(not split for split in splits.values()):
        raise ValueError("train, validation and test splits must all be non-empty")
    widths = {len(row["feature_vector"]) for row in rows}
    if len(widths) != 1:
        raise ValueError("feature vectors must have equal width")
    model = (
        _classification_fit(splits["train"], target_key)
        if mode == "classification"
        else _regression_fit(splits["train"], target_key)
    )
    metrics = {
        name: _evaluate(split, mode, target_key, model)
        for name, split in splits.items()
    }
    artifact = {
        "model_type": "nearest_centroid_synthetic_baseline" if mode == "classification" else "ordinary_least_squares_synthetic_baseline",
        "seed": seed,
        "feature_width": next(iter(widths)),
        "fit_split": "train",
        "model": model,
        "synthetic_smoke_only": True,
    }
    return artifact, metrics
