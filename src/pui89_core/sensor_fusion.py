"""Deterministic timestamp alignment and conservative sensor-fusion records.

This is an offline data utility, not a physical sensor driver or safety controller.
"""
from __future__ import annotations
from bisect import bisect_left
from typing import Any


def align_nearest(reference: list[dict[str, Any]], streams: dict[str, list[dict[str, Any]]], tolerance_ms: float) -> list[dict[str, Any]]:
    """Align each stream to reference timestamps using nearest-neighbour matching.

    Each row must contain timestamp_ms. A stream sample is consumed at most once.
    Missing/out-of-tolerance values are represented as UNKNOWN (None).
    """
    if tolerance_ms < 0:
        raise ValueError("tolerance_ms must be non-negative")
    for name, rows in [("reference", reference), *streams.items()]:
        times = [r.get("timestamp_ms") for r in rows]
        if any(not isinstance(t, (int, float)) or isinstance(t, bool) for t in times):
            raise ValueError(f"{name}: timestamp_ms must be numeric")
        if times != sorted(times):
            raise ValueError(f"{name}: timestamps must be sorted ascending")
    indexes = {name: 0 for name in streams}
    aligned = []
    for base in reference:
        row = {"timestamp_ms": base["timestamp_ms"], "reference": base.get("value"), "streams": {}, "alignment": {}}
        for name, samples in streams.items():
            start = indexes[name]
            candidates = range(max(0, start - 1), min(len(samples), start + 2))
            best = min(candidates, key=lambda i: abs(samples[i]["timestamp_ms"] - base["timestamp_ms"]), default=None)
            if best is not None and abs(samples[best]["timestamp_ms"] - base["timestamp_ms"]) <= tolerance_ms:
                row["streams"][name] = samples[best].get("value")
                row["alignment"][name] = {"status": "MATCHED", "delta_ms": samples[best]["timestamp_ms"] - base["timestamp_ms"], "source_index": best}
                indexes[name] = best + 1
            else:
                row["streams"][name] = None
                row["alignment"][name] = {"status": "UNKNOWN", "delta_ms": None, "source_index": None}
        aligned.append(row)
    return aligned


def sensor_consistency(values: dict[str, float], max_pairwise_delta: float) -> dict[str, Any]:
    """Compare already-calibrated scalar measurements; does not calibrate sensors."""
    if max_pairwise_delta < 0:
        raise ValueError("max_pairwise_delta must be non-negative")
    if len(values) < 2:
        return {"status": "UNKNOWN", "reason": "at least two calibrated sensor values are required"}
    if any(not isinstance(v, (int, float)) or isinstance(v, bool) for v in values.values()):
        raise ValueError("sensor values must be numeric")
    spread = max(values.values()) - min(values.values())
    return {"status": "CONSISTENT" if spread <= max_pairwise_delta else "INCONSISTENT", "spread": spread, "threshold": max_pairwise_delta, "sensor_count": len(values)}
