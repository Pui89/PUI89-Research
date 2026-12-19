#!/usr/bin/env python3
"""Offline, dependency-free consistency audit for the PUI89 12-topic registry.

Run from the repository root:
    python tools/pui89_fast_track_audit.py
    python tools/pui89_fast_track_audit.py --json

This is a static audit only. It does not access the network, GitHub APIs, datasets,
patents, or literature databases, and it does not claim novelty or validation.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EXPECTED_CODES = {
    "C01", "C02", "S01", "S02", "H01", "H02",
    "N01", "N02", "V01", "V02", "M01", "M02",
}
REGISTRY = Path("docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md")
RUNTIME_TOPICS = Path("src/pui89_core/topics.py")
GENERATOR = Path("src/pui89_core/topic_generators.py")
OLD_N02_TITLE = (
    "Motion-Compensated Environmental Hazard Attribution "
    "for Energy-Constrained Smart Luggage"
)
NEW_N02_TITLE = (
    "Thermal-Model Residual-Based Detection of Cooling Degradation "
    "and Energy-Aware Control in Mobile Edge-AI Luggage"
)


def read(path: Path) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"Required file missing: {path}")
    return path.read_text(encoding="utf-8")


def audit(root: Path) -> dict:
    findings: list[dict] = []

    def add(level: str, code: str, message: str) -> None:
        findings.append({"level": level, "code": code, "message": message})

    try:
        registry_text = read(root / REGISTRY)
        runtime_text = read(root / RUNTIME_TOPICS)
        generator_text = read(root / GENERATOR)
    except (OSError, UnicodeError) as exc:
        add("ERROR", "REQUIRED_FILE", str(exc))
        return {"status": "FAIL", "findings": findings, "counts": {}}

    registry_codes = set(re.findall(r"^\|\s*((?:C|S|H|N|V|M)\d{2})\s*\|", registry_text, re.M))
    runtime_codes = set(re.findall(r'Topic\("([CSVHNM]\d{2})"', runtime_text))
    generator_codes = set(re.findall(r'"([CSVHNM]\d{2})"\s*:', generator_text))

    for label, found in (
        ("registry", registry_codes),
        ("runtime", runtime_codes),
        ("generator allowlist", generator_codes),
    ):
        missing = sorted(EXPECTED_CODES - found)
        extra = sorted(found - EXPECTED_CODES)
        if missing or extra:
            add("ERROR", "TOPIC_SET_MISMATCH",
                f"{label}: missing={missing or 'none'}, extra={extra or 'none'}")
        else:
            add("PASS", "TOPIC_SET_MATCH", f"{label}: all 12 expected IDs present")

    if NEW_N02_TITLE not in registry_text:
        add("ERROR", "N02_REGISTRY_TITLE", "Canonical registry does not contain the proposed N02 title.")
    else:
        add("PASS", "N02_REGISTRY_TITLE", "Canonical registry contains the proposed thermal N02 title.")

    if NEW_N02_TITLE not in runtime_text:
        add("ERROR", "N02_RUNTIME_TITLE", "Runtime topic registry does not contain the proposed N02 title.")
    else:
        add("PASS", "N02_RUNTIME_TITLE", "Runtime topic registry contains the proposed thermal N02 title.")

    if '"N02": "AI NOMAD"' not in generator_text:
        add("ERROR", "N02_GENERATOR_MAPPING", "N02 is not mapped to AI NOMAD in the generator allowlist.")
    else:
        add("PASS", "N02_GENERATOR_MAPPING", "N02 maps to AI NOMAD; generator remains fail-closed.")

    if OLD_N02_TITLE in runtime_text or OLD_N02_TITLE in generator_text:
        add("ERROR", "RETIRED_N02_ACTIVE", "Retired motion-compensated N02 title remains in active runtime code.")
    else:
        add("PASS", "RETIRED_N02_ACTIVE", "Retired N02 title absent from active runtime code.")

    if "disabled-until-canonical-topic-contracts" not in generator_text:
        add("ERROR", "GENERATOR_SAFETY_GATE", "Legacy generator no longer advertises its disabled policy.")
    else:
        add("PASS", "GENERATOR_SAFETY_GATE", "Legacy label generation remains disabled pending reviewed GT contracts.")

    readme = root / "README.md"
    if readme.exists():
        readme_text = readme.read_text(encoding="utf-8")
        if "proposed 12-topic" not in readme_text.lower() or NEW_N02_TITLE not in readme_text:
            add("WARN", "README_ALIGNMENT", "README may not reflect the proposed 12-topic portfolio and N02 title.")
        else:
            add("PASS", "README_ALIGNMENT", "README reflects the proposed 12-topic portfolio and N02 title.")

    errors = sum(item["level"] == "ERROR" for item in findings)
    warnings = sum(item["level"] == "WARN" for item in findings)
    return {
        "status": "FAIL" if errors else ("CONDITIONAL" if warnings else "PASS"),
        "scope": "static repository consistency only",
        "counts": {"expected_topics": 12, "registry_topics": len(registry_codes),
                   "runtime_topics": len(runtime_codes), "generator_topics": len(generator_codes),
                   "errors": errors, "warnings": warnings},
        "findings": findings,
        "limitations": [
            "Does not run unit tests or execute model code.",
            "Does not check remote PR state, GitHub Actions, deployment, dataset rights, or file hashes.",
            "Does not perform literature or patent searches and cannot grant novelty clearance.",
            "Does not establish implementation, training, testing, physical performance, or validation.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Repository root.")
    args = parser.parse_args()
    result = audit(args.root.resolve())
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"PUI89 Fast-Track Static Audit: {result['status']}")
        print(json.dumps(result.get("counts", {}), indent=2))
        for item in result["findings"]:
            print(f"[{item['level']}] {item['code']}: {item['message']}")
        print("LIMITATION: static consistency audit only; no tests, novelty, rights or validation are implied.")
    return 1 if result["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
