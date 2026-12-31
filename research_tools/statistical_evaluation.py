"""Auditable, dependency-free statistical summaries for synthetic experiments.

This module computes descriptive metrics only. It does not establish external validity,
physical validation, or research-gate PASS. Bootstrap intervals resample independent
evaluation units; callers must pass group-level/cluster-aware units, not correlated rows.
"""
from __future__ import annotations

import math
import random
from collections import Counter
from typing import Iterable, Mapping, Sequence


def confusion_matrix(y_true: Sequence[str], y_pred: Sequence[str], labels: Sequence[str] | None = None) -> dict:
    if len(y_true) != len(y_pred) or not y_true:
        raise ValueError("y_true and y_pred must have equal non-zero length")
    classes = sorted(set(labels or ()) | set(y_true) | set(y_pred))
    matrix = {actual: {pred: 0 for pred in classes} for actual in classes}
    for actual, pred in zip(y_true, y_pred):
        matrix[actual][pred] += 1
    return {"labels": classes, "matrix": matrix, "n": len(y_true)}


def per_class_metrics(y_true: Sequence[str], y_pred: Sequence[str], labels: Sequence[str] | None = None) -> dict:
    cm = confusion_matrix(y_true, y_pred, labels)
    classes, matrix = cm["labels"], cm["matrix"]
    rows = {}
    f1_values = []
    for label in classes:
        tp = matrix[label][label]
        fp = sum(matrix[other][label] for other in classes if other != label)
        fn = sum(matrix[label][other] for other in classes if other != label)
        support = sum(matrix[label].values())
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        rows[label] = {"precision": precision, "recall": recall, "f1": f1, "support": support}
        if support:
            f1_values.append(f1)
    accuracy = sum(y == p for y, p in zip(y_true, y_pred)) / len(y_true)
    return {"accuracy": accuracy, "macro_f1": sum(f1_values) / len(f1_values) if f1_values else 0.0,
            "per_class": rows, "confusion_matrix": cm}


def percentile(values: Sequence[float], q: float) -> float:
    if not values or not 0 <= q <= 1:
        raise ValueError("values must be non-empty and q must be in [0, 1]")
    ordered = sorted(values)
    position = (len(ordered) - 1) * q
    lo, hi = math.floor(position), math.ceil(position)
    if lo == hi:
        return ordered[lo]
    return ordered[lo] * (hi - position) + ordered[hi] * (position - lo)


def bootstrap_mean_ci(values: Sequence[float], *, seed: int = 8901, replicates: int = 5000,
                      alpha: float = 0.05) -> dict:
    """Percentile CI for a mean; values must be independent evaluation-unit scores."""
    if not values or replicates < 100 or not 0 < alpha < 1:
        raise ValueError("need values, >=100 replicates, and alpha in (0,1)")
    vals = [float(v) for v in values]
    if any(not math.isfinite(v) for v in vals):
        raise ValueError("values must be finite")
    rng = random.Random(seed)
    n = len(vals)
    means = [sum(vals[rng.randrange(n)] for _ in range(n)) / n for _ in range(replicates)]
    return {"estimate": sum(vals) / n, "ci_level": 1 - alpha,
            "ci_low": percentile(means, alpha / 2), "ci_high": percentile(means, 1 - alpha / 2),
            "n_independent_units": n, "replicates": replicates, "seed": seed,
            "method": "percentile_nonparametric_bootstrap"}


def cohens_h(proportion_a: float, proportion_b: float) -> float:
    """Cohen's h for two independent proportions; signed a-minus-b effect."""
    if not 0 <= proportion_a <= 1 or not 0 <= proportion_b <= 1:
        raise ValueError("proportions must be in [0,1]")
    return 2 * math.asin(math.sqrt(proportion_a)) - 2 * math.asin(math.sqrt(proportion_b))


def calibration_metrics(y_true: Sequence[str], probabilities: Sequence[Mapping[str, float]],
                        labels: Sequence[str] | None = None, *, bins: int = 10) -> dict:
    """Multiclass Brier score and top-label ECE; probabilities must be held-out predictions."""
    if len(y_true) != len(probabilities) or not y_true or bins < 2:
        raise ValueError("need equal non-empty truth/probability rows and bins >= 2")
    classes = sorted(set(labels or ()) | set(y_true))
    brier, confidences, correct = [], [], []
    for truth, row in zip(y_true, probabilities):
        if set(row) != set(classes):
            raise ValueError("each probability row must contain exactly the declared classes")
        vals = [float(row[c]) for c in classes]
        if any(not math.isfinite(v) or v < 0 or v > 1 for v in vals) or abs(sum(vals) - 1) > 1e-6:
            raise ValueError("probabilities must be finite, in [0,1], and sum to 1")
        brier.append(sum((row[c] - (1.0 if c == truth else 0.0)) ** 2 for c in classes))
        top = max(classes, key=lambda c: (row[c], c))
        confidences.append(row[top])
        correct.append(float(top == truth))
    ece = 0.0
    bin_rows = []
    n = len(y_true)
    for index in range(bins):
        low, high = index / bins, (index + 1) / bins
        members = [i for i, conf in enumerate(confidences)
                   if low <= conf < high or (index == bins - 1 and conf == 1.0)]
        if members:
            mean_conf = sum(confidences[i] for i in members) / len(members)
            mean_acc = sum(correct[i] for i in members) / len(members)
            ece += len(members) / n * abs(mean_acc - mean_conf)
            bin_rows.append({"bin": index, "n": len(members), "mean_confidence": mean_conf,
                             "accuracy": mean_acc})
        else:
            bin_rows.append({"bin": index, "n": 0, "mean_confidence": None, "accuracy": None})
    return {"multiclass_brier": sum(brier) / n, "top_label_ece": ece,
            "n": n, "bins": bin_rows, "bin_count": bins,
            "interpretation": "synthetic held-out calibration only; no external calibration claim"}


def paired_accuracy_difference_ci(y_true: Sequence[str], pred_a: Sequence[str], pred_b: Sequence[str],
                                  *, seed: int = 8901, replicates: int = 5000,
                                  alpha: float = 0.05) -> dict:
    """Cluster/unit-paired bootstrap of accuracy(A)-accuracy(B). Inputs must be independent units."""
    if not y_true or len(y_true) != len(pred_a) or len(y_true) != len(pred_b):
        raise ValueError("paired arrays must have equal non-zero length")
    deltas = [float(a == y) - float(b == y) for y, a, b in zip(y_true, pred_a, pred_b)]
    result = bootstrap_mean_ci(deltas, seed=seed, replicates=replicates, alpha=alpha)
    result.update({"effect": "paired_accuracy_difference_A_minus_B",
                   "accuracy_a": sum(a == y for y, a in zip(y_true, pred_a)) / len(y_true),
                   "accuracy_b": sum(b == y for y, b in zip(y_true, pred_b)) / len(y_true)})
    return result
