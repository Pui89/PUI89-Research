"""Simple transparent numeric OOD screening utilities (not a learned detector)."""
from __future__ import annotations
from math import sqrt
from typing import Any


def fit_numeric_reference(rows: list[dict[str, Any]], fields: list[str]) -> dict[str, Any]:
    if not rows or not fields:
        raise ValueError("reference rows and fields are required")
    stats = {}
    for field in fields:
        vals = [row.get("inputs", {}).get(field) for row in rows]
        if any(not isinstance(v, (int, float)) or isinstance(v, bool) for v in vals):
            raise ValueError(f"reference field {field!r} must be numeric in every row")
        mean = sum(vals) / len(vals)
        variance = sum((v - mean) ** 2 for v in vals) / len(vals)
        stats[field] = {"mean": mean, "std": sqrt(variance), "min": min(vals), "max": max(vals)}
    return {"method": "reference_range_and_zscore", "sample_count": len(rows), "fields": stats}


def score_numeric_ood(row: dict[str, Any], reference: dict[str, Any], z_threshold: float = 3.0) -> dict[str, Any]:
    if z_threshold <= 0:
        raise ValueError("z_threshold must be positive")
    flags = []
    scores = {}
    for field, stats in reference.get("fields", {}).items():
        value = row.get("inputs", {}).get(field)
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            flags.append(field)
            scores[field] = {"status": "UNKNOWN"}
            continue
        std = stats["std"]
        z = abs(value - stats["mean"]) / std if std > 0 else (0.0 if value == stats["mean"] else float("inf"))
        outside = value < stats["min"] or value > stats["max"] or z > z_threshold
        scores[field] = {"status": "OOD" if outside else "IN_DISTRIBUTION", "z_score_abs": z}
        if outside:
            flags.append(field)
    return {"status": "UNKNOWN" if any(v["status"] == "UNKNOWN" for v in scores.values()) else ("OOD" if flags else "IN_DISTRIBUTION"), "flagged_fields": flags, "field_scores": scores, "method": reference.get("method")}
