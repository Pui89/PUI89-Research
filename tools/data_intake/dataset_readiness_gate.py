#!/usr/bin/env python3
"""Combine intake, annotation, agreement and split reports into a human-review gate.

The highest possible automated outcome is READY_FOR_HUMAN_REVIEW. This tool
never grants training approval and never downloads, opens, or trains on media.
"""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

CLEARANCES = (
    "rights_reviewed",
    "commercial_ml_cleared",
    "asset_provenance_reviewed",
    "privacy_reviewed",
    "training_approved",
)


def load(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path}: root must be a JSON object")
    return value


def evaluate(manifest: dict, coverage: dict, agreement: dict, splits: dict,
             min_assets_per_class: int = 2, min_kappa: float = 0.6) -> dict:
    blockers: list[str] = []
    warnings: list[str] = []

    for field in CLEARANCES:
        if manifest.get(field) is not True:
            blockers.append(f"INTAKE_CLEARANCE_NOT_TRUE:{field}")

    if not isinstance(manifest.get("files"), list) or not manifest["files"]:
        blockers.append("NO_INTAKE_FILES")
    if coverage.get("error_count") != 0:
        blockers.append("ANNOTATION_PROFILE_HAS_ERRORS")
    if coverage.get("valid_records_profiled", 0) <= 0:
        blockers.append("NO_VALID_ANNOTATIONS")

    tasks = coverage.get("tasks")
    if not isinstance(tasks, dict) or not tasks:
        blockers.append("NO_TASK_COVERAGE_REPORT")
    else:
        for task, report in tasks.items():
            if not isinstance(report, dict):
                blockers.append(f"INVALID_COVERAGE_TASK:{task}")
                continue
            counts = report.get("class_counts")
            if not isinstance(counts, dict) or not counts:
                blockers.append(f"NO_CLASS_COUNTS:{task}")
                continue
            for label, count in counts.items():
                if not isinstance(count, int) or isinstance(count, bool) or count < min_assets_per_class:
                    blockers.append(f"LOW_CLASS_SUPPORT:{task}:{label}:{count}")

    if agreement.get("error_count") != 0:
        blockers.append("AGREEMENT_REPORT_HAS_ERRORS")
    agreement_tasks = agreement.get("tasks")
    if not isinstance(agreement_tasks, dict) or not agreement_tasks:
        blockers.append("NO_AGREEMENT_REPORT")
    else:
        computed = 0
        for task, report in agreement_tasks.items():
            pairs = report.get("pairwise_comparisons", []) if isinstance(report, dict) else []
            if not pairs:
                blockers.append(f"NO_ANNOTATOR_PAIR:{task}")
                continue
            for pair in pairs:
                if pair.get("status") != "COMPUTED":
                    blockers.append(f"AGREEMENT_NOT_COMPUTED:{task}")
                    continue
                computed += 1
                kappa = pair.get("cohens_kappa")
                if not isinstance(kappa, (int, float)) or isinstance(kappa, bool) or kappa < min_kappa:
                    blockers.append(f"KAPPA_BELOW_THRESHOLD:{task}:{pair.get('annotator_a')}:{pair.get('annotator_b')}")
        if computed == 0:
            blockers.append("NO_COMPUTED_AGREEMENT")

    partitions = splits.get("partitions")
    if not isinstance(partitions, dict) or not {"train", "validation", "test"}.issubset(partitions):
        blockers.append("SPLIT_PARTITIONS_MISSING")
    else:
        normalized = {}
        for name in ("train", "validation", "test"):
            groups = partitions.get(name)
            if not isinstance(groups, list) or not groups or not all(isinstance(x, str) and x for x in groups):
                blockers.append(f"INVALID_OR_EMPTY_SPLIT:{name}")
                normalized[name] = set()
            else:
                if len(groups) != len(set(groups)):
                    blockers.append(f"DUPLICATE_GROUP_IN_SPLIT:{name}")
                normalized[name] = set(groups)
        names = ("train", "validation", "test")
        for i, left in enumerate(names):
            for right in names[i + 1:]:
                overlap = normalized[left] & normalized[right]
                if overlap:
                    blockers.append(f"GROUP_LEAKAGE:{left}:{right}:{len(overlap)}")
        if not blockers and len(set.union(*normalized.values())) < 3:
            blockers.append("TOO_FEW_DISTINCT_GROUPS")

    if coverage.get("warnings"):
        warnings.append("ANNOTATION_PROFILE_WARNINGS_PRESENT")
    if any(pair.get("disagreement_count", 0) for report in (agreement_tasks or {}).values()
           if isinstance(report, dict) for pair in report.get("pairwise_comparisons", [])
           if isinstance(pair, dict)):
        warnings.append("HUMAN_LABEL_ADJUDICATION_REQUIRED")
    if manifest.get("country_of_origin") == "China":
        warnings.append("CHINA_ORIGIN_DATA_REQUIRES_SEPARATE_POLICY_REVIEW")
    if blockers:
        status = "BLOCKED"
    else:
        status = "READY_FOR_HUMAN_REVIEW"
    return {
        "schema_version": 1,
        "status": status,
        "blockers": sorted(set(blockers)),
        "warnings": sorted(set(warnings)),
        "thresholds": {
            "minimum_annotations_per_class": min_assets_per_class,
            "minimum_pairwise_cohens_kappa": min_kappa,
        },
        "training_approved": False,
        "human_review_required": True,
        "notice": "READY_FOR_HUMAN_REVIEW is not training authorization. A named human reviewer must independently verify rights, provenance, privacy, task fit, label correctness, split validity and explicitly approve training outside this tool."
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--coverage", required=True, type=Path)
    parser.add_argument("--agreement", required=True, type=Path)
    parser.add_argument("--splits", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--min-assets-per-class", type=int, default=2)
    parser.add_argument("--min-kappa", type=float, default=0.6)
    args = parser.parse_args()
    if args.min_assets_per_class < 1 or not -1 <= args.min_kappa <= 1:
        print("ERROR: thresholds out of range", file=sys.stderr)
        return 2
    try:
        report = evaluate(load(args.manifest), load(args.coverage),
                          load(args.agreement), load(args.splits),
                          args.min_assets_per_class, args.min_kappa)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"status": report["status"], "blocker_count": len(report["blockers"]),
                      "warning_count": len(report["warnings"]),
                      "training_approved": False, "report": str(args.out)}, indent=2))
    return 0 if report["status"] == "READY_FOR_HUMAN_REVIEW" else 1


if __name__ == "__main__":
    raise SystemExit(main())
