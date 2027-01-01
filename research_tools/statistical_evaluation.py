"""Dependency-free statistical summaries; synthetic metrics are not external validation."""
from __future__ import annotations
import math, random
from typing import Mapping, Sequence


def confusion_matrix(y_true: Sequence[str], y_pred: Sequence[str], labels: Sequence[str] | None = None) -> dict:
    if not y_true or len(y_true) != len(y_pred):
        raise ValueError("equal non-empty y_true/y_pred required")
    classes = sorted(set(labels or ()) | set(y_true) | set(y_pred))
    matrix = {a: {p: 0 for p in classes} for a in classes}
    for a, p in zip(y_true, y_pred):
        matrix[a][p] += 1
    return {"labels": classes, "matrix": matrix, "n": len(y_true)}


def per_class_metrics(y_true: Sequence[str], y_pred: Sequence[str], labels: Sequence[str] | None = None) -> dict:
    cm = confusion_matrix(y_true, y_pred, labels)
    classes, matrix = cm["labels"], cm["matrix"]
    rows, f1s = {}, []
    for c in classes:
        tp = matrix[c][c]
        fp = sum(matrix[o][c] for o in classes if o != c)
        fn = sum(matrix[c][o] for o in classes if o != c)
        support = sum(matrix[c].values())
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        rows[c] = {"precision": precision, "recall": recall, "f1": f1, "support": support}
        if support:
            f1s.append(f1)
    return {"accuracy": sum(a == b for a, b in zip(y_true, y_pred)) / len(y_true),
            "macro_f1": sum(f1s) / len(f1s) if f1s else 0.0,
            "per_class": rows, "confusion_matrix": cm}


def _percentile(values: Sequence[float], q: float) -> float:
    ordered = sorted(values)
    pos = (len(ordered) - 1) * q
    lo, hi = math.floor(pos), math.ceil(pos)
    return ordered[lo] if lo == hi else ordered[lo] * (hi - pos) + ordered[hi] * (pos - lo)


def bootstrap_mean_ci(values: Sequence[float], *, seed: int = 8901, replicates: int = 5000, alpha: float = 0.05) -> dict:
    """Percentile CI; values must be independent evaluation-unit scores, not correlated rows."""
    if not values or replicates < 100 or not 0 < alpha < 1:
        raise ValueError("non-empty values, >=100 replicates and alpha in (0,1) required")
    vals = [float(v) for v in values]
    if any(not math.isfinite(v) for v in vals):
        raise ValueError("finite values required")
    rng, n = random.Random(seed), len(vals)
    means = [sum(vals[rng.randrange(n)] for _ in range(n)) / n for _ in range(replicates)]
    return {"estimate": sum(vals) / n, "ci_level": 1 - alpha,
            "ci_low": _percentile(means, alpha / 2), "ci_high": _percentile(means, 1 - alpha / 2),
            "n_independent_units": n, "replicates": replicates, "seed": seed,
            "method": "percentile_nonparametric_bootstrap"}


def cohens_h(proportion_a: float, proportion_b: float) -> float:
    if not 0 <= proportion_a <= 1 or not 0 <= proportion_b <= 1:
        raise ValueError("proportions must be in [0,1]")
    return 2 * math.asin(math.sqrt(proportion_a)) - 2 * math.asin(math.sqrt(proportion_b))


def calibration_metrics(y_true: Sequence[str], probabilities: Sequence[Mapping[str, float]],
                        labels: Sequence[str] | None = None, *, bins: int = 10) -> dict:
    """Multiclass Brier and top-label ECE from held-out probabilities."""
    if not y_true or len(y_true) != len(probabilities) or bins < 2:
        raise ValueError("equal non-empty arrays and bins >=2 required")
    classes = sorted(set(labels or ()) | set(y_true))
    briers, confidence, correct = [], [], []
    for truth, row in zip(y_true, probabilities):
        if set(row) != set(classes):
            raise ValueError("probability rows must contain exactly all declared classes")
        vals = [float(row[c]) for c in classes]
        if any(not math.isfinite(v) or v < 0 or v > 1 for v in vals) or abs(sum(vals)-1) > 1e-6:
            raise ValueError("probabilities must be in [0,1] and sum to 1")
        briers.append(sum((row[c] - float(c == truth)) ** 2 for c in classes))
        top = max(classes, key=lambda c: (row[c], c))
        confidence.append(row[top]); correct.append(float(top == truth))
    ece, rows, n = 0.0, [], len(y_true)
    for i in range(bins):
        members = [j for j, v in enumerate(confidence)
                   if i / bins <= v < (i + 1) / bins or (i == bins - 1 and v == 1.0)]
        if members:
            conf = sum(confidence[j] for j in members) / len(members)
            acc = sum(correct[j] for j in members) / len(members)
            ece += len(members) / n * abs(acc - conf)
            rows.append({"bin": i, "n": len(members), "mean_confidence": conf, "accuracy": acc})
        else:
            rows.append({"bin": i, "n": 0, "mean_confidence": None, "accuracy": None})
    return {"multiclass_brier": sum(briers) / n, "top_label_ece": ece, "n": n,
            "bins": rows, "interpretation": "synthetic held-out calibration only"}


def paired_accuracy_difference_ci(y_true: Sequence[str], pred_a: Sequence[str], pred_b: Sequence[str],
                                  *, seed: int = 8901, replicates: int = 5000, alpha: float = 0.05) -> dict:
    if not y_true or len(y_true) != len(pred_a) or len(y_true) != len(pred_b):
        raise ValueError("paired arrays must have equal non-zero length")
    deltas = [float(a == y) - float(b == y) for y, a, b in zip(y_true, pred_a, pred_b)]
    out = bootstrap_mean_ci(deltas, seed=seed, replicates=replicates, alpha=alpha)
    out.update({"effect": "paired_accuracy_difference_A_minus_B",
                "accuracy_a": sum(a == y for y, a in zip(y_true, pred_a)) / len(y_true),
                "accuracy_b": sum(b == y for y, b in zip(y_true, pred_b)) / len(y_true)})
    return out

def regression_metrics(y_true: Sequence[float], y_pred: Sequence[float]) -> dict:
    """Deterministic regression diagnostics; callers must keep independent groups separate."""
    if not y_true or len(y_true) != len(y_pred):
        raise ValueError("equal non-empty regression arrays required")
    actual = [float(v) for v in y_true]
    predicted = [float(v) for v in y_pred]
    if any(not math.isfinite(v) for v in actual + predicted):
        raise ValueError("regression values must be finite")
    errors = [p - a for a, p in zip(actual, predicted)]
    absolute = sorted(abs(v) for v in errors)
    mse = sum(v * v for v in errors) / len(errors)
    mean_actual = sum(actual) / len(actual)
    total = sum((v - mean_actual) ** 2 for v in actual)
    residual = sum(v * v for v in errors)
    r2 = 1.0 - residual / total if total > 0 else None
    p95 = absolute[min(len(absolute) - 1, math.ceil(0.95 * len(absolute)) - 1)]
    return {
        "n": len(actual),
        "mae": sum(absolute) / len(absolute),
        "rmse": math.sqrt(mse),
        "mean_error_bias": sum(errors) / len(errors),
        "median_absolute_error": absolute[len(absolute) // 2],
        "p95_absolute_error": p95,
        "r2": r2,
    }
