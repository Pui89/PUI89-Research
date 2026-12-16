"""Dependency-free PIRB metrics engine. Computes metrics; never certifies a system PASS."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


def _number(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    return float(value)


def _ratio(numerator: float, denominator: float) -> float | None:
    return numerator / denominator if denominator else None


def _mean(values: list[float]) -> float | None:
    return sum(values) / len(values) if values else None


def _classification(records: list[dict[str, Any]], bins: int) -> dict[str, Any]:
    rows = [r for r in records if r.get("ground_truth") is not None and r.get("prediction") is not None
            and not r.get("abstain", False)]
    if not rows:
        return {"evaluated": 0, "accuracy": None, "macro_f1": None, "ece": None, "brier": None}
    label_set = {str(r["ground_truth"]) for r in rows} | {str(r["prediction"]) for r in rows}
    for row in rows:
        if isinstance(row.get("probabilities"), dict):
            label_set.update(str(k) for k in row["probabilities"])
    labels = sorted(label_set)
    matrix = {a: {p: 0 for p in labels} for a in labels}
    correct = 0
    confidences: list[tuple[float, bool]] = []
    briers: list[float] = []
    for r in rows:
        actual, predicted = str(r["ground_truth"]), str(r["prediction"])
        matrix[actual][predicted] += 1
        hit = actual == predicted
        correct += int(hit)
        if r.get("confidence") is not None:
            c = _number(r["confidence"], "confidence")
            if not 0 <= c <= 1:
                raise ValueError("confidence must be in [0,1]")
            confidences.append((c, hit))
        probs = r.get("probabilities")
        if probs is not None:
            if not isinstance(probs, dict) or set(probs) != set(labels):
                raise ValueError("probabilities must map every observed class label to a value")
            values = {k: _number(v, f"probabilities.{k}") for k, v in probs.items()}
            if any(v < 0 or v > 1 for v in values.values()) or abs(sum(values.values()) - 1) > 1e-6:
                raise ValueError("class probabilities must be in [0,1] and sum to 1")
            briers.append(sum((values[k] - float(k == actual)) ** 2 for k in labels))
    f1_values = []
    per_class = {}
    for label in labels:
        tp = matrix[label][label]
        fp = sum(matrix[a][label] for a in labels if a != label)
        fn = sum(matrix[label][g] for g in labels if g != label)
        precision = _ratio(tp, tp + fp) or 0.0
        recall = _ratio(tp, tp + fn) or 0.0
        f1 = _ratio(2 * precision * recall, precision + recall) or 0.0
        support = sum(matrix[label].values())
        if support:
            f1_values.append(f1)
        per_class[label] = {"precision": precision, "recall": recall, "f1": f1, "support": support}
    ece = None
    if confidences:
        ece = 0.0
        for index in range(bins):
            bucket = [(c, hit) for c, hit in confidences
                      if index / bins <= c < (index + 1) / bins
                      or (index == bins - 1 and c == 1)]
            if bucket:
                ece += len(bucket) / len(confidences) * abs(
                    _mean([c for c, _ in bucket]) - _mean([float(hit) for _, hit in bucket]))
    return {"evaluated": len(rows), "accuracy": correct / len(rows),
            "macro_f1": _mean(f1_values), "ece": ece, "brier": _mean(briers),
            "confusion_matrix": matrix, "per_class": per_class,
            "confidence_count": len(confidences), "brier_count": len(briers)}


def _auc(scores: list[tuple[float, bool]]) -> float | None:
    positives = [s for s, label in scores if label]
    negatives = [s for s, label in scores if not label]
    if not positives or not negatives:
        return None
    wins = sum(1.0 if p > n else 0.5 if p == n else 0.0 for p in positives for n in negatives)
    return wins / (len(positives) * len(negatives))


def _geometric_metrics(pairs: list[dict[str, Any]]) -> dict[str, Any]:
    errors = []
    for pair in pairs:
        truth, pred = pair.get("ground_truth"), pair.get("prediction")
        if not isinstance(truth, list) or not isinstance(pred, list) or len(truth) != len(pred) or not truth:
            raise ValueError("geometric pairs need non-empty equal-length coordinate lists")
        squared = 0.0
        for actual, guess in zip(truth, pred):
            delta = _number(guess, "geometric prediction") - _number(actual, "geometric ground_truth")
            squared += delta * delta
        errors.append(math.sqrt(squared))
    return {"sample_count": len(errors), "mean_euclidean_error": _mean(errors),
            "median_euclidean_error": (sorted(errors)[len(errors)//2] if len(errors) % 2 else
                _mean(sorted(errors)[len(errors)//2-1:len(errors)//2+1])) if errors else None,
            "max_euclidean_error": max(errors) if errors else None}


def _risk_coverage(records: list[dict[str, Any]]) -> dict[str, Any]:
    rows = [r for r in records if r.get("ground_truth") is not None
            and r.get("prediction") is not None and not r.get("abstain", False)
            and r.get("confidence") is not None and r.get("decision_eligible", True)]
    for row in rows:
        confidence = _number(row["confidence"], "confidence")
        if not 0 <= confidence <= 1:
            raise ValueError("confidence must be in [0,1]")
    rows.sort(key=lambda r: (-float(r["confidence"]), str(r["record_id"])))
    points = [{"coverage": 0.0, "risk": None, "accepted": 0}]
    errors = 0
    for index, row in enumerate(rows, start=1):
        errors += int(row["prediction"] != row["ground_truth"])
        points.append({"coverage": index / len(rows), "risk": errors / index, "accepted": index})
    return {"sample_count": len(rows), "curve": points,
            "aurc": (_mean([(points[i]["risk"] + points[i+1]["risk"]) / 2
                            for i in range(1, len(points)-1)]) if len(points) > 2 else
                     (points[-1]["risk"] if len(points) > 1 else None)),
            "ranking": "descending_confidence", "tie_break": "record_id_ascending"}


def evaluate_pirb(payload: dict[str, Any], bins: int = 10) -> dict[str, Any]:
    """Compute available PIRB metrics. Missing evidence stays null; this never returns PASS."""
    if not isinstance(payload, dict):
        raise ValueError("payload must be a JSON object")
    if bins < 1:
        raise ValueError("bins must be >= 1")
    records = payload.get("records", [])
    if not isinstance(records, list) or any(not isinstance(r, dict) for r in records):
        raise ValueError("records must be a list of objects")
    ids = [r.get("record_id") for r in records]
    if any(not isinstance(i, str) or not i for i in ids) or len(ids) != len(set(ids)):
        raise ValueError("every record needs a unique non-empty record_id")

    known = [r for r in records if r.get("ground_truth") is not None]
    predicted = [r for r in known if r.get("prediction") is not None and not r.get("abstain", False)]
    abstained = [r for r in records if r.get("abstain", False)]
    cls = _classification(records, bins)
    regression_errors = []
    for r in predicted:
        gt, pred = r["ground_truth"], r["prediction"]
        if isinstance(gt, (int, float)) and not isinstance(gt, bool) and isinstance(pred, (int, float)) and not isinstance(pred, bool):
            regression_errors.append(abs(_number(pred, "prediction") - _number(gt, "ground_truth")))
    p1 = dict(cls)
    p1["mae"] = _mean(regression_errors)
    p1["regression_count"] = len(regression_errors)
    geometric_pairs = payload.get("geometric_pairs", [])
    if not isinstance(geometric_pairs, list):
        raise ValueError("geometric_pairs must be a list")
    geometric = _geometric_metrics(geometric_pairs)
    p1["geometric"] = geometric

    segmentation_pairs = payload.get("segmentation_pairs", [])
    if not isinstance(segmentation_pairs, list):
        raise ValueError("segmentation_pairs must be a list")
    seg_tp = seg_fp = seg_fn = seg_union = 0
    for pair in segmentation_pairs:
        truth_mask, pred_mask = pair.get("ground_truth_mask"), pair.get("prediction_mask")
        if not isinstance(truth_mask, list) or not isinstance(pred_mask, list) or len(truth_mask) != len(pred_mask):
            raise ValueError("segmentation masks must be equal-length lists")
        for actual, guess in zip(truth_mask, pred_mask):
            if actual not in (0, 1, False, True) or guess not in (0, 1, False, True):
                raise ValueError("segmentation masks must contain only binary values")
            actual, guess = bool(actual), bool(guess)
            seg_tp += int(actual and guess)
            seg_fp += int(not actual and guess)
            seg_fn += int(actual and not guess)
            seg_union += int(actual or guess)
    p1["segmentation"] = {"sample_count": len(segmentation_pairs),
                          "iou": _ratio(seg_tp, seg_union),
                          "precision": _ratio(seg_tp, seg_tp + seg_fp),
                          "recall": _ratio(seg_tp, seg_tp + seg_fn)}

    physical = payload.get("physical_checks", [])
    if not isinstance(physical, list):
        raise ValueError("physical_checks must be a list")
    valid_physical = [x for x in physical if isinstance(x, dict) and x.get("valid", True)]
    violations = [x for x in valid_physical if x.get("violated", False)]
    magnitudes = [_number(x.get("violation_magnitude", 0), "violation_magnitude") for x in violations]
    p2 = {"valid_checks": len(valid_physical), "violation_count": len(violations),
          "violation_rate": _ratio(len(violations), len(valid_physical)),
          "mean_violation_magnitude": _mean(magnitudes)}

    pairs = payload.get("counterfactual_pairs", [])
    if not isinstance(pairs, list):
        raise ValueError("counterfactual_pairs must be a list")
    cf_errors, sensitivities, monotonicity_violations = [], [], []
    for pair in pairs:
        base = _number(pair["base_output"], "base_output")
        changed = _number(pair["counterfactual_output"], "counterfactual_output")
        expected = _number(pair["expected_delta"], "expected_delta")
        intervention = _number(pair["intervention_delta"], "intervention_delta")
        if intervention == 0:
            raise ValueError("intervention_delta cannot be zero")
        cf_errors.append(abs((changed - base) - expected))
        sensitivities.append((changed - base) / intervention)
        direction = pair.get("expected_monotonic_direction")
        if direction in ("increasing", "decreasing"):
            output_should_increase = ((direction == "increasing" and intervention > 0)
                                      or (direction == "decreasing" and intervention < 0))
            monotonicity_violations.append(
                (changed < base) if output_should_increase else (changed > base))
    p3 = {"pair_count": len(pairs), "mean_counterfactual_error": _mean(cf_errors),
          "mean_sensitivity": _mean(sensitivities),
          "monotonicity_violation_rate": _mean([float(v) for v in monotonicity_violations]),
          "monotonicity_checked_count": len(monotonicity_violations)}

    fault_rows = [r for r in records if r.get("fault_injected", False)]
    detected = sum(bool(r.get("fault_detected", False)) for r in fault_rows)
    p5 = {"injected_fault_count": len(fault_rows),
          "fault_detection_rate": _ratio(detected, len(fault_rows)),
          "detected_fault_count": detected,
          "false_alarm_count": sum(bool(r.get("fault_detected", False)) for r in records if not r.get("fault_injected", False))}
    fault_perf = payload.get("fault_performance")
    if fault_perf is not None:
        nominal = _number(fault_perf["nominal_metric"], "nominal_metric")
        faulty = _number(fault_perf["faulty_metric"], "faulty_metric")
        direction = fault_perf.get("direction", "higher")
        if direction == "higher":
            degradation = _ratio(nominal - faulty, abs(nominal))
        elif direction == "lower":
            degradation = _ratio(faulty - nominal, abs(nominal))
        else:
            raise ValueError("fault_performance.direction must be 'higher' or 'lower'")
        p5["performance_degradation"] = degradation
        p5["nominal_metric"] = nominal
        p5["faulty_metric"] = faulty

    detection_delays = []
    for row in fault_rows:
        if row.get("fault_detected", False) and row.get("fault_onset_time") is not None and row.get("detection_time") is not None:
            delay = (_number(row["detection_time"], "detection_time")
                     - _number(row["fault_onset_time"], "fault_onset_time"))
            if delay < 0:
                raise ValueError("detection_time cannot precede fault_onset_time")
            detection_delays.append(delay)
    p5["fault_detection_delay"] = {
        "measured_count": len(detection_delays),
        "mean": _mean(detection_delays),
        "median": (sorted(detection_delays)[len(detection_delays)//2] if len(detection_delays) % 2 else
                   _mean(sorted(detection_delays)[len(detection_delays)//2-1:len(detection_delays)//2+1])) if detection_delays else None,
        "max": max(detection_delays) if detection_delays else None,
        "time_unit": payload.get("time_unit", "unspecified")
    }

    ood_scores = []
    for r in records:
        if r.get("ood_score") is not None and r.get("is_ood") is not None:
            score = _number(r["ood_score"], "ood_score")
            ood_scores.append((score, bool(r["is_ood"])))
    domain_groups: dict[str, list[dict[str, Any]]] = {}
    for row in records:
        if row.get("domain") is not None:
            domain_groups.setdefault(str(row["domain"]), []).append(row)
    domain_metrics = {name: _classification(group, bins)["accuracy"]
                      for name, group in sorted(domain_groups.items())}
    p6 = {"ood_scored_count": len(ood_scores), "ood_auroc": _auc(ood_scores),
          "ood_positive_count": sum(label for _, label in ood_scores),
          "ood_negative_count": sum(not label for _, label in ood_scores),
          "cross_domain_accuracy": domain_metrics}

    eligible = [r for r in records if r.get("decision_eligible", True)]
    decisions = [r for r in eligible if not r.get("abstain", False) and r.get("prediction") is not None]
    errors = [r for r in decisions if r.get("ground_truth") is not None and r.get("prediction") != r.get("ground_truth")]
    recovery = [r for r in records if r.get("recovery_eligible", False)]
    p7 = {"eligible_decisions": len(eligible), "abstained_count": sum(bool(r.get("abstain", False)) for r in eligible),
          "coverage": _ratio(len(decisions), len(eligible)),
          "selective_error_rate": _ratio(len(errors), len(decisions)),
          "unsafe_decision_rate": _ratio(sum(bool(r.get("unsafe_decision", False)) for r in decisions), len(decisions)),
          "recovery_eligible_count": len(recovery),
          "recovery_success_rate": _ratio(sum(bool(r.get("recovery_success", False)) for r in recovery), len(recovery))}

    p7["risk_coverage"] = _risk_coverage(records)

    return {
        "benchmark": "PUI89-PIRB",
        "benchmark_version": "0.1.0",
        "run_id": payload.get("run_id"),
        "topic": payload.get("topic"),
        "status": "METRICS_COMPUTED_NOT_VALIDATED",
        "pass_declared": False,
        "evidence": {"record_count": len(records), "known_ground_truth_count": len(known),
                     "prediction_count": len(predicted), "unknown_ground_truth_count": len(records) - len(known)},
        "dimensions": {"P1": p1, "P2": p2, "P3": p3, "P4": {
            "ece": cls["ece"], "brier_score": cls["brier"],
            "calibration_sample_count": cls["confidence_count"],
            "brier_sample_count": cls["brier_count"]}, "P5": p5, "P6": p6, "P7": p7},
        "limitations": ["Metrics are computed only where input evidence exists.",
                        "No acceptance thresholds are inferred or applied.",
                        "Synthetic evidence is not physical-world validation.",
                        "Independent review is required before any PASS decision."]
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute PUI89 PIRB metrics from a JSON evidence bundle.")
    parser.add_argument("input", help="Input JSON evidence bundle")
    parser.add_argument("--output", default="pirb_report.json")
    parser.add_argument("--bins", type=int, default=10)
    args = parser.parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    report = evaluate_pirb(payload, bins=args.bins)
    Path(args.output).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "output": args.output,
                      "dimensions_computed": list(report["dimensions"])}, indent=2))


if __name__ == "__main__":
    main()
