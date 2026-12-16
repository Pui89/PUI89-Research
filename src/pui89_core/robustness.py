"""Deterministic counterfactual and perturbation helpers for numeric synthetic inputs."""
from __future__ import annotations
from typing import Any


def perturb_numeric(record: dict[str, Any], field: str, delta: float) -> dict[str, Any]:
    """Return a copy with one numeric input perturbed; original record is not mutated."""
    if not isinstance(delta, (int, float)) or isinstance(delta, bool):
        raise TypeError("delta must be numeric")
    if field not in record.get("inputs", {}):
        raise KeyError(field)
    value = record["inputs"][field]
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError(f"{field} is not a numeric input")
    changed = {**record, "inputs": {**record["inputs"], field: value + delta}}
    changed["counterfactual"] = {"parent_record_id": record.get("record_id"), "changed_field": field, "delta": delta}
    return changed


def summarize_label_stability(original: list[dict[str, Any]], counterfactual: list[dict[str, Any]]) -> dict[str, Any]:
    if len(original) != len(counterfactual):
        raise ValueError("original and counterfactual collections must have equal length")
    if not original:
        return {"count": 0, "stable": 0, "changed": 0, "stability": None}
    stable = sum(
        a.get("ground_truth", {}).get("value") == b.get("ground_truth", {}).get("value")
        for a, b in zip(original, counterfactual)
    )
    return {"count": len(original), "stable": stable, "changed": len(original) - stable, "stability": stable / len(original)}
