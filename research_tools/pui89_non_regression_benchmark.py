#!/usr/bin/env python3
"""Strict portfolio non-regression gate for paired PUI89 benchmark reports.

Dependency-free. Compares existing baseline/candidate result manifests; it does
not generate datasets, train models, measure hardware or certify safety.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

TOPIC_IDS = ("C01", "C02", "S01", "S02", "H01", "H02",
             "N01", "N02", "V01", "V02", "M01", "M02")
REQUIRED_ROOT = ("schema_version", "evidence_class",
                 "evaluation_manifest_sha256", "split_manifest_sha256",
                 "hardware_profile_id", "topics")
ALLOWED_SAFETY = ("PASS", "NOT_APPLICABLE")
ALLOWED_DIRECTIONS = ("higher", "lower")


class BenchmarkInputError(ValueError):
    """Input cannot support a fair paired comparison."""


def _finite_number(value: Any, where: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise BenchmarkInputError(f"{where}: expected a numeric value")
    number = float(value)
    if not math.isfinite(number):
        raise BenchmarkInputError(f"{where}: value must be finite")
    return number


def _load(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise BenchmarkInputError(f"cannot read {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise BenchmarkInputError(f"{path}: root must be a JSON object")
    return value


def _validate_report(report: dict[str, Any], label: str) -> None:
    missing = [key for key in REQUIRED_ROOT if key not in report]
    if missing:
        raise BenchmarkInputError(f"{label}: missing root fields: {', '.join(missing)}")
    if report["schema_version"] != "1.0":
        raise BenchmarkInputError(f"{label}: schema_version must be '1.0'")
    if report["evidence_class"] not in ("SYNTHETIC_ONLY", "PHYSICAL_MEASURED"):
        raise BenchmarkInputError(f"{label}: unsupported evidence_class")
    for key in ("evaluation_manifest_sha256", "split_manifest_sha256",
                "hardware_profile_id"):
        if not isinstance(report[key], str) or not report[key].strip():
            raise BenchmarkInputError(f"{label}: {key} must be a non-empty string")
    topics = report["topics"]
    if not isinstance(topics, dict) or set(topics) != set(TOPIC_IDS):
        raise BenchmarkInputError(
            f"{label}: topics must contain exactly the canonical 12 IDs: {', '.join(TOPIC_IDS)}"
        )
    for topic in TOPIC_IDS:
        item = topics[topic]
        if not isinstance(item, dict):
            raise BenchmarkInputError(f"{label}/{topic}: topic record must be an object")
        safety = item.get("safety_gate")
        if safety not in ("PASS", "NOT_APPLICABLE", "HOLD", "FAIL"):
            raise BenchmarkInputError(f"{label}/{topic}: invalid or missing safety_gate")
        quality = item.get("quality_metrics")
        resources = item.get("resource_metrics")
        if not isinstance(quality, dict) or not quality:
            raise BenchmarkInputError(f"{label}/{topic}: quality_metrics must be non-empty")
        if not isinstance(resources, dict) or not resources:
            raise BenchmarkInputError(f"{label}/{topic}: resource_metrics must be non-empty")
        for group_name, metrics in (("quality_metrics", quality),
                                    ("resource_metrics", resources)):
            for metric_name, metric in metrics.items():
                where = f"{label}/{topic}/{group_name}/{metric_name}"
                if not isinstance(metric_name, str) or not metric_name.strip():
                    raise BenchmarkInputError(f"{where}: metric name must be non-empty")
                if not isinstance(metric, dict) or "value" not in metric:
                    raise BenchmarkInputError(f"{where}: metric must contain value")
                _finite_number(metric["value"], where)
                direction = metric.get("direction")
                if direction not in ALLOWED_DIRECTIONS:
                    raise BenchmarkInputError(f"{where}: direction must be higher or lower")
                if not isinstance(metric.get("unit"), str) or not metric["unit"].strip():
                    raise BenchmarkInputError(f"{where}: unit must be non-empty")
                if group_name == "resource_metrics" and direction != "lower":
                    raise BenchmarkInputError(
                        f"{where}: resource metrics must use lower-is-better direction"
                    )


def _metric_comparison(topic: str, group: str, name: str,
                       before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    where = f"{topic}/{group}/{name}"
    if before.get("direction") != after.get("direction"):
        raise BenchmarkInputError(f"{where}: metric direction changed")
    if before.get("unit") != after.get("unit"):
        raise BenchmarkInputError(f"{where}: metric unit changed")
    old = _finite_number(before["value"], where + "/baseline")
    new = _finite_number(after["value"], where + "/candidate")
    direction = before["direction"]
    improved = new > old if direction == "higher" else new < old
    non_regressed = new >= old if direction == "higher" else new <= old
    return {
        "baseline": old,
        "candidate": new,
        "direction": direction,
        "unit": before["unit"],
        "delta_candidate_minus_baseline": new - old,
        "improved": improved,
        "non_regressed": non_regressed,
    }


def compare(baseline: dict[str, Any], candidate: dict[str, Any]) -> dict[str, Any]:
    _validate_report(baseline, "baseline")
    _validate_report(candidate, "candidate")

    for key in ("evidence_class", "evaluation_manifest_sha256",
                "split_manifest_sha256", "hardware_profile_id"):
        if baseline[key] != candidate[key]:
            raise BenchmarkInputError(
                f"paired comparison requires identical {key}: "
                f"{baseline[key]!r} != {candidate[key]!r}"
            )

    topic_results: dict[str, Any] = {}
    regressions: list[str] = []
    resource_improvements: list[str] = []
    for topic in TOPIC_IDS:
        old_topic, new_topic = baseline["topics"][topic], candidate["topics"][topic]
        old_safety, new_safety = old_topic["safety_gate"], new_topic["safety_gate"]
        if old_safety not in ALLOWED_SAFETY:
            raise BenchmarkInputError(
                f"{topic}: baseline safety_gate must be PASS or NOT_APPLICABLE"
            )
        if old_safety != new_safety:
            raise BenchmarkInputError(f"{topic}: safety_gate classification changed")
        if new_safety not in ALLOWED_SAFETY:
            regressions.append(f"{topic}/safety_gate={new_safety}")

        topic_result: dict[str, Any] = {"safety_gate": new_safety}
        for group in ("quality_metrics", "resource_metrics"):
            old_metrics, new_metrics = old_topic[group], new_topic[group]
            if set(old_metrics) != set(new_metrics):
                raise BenchmarkInputError(f"{topic}/{group}: metric set changed")
            compared = {}
            for name in sorted(old_metrics):
                item = _metric_comparison(topic, group, name,
                                          old_metrics[name], new_metrics[name])
                compared[name] = item
                if group == "quality_metrics" and not item["non_regressed"]:
                    regressions.append(
                        f"{topic}/{name}: {item['baseline']} -> {item['candidate']} {item['unit']}"
                    )
                if group == "resource_metrics" and item["improved"]:
                    resource_improvements.append(f"{topic}/{name}")
            topic_result[group] = compared
        topic_results[topic] = topic_result

    if regressions:
        status = "REJECT_QUALITY_OR_SAFETY_REGRESSION"
    elif resource_improvements:
        status = "PASS_POINT_ESTIMATE_NON_REGRESSION"
    else:
        status = "HOLD_NO_RESOURCE_BENEFIT_DEMONSTRATED"

    return {
        "schema_version": "1.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "evidence_class": baseline["evidence_class"],
        "physical_validation": "NOT_ESTABLISHED_BY_THIS_COMPARATOR",
        "statistical_non_inferiority": "NOT_ESTABLISHED_POINT_ESTIMATES_ONLY",
        "paired_controls": {
            "evaluation_manifest_sha256": baseline["evaluation_manifest_sha256"],
            "split_manifest_sha256": baseline["split_manifest_sha256"],
            "hardware_profile_id": baseline["hardware_profile_id"],
            "same_evidence_class": True,
        },
        "topic_count": len(topic_results),
        "regressions": regressions,
        "resource_improvements": resource_improvements,
        "topics": topic_results,
        "limitations": [
            "This tool compares supplied metrics; it does not execute models or measure hardware.",
            "A PASS means only that supplied point estimates show no quality regression and at least one resource metric improved.",
            "Repeated paired runs, uncertainty/confidence intervals and predeclared statistical analysis are required before a scientific non-inferiority claim.",
            "Synthetic-only scores are not physical-world accuracy, product validation or safety certification.",
            "Safety gate values are supplied evidence states, not independently assessed by this tool.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True,
                        help="baseline metrics JSON")
    parser.add_argument("--candidate", type=Path, required=True,
                        help="candidate metrics JSON")
    parser.add_argument("--output", type=Path,
                        default=Path("reports/benchmarks/non_regression_report.json"))
    args = parser.parse_args(argv)
    try:
        result = compare(_load(args.baseline), _load(args.candidate))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        temporary = args.output.with_suffix(args.output.suffix + ".tmp")
        temporary.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n",
                             encoding="utf-8")
        temporary.replace(args.output)
    except (OSError, BenchmarkInputError) as exc:
        print(json.dumps({"status": "HOLD_INVALID_OR_INCOMPLETE_INPUT",
                          "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps({"status": result["status"], "topic_count": result["topic_count"],
                      "regressions": len(result["regressions"]),
                      "resource_improvements": len(result["resource_improvements"]),
                      "output": str(args.output)}, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS_POINT_ESTIMATE_NON_REGRESSION" else 1


if __name__ == "__main__":
    raise SystemExit(main())
