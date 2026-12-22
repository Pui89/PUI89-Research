#!/usr/bin/env python3
"""Dependency-free, fail-closed structural checks for all 12 Q1 YAML specifications.

This is a text-level guard, not a YAML parser or scientific validator. It checks
canonical identity, required sections, labeling policy and evidence boundaries.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = Path("docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md")
CONFIG_DIR = Path("config/q1_experiments")
DOSSIER_DIR = Path("docs/q1-publication/research_dossiers")
TOPICS = ("C01", "C02", "S01", "S02", "H01", "H02",
          "N01", "N02", "V01", "V02", "M01", "M02")
ROW = re.compile(r"^\|\s*(C01|C02|S01|S02|H01|H02|N01|N02|V01|V02|M01|M02)\s*\|(.+)\|$")
REQUIRED_SECTIONS = (
    "topic", "research", "data", "split", "model", "baselines",
    "evaluation", "statistics", "mathematical_model", "reproducibility",
    "physical_validation", "release_gates", "engineering_360",
)
REQUIRED_FALSE_FLAGS = (
    "human_annotation", "manual_label_correction",
    "pseudo_labels", "ai_predictions_as_ground_truth",
)


def canonical_registry(path: Path) -> dict[str, dict[str, str]]:
    topics: dict[str, dict[str, str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = ROW.match(line)
        if match:
            cells = [cell.strip() for cell in match.group(2).split("|")]
            if len(cells) >= 3:
                topics[match.group(1)] = {"product": cells[0], "title": cells[1]}
    return topics


def scalar(text: str, indent: int, key: str) -> str | None:
    pattern = re.compile(
        r"^" + " " * indent + re.escape(key) + r":\s*(.*?)\s*$",
        re.MULTILINE,
    )
    match = pattern.search(text)
    return match.group(1).strip().strip('"').strip("'") if match else None


def validate_config(
    topic_id: str,
    text: str,
    canonical: dict[str, dict[str, str]],
) -> list[str]:
    errors: list[str] = []
    for section in REQUIRED_SECTIONS:
        if not re.search(
            r"^" + re.escape(section) + r":\s*$", text, re.MULTILINE
        ):
            errors.append(f"{topic_id}: missing top-level section {section}")

    if scalar(text, 2, "id") != topic_id:
        errors.append(f"{topic_id}: topic.id must equal filename ID")

    expected = canonical.get(topic_id)
    if expected:
        if scalar(text, 2, "product") != expected["product"]:
            errors.append(f"{topic_id}: product differs from canonical registry")
        if scalar(text, 2, "canonical_title") != expected["title"]:
            errors.append(f"{topic_id}: canonical_title differs from registry")

    for flag in REQUIRED_FALSE_FLAGS:
        if not re.search(
            r"^    " + re.escape(flag) + r":\s*false\s*(?:#.*)?$",
            text,
            re.MULTILINE,
        ):
            errors.append(f"{topic_id}: data.ground_truth.{flag} must be false")

    if scalar(text, 2, "strategy") != "GROUP_DISJOINT":
        errors.append(f"{topic_id}: split.strategy must be GROUP_DISJOINT")
    if scalar(text, 2, "random_frame_split_as_primary") != "false":
        errors.append(f"{topic_id}: random_frame_split_as_primary must be false")
    if scalar(text, 2, "test_set_sealed") != "true":
        errors.append(f"{topic_id}: test_set_sealed must be true")
    if '  status: "DOCUMENTED"' not in text:
        errors.append(f"{topic_id}: topic.status must remain DOCUMENTED")
    if 'physical_validation:\n  status: "NOT_YET_VERIFIED"' not in text:
        errors.append(f"{topic_id}: physical_validation.status must be NOT_YET_VERIFIED")
    if '  evidence_class: "SYNTHETIC_SPECIFIED"' not in text:
        errors.append(f"{topic_id}: data.evidence_class must be SYNTHETIC_SPECIFIED")
    if "synthetic_results_are_physical_evidence: false" not in text:
        errors.append(f"{topic_id}: synthetic/physical evidence boundary missing")
    if (
        "commercial_use_and_ai_training:" not in text
        or "provenance_and_sha256:" not in text
    ):
        errors.append(f"{topic_id}: asset-level rights/provenance gate missing")
    engineering_contract = (
        'engineering_360:\n  status: "PROPOSED_NOT_RUN"',
        "  non_regression:\n    preserve_primary_task_quality: true",
        "    safety_security_privacy_reliability_are_hard_gates: true",
        '    acceptance_margin: "ZERO_REGRESSION on primary task-quality endpoints; one-sided confidence interval must rule out degradation; no positive regression margin"',
        '    if_non_regression_not_demonstrated: "HOLD"',
        "  evidence_boundary:\n    synthetic_is_not_physical_validation: true",
        '    test_status: "NOT_RUN"',
    )
    for required in engineering_contract:
        if required not in text:
            errors.append(f"{topic_id}: 360-degree engineering contract missing: {required.splitlines()[0]}")
    if not re.search(r"^  robustness_and_fault_experiments:\s*\n    - .+", text, re.MULTILINE):
        errors.append(f"{topic_id}: 360-degree robustness/fault experiment missing")
    if not re.search(r"^  resource_efficiency_endpoints:\s*\n    - .+", text, re.MULTILINE):
        errors.append(f"{topic_id}: 360-degree resource/efficiency endpoint missing")
    if not re.search(r"^  product_specific_hard_gate:\s*\n    - .+", text, re.MULTILINE):
        errors.append(f"{topic_id}: 360-degree product-specific hard gate missing")

    if topic_id == "N02" and scalar(text, 2, "novelty_status") != "HOLD":
        errors.append("N02: novelty_status must remain HOLD until claim-level review")
    return errors


def validate(root: Path = ROOT) -> dict:
    registry_path = root / REGISTRY
    config_dir = root / CONFIG_DIR
    dossier_dir = root / DOSSIER_DIR
    errors: list[str] = []
    try:
        canonical = canonical_registry(registry_path)
    except (OSError, UnicodeError) as exc:
        return {
            "status": "HOLD",
            "topic_count": 0,
            "errors": [f"canonical registry unavailable: {exc}"],
        }

    if set(canonical) != set(TOPICS):
        errors.append("canonical registry must contain exactly the 12 expected topic IDs")

    checked = 0
    for topic_id in TOPICS:
        config_path = config_dir / f"{topic_id}.yaml"
        dossier_path = dossier_dir / f"{topic_id}.md"
        if not dossier_path.is_file():
            errors.append(f"{topic_id}: dossier file missing")
        if not config_path.is_file():
            errors.append(f"{topic_id}: YAML config missing")
            continue
        try:
            content = config_path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{topic_id}: config unreadable: {exc}")
            continue
        checked += 1
        errors.extend(validate_config(topic_id, content, canonical))

    return {
        "status": "STRUCTURE_PASS" if not errors and checked == 12 else "HOLD",
        "topic_count": checked,
        "expected_topic_count": 12,
        "canonical_identity_checked": True,
        "yaml_syntax_parser_used": False,
        "scientific_validity_verified": False,
        "training_authorized": False,
        "physical_validation": "NOT_PERFORMED",
        "novelty_clearance": "NOT_ESTABLISHED",
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    result = validate(args.root.resolve())
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "STRUCTURE_PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
