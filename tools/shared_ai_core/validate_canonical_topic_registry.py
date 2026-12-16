#!/usr/bin/env python3
"""Validate canonical topic metadata across registry, portfolio and runtime.

Run from repository root:
    python tools/shared_ai_core/validate_canonical_topic_registry.py

Standard-library metadata check only. It does not validate scientific novelty,
rights, ground-truth physics, dataset acquisition, training or experiments.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md"
PORTFOLIO = ROOT / "tools/shared_ai_core/portfolio_12x6.json"
RUNTIME = ROOT / "src/pui89_core/topics.py"
PIPELINE = ROOT / "tools/shared_ai_core/pipeline_registry.py"
ORCHESTRATOR = ROOT / "tools/shared_ai_core/portfolio_orchestrator.py"

EXPECTED_PRODUCTS = {
    "C01": "Coconut Harvest AI", "C02": "Coconut Harvest AI",
    "S01": "PUI89 Sentinel", "S02": "PUI89 Sentinel",
    "H01": "AI HOME", "H02": "AI HOME",
    "N01": "AI NOMAD", "N02": "AI NOMAD",
    "V01": "PUI89 AI Global SUV", "V02": "PUI89 AI Global SUV",
    "M01": "AI Step-Through Scooter", "M02": "AI Step-Through Scooter",
}
LEGACY_ACTIVE_TITLES = (
    "Learning Adaptive Wheel–Terrain Interaction for a Compact Four-Wheel Mobile Assistant",
    "Uncertainty-Aware Traversability and Mobility-Failure Prediction for Four-Wheel Outdoor Robots",
)


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def main() -> None:
    required = (REGISTRY, PORTFOLIO, RUNTIME, PIPELINE, ORCHESTRATOR)
    for path in required:
        if not path.is_file():
            fail(f"missing required file: {path.relative_to(ROOT)}")

    registry_text = REGISTRY.read_text(encoding="utf-8")
    rows = re.findall(
        r"^\| (C01|C02|S01|S02|H01|H02|N01|N02|V01|V02|M01|M02) \| ([^|]+) \| ([^|]+) \|",
        registry_text,
        flags=re.MULTILINE,
    )
    canonical = {}
    for topic_id, product, title in rows:
        if topic_id in canonical:
            fail(f"duplicate registry ID: {topic_id}")
        canonical[topic_id] = (product.strip(), title.strip())

    if set(canonical) != set(EXPECTED_PRODUCTS):
        fail(f"registry IDs mismatch: found {sorted(canonical)}")
    for topic_id, expected_product in EXPECTED_PRODUCTS.items():
        if canonical[topic_id][0] != expected_product:
            fail(f"{topic_id} product mismatch in registry")

    portfolio = json.loads(PORTFOLIO.read_text(encoding="utf-8"))
    if portfolio.get("canonical_registry") != str(REGISTRY.relative_to(ROOT)):
        fail("portfolio JSON does not point to canonical registry")
    topics = portfolio.get("topics", [])
    if len(topics) != 12:
        fail(f"expected 12 topic records, found {len(topics)}")
    by_id = {item.get("id"): item for item in topics}
    if len(by_id) != 12 or set(by_id) != set(canonical):
        fail("portfolio topic IDs are duplicated or differ from registry")

    for topic_id, (product, title) in canonical.items():
        item = by_id[topic_id]
        if item.get("product") != product or item.get("title") != title:
            fail(f"portfolio topic metadata mismatch: {topic_id}")

    workstreams = portfolio.get("workstreams", [])
    if len(workstreams) != 72:
        fail(f"expected 72 workstream rows, found {len(workstreams)}")
    for row in workstreams:
        topic_id = row.get("topic_id")
        if topic_id not in canonical:
            fail(f"unknown workstream topic ID: {topic_id}")
        if row.get("title") != canonical[topic_id][1]:
            fail(f"workstream title mismatch: {topic_id}")

    runtime_text = RUNTIME.read_text(encoding="utf-8")
    for topic_id, (product, title) in canonical.items():
        pattern = rf'Topic\("{topic_id}",\s*"{re.escape(product)}",\s*"{re.escape(title)}"'
        if not re.search(pattern, runtime_text):
            fail(f"runtime registry mismatch: {topic_id}")

    pipeline_text = PIPELINE.read_text(encoding="utf-8")
    pipeline_ids = set(re.findall(
        r'^    "(C01|C02|S01|S02|H01|H02|N01|N02|V01|V02|M01|M02)":',
        pipeline_text, flags=re.MULTILINE
    ))
    if pipeline_ids != set(canonical):
        fail(f"pipeline routing IDs differ from canonical registry: {sorted(pipeline_ids)}")

    orchestrator_text = ORCHESTRATOR.read_text(encoding="utf-8")
    orchestrator_ids = set(re.findall(
        r'^ "(C01|C02|S01|S02|H01|H02|N01|N02|V01|V02|M01|M02)":',
        orchestrator_text, flags=re.MULTILINE
    ))
    if orchestrator_ids != set(canonical):
        fail(f"orchestrator metric contracts differ from canonical registry: {sorted(orchestrator_ids)}")

    for legacy in LEGACY_ACTIVE_TITLES:
        if legacy in registry_text or legacy in runtime_text:
            fail("deprecated AI NOMAD title appears in an active canonical source")

    print("PASS: 12 unique canonical topic IDs")
    print("PASS: 6 products × 2 topics")
    print("PASS: portfolio JSON has 12 topic records and 72 aligned workstreams")
    print("PASS: runtime topic metadata matches canonical registry")
    print("PASS: pipeline routing and orchestrator metric contracts cover all canonical topics")
    print("PASS: deprecated N01/N02 titles absent from active canonical sources")
    print("NOTE: metadata consistency only; no scientific, rights, dataset, training or validation claim")


if __name__ == "__main__":
    main()
