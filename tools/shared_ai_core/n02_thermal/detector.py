"""Residual-based cooling-degradation screening for N02.

This is a transparent research baseline, not a validated diagnostic model.
It consumes observed temperatures only; callers must not pass simulator GT
fields as observations in real evaluation.
"""
from __future__ import annotations

from typing import Dict, Iterable, List, Mapping, Optional

from .simulator import ThermalParameters


def compute_thermal_residuals(
    observations: Iterable[Mapping[str, object]],
    *,
    dt_seconds: float,
    ambient_c: float,
    params: ThermalParameters = ThermalParameters(),
) -> List[Dict[str, Optional[float]]]:
    """Return one-step nominal-model residuals for compute, sink and enclosure.

    Each row must contain observed_compute_c, observed_sink_c and
    observed_enclosure_c. Missing/non-numeric observations yield UNKNOWN
    residuals for that row. The model is initialized from the first valid row.
    """
    if dt_seconds <= 0:
        raise ValueError("dt_seconds must be > 0")
    rows = list(observations)
    output: List[Dict[str, Optional[float]]] = []
    previous = None
    for row in rows:
        values = [row.get("observed_compute_c"), row.get("observed_sink_c"),
                  row.get("observed_enclosure_c"), row.get("workload_power_w")]
        if any(not isinstance(v, (int, float)) for v in values):
            output.append({"compute_residual_c": None, "sink_residual_c": None,
                           "enclosure_residual_c": None})
            previous = None
            continue
        tc, ts, te, power = (float(v) for v in values)
        if previous is None:
            output.append({"compute_residual_c": None, "sink_residual_c": None,
                           "enclosure_residual_c": None})
            previous = (tc, ts, te)
            continue
        pc, ps, pe = previous
        gcs = params.compute_sink_conductance_w_per_k
        gsa = params.sink_ambient_conductance_w_per_k
        gse = params.sink_enclosure_conductance_w_per_k
        gea = params.enclosure_ambient_conductance_w_per_k
        predicted = (
            pc + dt_seconds * (power - gcs * (pc - ps)) / params.compute_capacity_j_per_k,
            ps + dt_seconds * (gcs * (pc - ps) - gsa * (ps - ambient_c)
                                - gse * (ps - pe)) / params.sink_capacity_j_per_k,
            pe + dt_seconds * (gse * (ps - pe) - gea * (pe - ambient_c))
                / params.enclosure_capacity_j_per_k,
        )
        output.append({
            "compute_residual_c": tc - predicted[0],
            "sink_residual_c": ts - predicted[1],
            "enclosure_residual_c": te - predicted[2],
        })
        previous = (tc, ts, te)
    return output


def screen_cooling_degradation(
    residuals: Iterable[Mapping[str, Optional[float]]],
    *,
    threshold_c: float = 0.03,
    window: int = 8,
    min_consecutive: int = 3,
) -> Dict[str, object]:
    """Flag sustained mean absolute sink/enclosure residual excursions."""
    if threshold_c <= 0 or window < 1 or min_consecutive < 1:
        raise ValueError("threshold_c, window and min_consecutive must be positive")
    scores: List[Optional[float]] = []
    for row in residuals:
        values = [row.get("sink_residual_c"), row.get("enclosure_residual_c")]
        if any(v is None for v in values):
            scores.append(None)
        else:
            scores.append(sum(abs(float(v)) for v in values) / 2.0)
    active = 0
    alarm_at = None
    for index, score in enumerate(scores):
        history = [v for v in scores[max(0, index - window + 1):index + 1] if v is not None]
        mean_score = sum(history) / len(history) if history else None
        if mean_score is not None and len(history) == window and mean_score > threshold_c:
            active += 1
            if active >= min_consecutive and alarm_at is None:
                alarm_at = index
        else:
            active = 0
    return {
        "status": "ALARM" if alarm_at is not None else "NO_ALARM",
        "alarm_at_index": alarm_at,
        "residual_scores_c": scores,
        "threshold_c": threshold_c,
        "window": window,
        "min_consecutive": min_consecutive,
        "evidence_status": "SYNTHETIC_OR_UNVALIDATED_SCREENING_BASELINE",
    }
