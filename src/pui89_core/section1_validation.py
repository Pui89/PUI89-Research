"""Controlled robustness and ground-truth invariance checks for Section 1.

These are software-level synthetic diagnostics, not physical sensor validation,
trained-model benchmarks, or authorization to adopt candidate hardware.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any, Iterable

from .multimodal_synthetic import TOPIC_PRODUCTS
from .section1_sensor_experiments import (
    TOPIC_CANDIDATES,
    analyze_experiment_portfolio,
    audit_experiment_portfolio,
    generate_topic_experiment,
    run_portfolio_experiments,
)


def _finite_values(values: Iterable[float], name: str, lower: float, upper: float) -> list[float]:
    result = list(values)
    if not result:
        raise ValueError(f"{name} must not be empty")
    for value in result:
        if (not isinstance(value, (int, float)) or isinstance(value, bool)
                or not math.isfinite(value) or not lower <= value <= upper):
            raise ValueError(f"{name} values must be finite and in [{lower},{upper}]")
    if len(set(result)) != len(result):
        raise ValueError(f"{name} values must be unique")
    return result


def _ground_truth_digest(experiment: dict[str, Any]) -> str:
    values = [row["ground_truth"] for row in experiment["records"]]
    payload = json.dumps(values, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def audit_ground_truth_invariance(
    samples: int = 100,
    seed: int = 8901,
    noise_scale: float = 0.0,
    dropout_rate: float = 0.0,
    stressed_noise_scale: float = 3.0,
    stressed_dropout_rate: float = 0.5,
) -> dict[str, Any]:
    """Verify GT is unchanged when only sensor noise/dropout settings change."""
    if not isinstance(samples, int) or isinstance(samples, bool) or samples < 1:
        raise ValueError("samples must be a positive integer")
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("seed must be an integer")
    for name, value in (("noise_scale", noise_scale),
                        ("stressed_noise_scale", stressed_noise_scale)):
        _finite_values([value], name, 0.0, 100.0)
    for name, value in (("dropout_rate", dropout_rate),
                        ("stressed_dropout_rate", stressed_dropout_rate)):
        _finite_values([value], name, 0.0, 1.0)
    checked = {}
    failures = []
    for offset, topic in enumerate(TOPIC_PRODUCTS):
        topic_seed = seed + offset * 1009
        reference = generate_topic_experiment(
            topic, samples, topic_seed, noise_scale, dropout_rate)
        stressed = generate_topic_experiment(
            topic, samples, topic_seed, stressed_noise_scale, stressed_dropout_rate)
        left, right = _ground_truth_digest(reference), _ground_truth_digest(stressed)
        checked[topic] = {"reference_sha256": left, "stressed_sha256": right,
                          "invariant": left == right}
        if left != right:
            failures.append(topic)
    return {
        "status": "PASS" if not failures else "FAIL",
        "topics_checked": len(checked),
        "samples_per_topic": samples,
        "failures": failures,
        "topics": checked,
        "interpretation": "Checks deterministic GT invariance to sensor noise/dropout parameters only.",
        "not_a_claim_of": ["physical ground-truth accuracy", "simulator fidelity", "sensor calibration"],
    }


def _metric_summary(analysis: dict[str, Any]) -> dict[str, Any]:
    summary = {}
    for topic, topic_result in analysis.get("analysis", {}).items():
        modalities = {}
        for modality, metric in topic_result.get("candidate_modalities", {}).items():
            modalities[modality] = {
                key: metric[key] for key in (
                    "valid_count", "coverage", "status", "accuracy", "balanced_accuracy",
                    "precision", "recall", "specificity", "f1_score",
                    "false_negative_rate", "false_positive_rate",
                    "positive_support", "negative_support", "confusion_matrix",
                    "false_positive_count", "false_negative_count",
                    "mae", "max_absolute_error",
                ) if key in metric
            }
        summary[topic] = modalities
    return summary


def run_robustness_sweep(
    samples: int = 100,
    seed: int = 8901,
    noise_scales: Iterable[float] = (0.0, 1.0, 2.0, 3.0),
    dropout_rates: Iterable[float] = (0.0, 0.1, 0.3, 0.5),
    max_workers: int = 12,
) -> dict[str, Any]:
    """Run a reproducible grid of noise/dropout conditions and retain proxy metrics."""
    if not isinstance(samples, int) or isinstance(samples, bool) or samples < 1:
        raise ValueError("samples must be a positive integer")
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("seed must be an integer")
    if not isinstance(max_workers, int) or isinstance(max_workers, bool) or max_workers < 1:
        raise ValueError("max_workers must be a positive integer")
    noises = _finite_values(noise_scales, "noise_scales", 0.0, 100.0)
    dropouts = _finite_values(dropout_rates, "dropout_rates", 0.0, 1.0)
    conditions = []
    for noise in noises:
        for dropout in dropouts:
            portfolio = run_portfolio_experiments(
                samples=samples, seed=seed, noise_scale=noise,
                dropout_rate=dropout, max_workers=max_workers)
            audit = audit_experiment_portfolio(portfolio)
            analysis = analyze_experiment_portfolio(portfolio)
            conditions.append({
                "noise_scale": noise,
                "dropout_rate": dropout,
                "audit_status": audit["status"],
                "audit_errors": audit["errors"],
                "candidate_metrics": _metric_summary(analysis),
            })
    return {
        "schema_version": "pui89.section1.robustness_sweep.v1",
        "samples_per_topic_per_condition": samples,
        "topic_count": len(TOPIC_PRODUCTS),
        "product_count": len(set(TOPIC_PRODUCTS.values())),
        "condition_count": len(conditions),
        "conditions": conditions,
        "decision": "NO_SENSOR_ADOPTION_AUTHORIZED",
        "interpretation": "Fixed-rule synthetic proxy stress diagnostics; not trained-model or physical sensor performance.",
    }


def run_sensor_availability_ablation(
    samples: int = 100,
    seed: int = 8901,
    noise_scale: float = 1.0,
    dropout_rate: float = 0.0,
    max_workers: int = 12,
) -> dict[str, Any]:
    """Report channel availability with each candidate modality masked in turn.

    This is an input-availability ablation only. It deliberately does not claim
    downstream model-performance degradation because no model is trained here.
    """
    portfolio = run_portfolio_experiments(
        samples=samples, seed=seed, noise_scale=noise_scale,
        dropout_rate=dropout_rate, max_workers=max_workers)
    audit = audit_experiment_portfolio(portfolio)
    results = {}
    for topic, experiment in portfolio["topics"].items():
        records = experiment["records"]
        candidates = {}
        for modality in TOPIC_CANDIDATES[topic]:
            valid = sum(
                1 for row in records
                if row["signals"][modality].get("valid") is True
            )
            remaining_counts = [
                sum(
                    1 for other in TOPIC_CANDIDATES[topic]
                    if other != modality
                    and row["signals"][other].get("valid") is True
                )
                for row in records
            ]
            candidates[modality] = {
                "available_records": valid,
                "masked_records": len(records) - valid,
                "availability": valid / max(1, len(records)),
                "remaining_candidate_modalities_per_record_mean": (
                    sum(remaining_counts) / max(1, len(remaining_counts))
                ),
                "records_with_no_remaining_candidate_channel": sum(
                    count == 0 for count in remaining_counts
                ),
                "ablation": "ONE_CANDIDATE_MODALITY_EXCLUDED_FROM_AVAILABILITY_COUNT",
            }
        baseline_valid = sum(bool(row["baseline_valid"]) for row in records)
        results[topic] = {
            "product": TOPIC_PRODUCTS[topic],
            "baseline_available_records": baseline_valid,
            "baseline_availability": baseline_valid / max(1, len(records)),
            "candidate_modalities": candidates,
        }
    return {
        "schema_version": "pui89.section1.sensor_availability_ablation.v1",
        "audit_status": audit["status"],
        "audit_errors": audit["errors"],
        "topic_count": len(results),
        "results": results,
        "interpretation": "Availability-only ablation; no trained model or performance claim.",
        "decision": "NO_SENSOR_ADOPTION_AUTHORIZED",
    }


def analyze_synthetic_distribution_shift(
    samples: int = 100,
    seed: int = 8901,
    reference_noise_scale: float = 0.0,
    shifted_noise_scale: float = 3.0,
    max_workers: int = 12,
) -> dict[str, Any]:
    """Measure numeric feature-distribution shifts between two synthetic conditions.

    Reports standardized mean difference and standard-deviation ratio. These
    diagnostics are not a real-world OOD detector and do not establish coverage
    of unseen physical environments.
    """
    for name, value in (("reference_noise_scale", reference_noise_scale),
                        ("shifted_noise_scale", shifted_noise_scale)):
        _finite_values([value], name, 0.0, 100.0)
    if reference_noise_scale == shifted_noise_scale:
        raise ValueError("reference and shifted noise scales must differ")
    reference = run_portfolio_experiments(
        samples=samples, seed=seed, noise_scale=reference_noise_scale,
        dropout_rate=0.0, max_workers=max_workers)
    shifted = run_portfolio_experiments(
        samples=samples, seed=seed, noise_scale=shifted_noise_scale,
        dropout_rate=0.0, max_workers=max_workers)

    def collect(experiment: dict[str, Any]) -> dict[str, list[float]]:
        columns: dict[str, list[float]] = {}
        for row in experiment["records"]:
            for channel, value in row.get("baseline_signals", {}).items():
                if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value):
                    columns.setdefault("baseline." + channel, []).append(float(value))
            for modality, values in row.get("signals", {}).items():
                for channel, value in values.items():
                    if channel == "valid":
                        continue
                    if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value):
                        columns.setdefault(modality + "." + channel, []).append(float(value))
        return columns

    topics = {}
    for topic in TOPIC_PRODUCTS:
        left = collect(reference["topics"][topic])
        right = collect(shifted["topics"][topic])
        channels = {}
        for channel in sorted(set(left) & set(right)):
            a, b = left[channel], right[channel]
            if not a or not b:
                continue
            mean_a, mean_b = sum(a) / len(a), sum(b) / len(b)
            var_a = sum((x - mean_a) ** 2 for x in a) / len(a)
            var_b = sum((x - mean_b) ** 2 for x in b) / len(b)
            pooled_sd = math.sqrt((var_a + var_b) / 2.0)
            smd = (mean_b - mean_a) / pooled_sd if pooled_sd > 1e-12 else (
                0.0 if abs(mean_b - mean_a) <= 1e-12 else None)
            channels[channel] = {
                "reference_count": len(a),
                "shifted_count": len(b),
                "reference_mean": mean_a,
                "shifted_mean": mean_b,
                "standardized_mean_difference": smd,
                "standard_deviation_ratio": (
                    math.sqrt(var_b / var_a) if var_a > 1e-12
                    else (1.0 if var_b <= 1e-12 else None)
                ),
            }
        topics[topic] = {
            "channel_count_compared": len(channels),
            "channels": channels,
        }
    return {
        "schema_version": "pui89.section1.synthetic_distribution_shift.v1",
        "reference_noise_scale": reference_noise_scale,
        "shifted_noise_scale": shifted_noise_scale,
        "dropout_rate": 0.0,
        "topics": topics,
        "interpretation": "Synthetic numeric feature-shift diagnostics only; not a physical OOD detector.",
        "physical_ood_validated": False,
    }


def run_section1_validation_suite(
    samples: int = 100,
    seed: int = 8901,
    max_workers: int = 12,
) -> dict[str, Any]:
    """Execute invariance, stress-grid and availability-ablation diagnostics."""
    invariance = audit_ground_truth_invariance(samples=samples, seed=seed)
    sweep = run_robustness_sweep(samples=samples, seed=seed, max_workers=max_workers)
    ablation = run_sensor_availability_ablation(
        samples=samples, seed=seed, max_workers=max_workers)
    distribution_shift = analyze_synthetic_distribution_shift(
        samples=samples, seed=seed, max_workers=max_workers)
    audits_pass = (
        invariance["status"] == "PASS"
        and all(c["audit_status"] == "PASS" for c in sweep["conditions"])
        and ablation["audit_status"] == "PASS"
    )
    return {
        "schema_version": "pui89.section1.validation_suite.v1",
        "status": "PASS" if audits_pass else "FAIL",
        "samples_per_topic": samples,
        "ground_truth_invariance": invariance,
        "robustness_sweep": sweep,
        "sensor_availability_ablation": ablation,
        "synthetic_distribution_shift": distribution_shift,
        "evidence_boundary": "Synthetic software diagnostics only; physical validation and model training remain NOT PERFORMED.",
        "training_authorized": False,
        "hardware_adoption_authorized": False,
    }
