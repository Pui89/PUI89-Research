#!/usr/bin/env python3
"""Dependency-free documentation/evidence gate for PUI89's 12 paper drafts.

This checks document structure and evidence-boundary declarations only. It does
not validate scientific novelty, literature completeness, experiments, or Q1 status.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

TOPICS = ("C01", "C02", "S01", "S02", "H01", "H02",
          "N01", "N02", "V01", "V02", "M01", "M02")
REGISTRY = Path("docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md")
MANUSCRIPTS = Path("docs/q1-publication/manuscripts")
CONFIGS = Path("config/q1_experiments")
REQUIRED_HEADINGS = (
    "## Abstract", "## 1. Introduction", "## 2. Related Work",
    "## 3. Problem Formulation and Method", "## 4. Experimental Design",
    "## 5. Results", "## 6. Discussion", "## 7. Conclusion",
    "## 8. Reproducibility, Data and Code Availability",
    "## 9. Ethics and Responsible Research", "## 10. Declarations",
    "## References",
)
REQUIRED_CONFIG_SECTIONS = (
    "topic", "research", "data", "split", "model", "baselines",
    "evaluation", "statistics", "mathematical_model", "reproducibility",
    "physical_validation", "release_gates",
)
FORBIDDEN_LABEL_FLAGS = (
    "human_annotation", "manual_label_correction",
    "pseudo_labels", "ai_predictions_as_ground_truth",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_registry(path: Path) -> dict[str, dict[str, str]]:
    result: dict[str, dict[str, str]] = {}
    pattern = re.compile(r"^\|\s*(C01|C02|S01|S02|H01|H02|N01|N02|V01|V02|M01|M02)\s*\|(.+)\|$")
    for line in path.read_text(encoding="utf-8").splitlines():
        match = pattern.match(line)
        if match:
            cells = [cell.strip() for cell in match.group(2).split("|")]
            if len(cells) >= 3:
                result[match.group(1)] = {"product": cells[0], "title": cells[1]}
    return result


def check_topic(root: Path, topic: str, canonical: dict[str, dict[str, str]]) -> dict:
    paper = root / MANUSCRIPTS / f"{topic}_FULL_PAPER_DRAFT_V0.1.md"
    config = root / CONFIGS / f"{topic}.yaml"
    errors: list[str] = []
    blockers: list[str] = []
    artifacts = {}

    if not paper.is_file():
        return {"topic": topic, "status": "HOLD", "errors": ["manuscript_missing"],
                "blockers": ["Create the topic manuscript."], "artifacts": artifacts}
    if not config.is_file():
        errors.append("experiment_config_missing")
    text = paper.read_text(encoding="utf-8")
    first_line = text.splitlines()[0].lstrip("# ").strip() if text.splitlines() else ""
    expected = canonical.get(topic)
    if expected and first_line != expected["title"]:
        errors.append("manuscript_title_does_not_match_canonical_registry")
    if expected and f"**Product:** {expected['product']}" not in text:
        errors.append("manuscript_product_does_not_match_canonical_registry")
    for heading in REQUIRED_HEADINGS:
        if heading not in text:
            errors.append(f"missing_heading:{heading}")
    if "Current generator boundary:" not in text:
        errors.append("current_generator_boundary_not_disclosed")
    if not any(marker in text for marker in ("NOT YET AVAILABLE", "No results are available at draft time")):
        errors.append("results_section_lacks_explicit_no-results_status")
    if "literature synthesis pending" not in text.lower() and "literature review" not in text.lower():
        blockers.append("Related Work and claim-level literature review require completion.")
    if "to be completed" not in text.lower() and "references" not in text.lower():
        blockers.append("References require bibliographic verification.")
    blockers.extend([
        "No executed dataset/audit/baseline/robustness results are supplied by a documentation check.",
        "Independent reproduction, novelty clearance and journal/fee verification remain separate gates.",
    ])
    if config.is_file():
        cfg = config.read_text(encoding="utf-8")
        for section in REQUIRED_CONFIG_SECTIONS:
            if not re.search(r"^" + re.escape(section) + r":\s*$", cfg, re.MULTILINE):
                errors.append(f"config_missing_section:{section}")
        for flag in FORBIDDEN_LABEL_FLAGS:
            if not re.search(r"^    " + re.escape(flag) + r":\s*false\s*(?:#.*)?$", cfg, re.MULTILINE):
                errors.append(f"config_label_policy_not_false:{flag}")
        if not re.search(r'^  strategy:\s*"GROUP_DISJOINT"\s*$', cfg, re.MULTILINE):
            errors.append("config_split_not_group_disjoint")
        if not re.search(r'^  random_frame_split_as_primary:\s*false\s*$', cfg, re.MULTILINE):
            errors.append("config_random_frame_split_not_disabled")
        if not re.search(r'^  test_set_sealed:\s*true\s*$', cfg, re.MULTILINE):
            errors.append("config_test_set_not_sealed")
        if 'physical_validation:\n  status: "NOT_YET_VERIFIED"' not in cfg:
            errors.append("config_physical_validation_gate_missing")
        if "synthetic_results_are_physical_evidence: false" not in cfg:
            errors.append("config_synthetic_physical_boundary_missing")
        if "commercial_use_and_ai_training:" not in cfg or "provenance_and_sha256:" not in cfg:
            errors.append("config_asset_rights_gate_missing")
        if topic == "N02" and not re.search(r'^  novelty_status:\s*"HOLD"\s*$', cfg, re.MULTILINE):
            errors.append("N02_novelty_must_remain_HOLD")
        artifacts["config_sha256"] = sha256(config)
    artifacts["manuscript_sha256"] = sha256(paper)
    return {
        "topic": topic,
        "status": "STRUCTURE_PASS" if not errors else "HOLD",
        "errors": errors,
        "blockers": blockers,
        "manuscript": str(paper),
        "config": str(config),
        "artifacts": artifacts,
        "empirical_results_verified": False,
        "submission_ready": False,
    }


def check_program(root: Path) -> dict:
    registry_path = root / REGISTRY
    if not registry_path.is_file():
        return {"status": "HOLD", "errors": ["canonical_registry_missing"], "topics": []}
    canonical = canonical_registry(registry_path)
    if set(canonical) != set(TOPICS):
        return {"status": "HOLD", "errors": ["canonical_registry_must_contain_exactly_12_topics"], "topics": []}
    topics = [check_topic(root, topic, canonical) for topic in TOPICS]
    errors = [f"{item['topic']}:{error}" for item in topics for error in item["errors"]]
    return {
        "schema_version": "1.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "DRAFT_FOUNDATION_PASS_NOT_SUBMISSION_READY" if not errors else "HOLD",
        "topic_count": len(topics),
        "draft_foundation_count": sum(item["status"] == "STRUCTURE_PASS" for item in topics),
        "empirical_results_verified": False,
        "training_authorized": False,
        "physical_validation": "NOT_PERFORMED",
        "novelty_clearance": "NOT_ESTABLISHED",
        "q1_submission_ready": False,
        "errors": errors,
        "topics": topics,
        "global_blockers": [
            "Verified primary literature and claim-level novelty review for all topics.",
            "Frozen endpoints, effect thresholds, sample-size rationale and statistical plans.",
            "Actual generated files, SHA-256, structural/semantic audits and group-leakage reports.",
            "Executed baselines, ablations, negative controls, OOD and uncertainty results.",
            "Independent reproduction and journal indexing/quartile/$0 mandatory-fee verification.",
        ],
        "scope_note": "Documentation gate only; it does not execute generators, tests, training or experiments.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, default=None,
                        help="optional JSON report path; omitted means stdout only")
    args = parser.parse_args()
    report = check_program(args.root.resolve())
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        output = args.output.resolve()
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if report["status"] == "DRAFT_FOUNDATION_PASS_NOT_SUBMISSION_READY" else 2


if __name__ == "__main__":
    raise SystemExit(main())
