"""Independent evaluation utilities. Predictions are never written back as ground truth."""
from __future__ import annotations
from collections import Counter
from math import isfinite
from typing import Any


def evaluate_predictions(records: list[dict[str, Any]], predictions: list[dict[str, Any]], bins: int = 10) -> dict[str, Any]:
    if bins < 1:
        raise ValueError("bins must be >= 1")
    truth = {}
    for row in records:
        gt = row.get("ground_truth", {})
        if gt.get("status") == "KNOWN" and gt.get("value") is not None:
            truth[row["record_id"]] = str(gt["value"])
    pred = {}
    errors = []
    for i, row in enumerate(predictions):
        rid = row.get("record_id")
        if not rid or rid in pred:
            errors.append(f"prediction[{i}]: missing or duplicate record_id")
            continue
        if rid not in truth:
            errors.append(f"prediction[{i}]: record_id not in known ground truth")
            continue
        label = row.get("prediction")
        confidence = row.get("confidence")
        if not isinstance(label, str) or not label:
            errors.append(f"prediction[{i}]: prediction must be a non-empty string")
            continue
        if not isinstance(confidence, (int, float)) or isinstance(confidence, bool) or not isfinite(confidence) or not 0 <= confidence <= 1:
            errors.append(f"prediction[{i}]: confidence must be finite and in [0, 1]")
            continue
        pred[rid] = (label, float(confidence))
    if errors:
        return {"status": "FAIL", "errors": errors, "evaluated_count": 0}
    if not pred:
        return {"status": "FAIL", "errors": ["no valid predictions"], "evaluated_count": 0}
    labels = sorted(set(truth.values()) | {v[0] for v in pred.values()})
    confusion = {actual: {guess: 0 for guess in labels} for actual in labels}
    correct = 0
    confidence_rows = []
    for rid, (guess, confidence) in pred.items():
        actual = truth[rid]
        confusion[actual][guess] += 1
        hit = guess == actual
        correct += int(hit)
        confidence_rows.append((confidence, hit))
    per_class = {}
    f1s = []
    for label in labels:
        tp = confusion[label][label]
        fp = sum(confusion[a][label] for a in labels if a != label)
        fn = sum(confusion[label][g] for g in labels if g != label)
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        support = sum(confusion[label].values())
        if support:
            f1s.append(f1)
        per_class[label] = {"precision": precision, "recall": recall, "f1": f1, "support": support}
    ece = 0.0
    n = len(confidence_rows)
    for b in range(bins):
        lo, hi = b / bins, (b + 1) / bins
        bucket = [(c, h) for c, h in confidence_rows if lo <= c < hi or (b == bins - 1 and c == 1)]
        if bucket:
            avg_conf = sum(c for c, _ in bucket) / len(bucket)
            avg_acc = sum(int(h) for _, h in bucket) / len(bucket)
            ece += len(bucket) / n * abs(avg_conf - avg_acc)
    return {
        "status": "PASS",
        "evaluated_count": n,
        "available_ground_truth_count": len(truth),
        "coverage": n / len(truth) if truth else 0.0,
        "accuracy": correct / n,
        "macro_f1": sum(f1s) / len(f1s) if f1s else 0.0,
        "expected_calibration_error": ece,
        "confusion_matrix": confusion,
        "per_class": per_class,
        "errors": [],
        "note": "Evaluation only; predictions remain separate from deterministic ground truth.",
    }
