#!/usr/bin/env python3
"""Validate PUI89's six-product/twelve-topic portfolio and emit a parallel work plan."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "research" / "pui89_6_product_12_topic_portfolio.json"
CANONICAL = {"C01", "C02", "S01", "S02", "H01", "H02", "N01", "N02", "V01", "V02", "M01", "M02"}

def validate(data):
    errors = []
    products = data.get("products", [])
    topics = data.get("topics", [])
    if len(products) != 6:
        errors.append("Expected exactly six products.")
    if len(topics) != 12:
        errors.append("Expected exactly twelve topics.")
    pids = [p.get("id") for p in products]
    tids = [t.get("id") for t in topics]
    if len(set(pids)) != len(pids):
        errors.append("Duplicate product IDs.")
    if len(set(tids)) != len(tids):
        errors.append("Duplicate topic IDs.")
    if set(tids) != CANONICAL:
        errors.append("Topic IDs differ from canonical C01-M02 registry.")
    owner_ids = set(pids)
    for product in products:
        owned = product.get("topics", [])
        if len(owned) != 2:
            errors.append(product.get("id", "?") + " must own exactly two topics.")
        for topic_id in owned:
            matches = [t for t in topics if t.get("id") == topic_id and t.get("product_id") == product.get("id")]
            if len(matches) != 1:
                errors.append(product.get("id", "?") + "/" + topic_id + " ownership mismatch.")
    for topic in topics:
        if topic.get("product_id") not in owner_ids:
            errors.append(topic.get("id", "?") + " has unknown product owner.")
        if topic.get("execution_status") != "NOT_RUN":
            errors.append(topic.get("id", "?") + " initial status must remain NOT_RUN.")
    flattened = [topic_id for product in products for topic_id in product.get("topics", [])]
    if sorted(flattened) != sorted(tids):
        errors.append("Every topic must be assigned exactly once.")
    if data.get("shared_ai_core", {}).get("is_product") is not False:
        errors.append("Shared AI Core must not be a seventh product.")
    if len(data.get("execution_lanes", [])) != 4:
        errors.append("Exactly four parallel execution lanes are required.")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT)
    parser.add_argument("--output", type=Path, default=Path("runs/pui89_parallel_portfolio_plan.json"))
    args = parser.parse_args()
    data = json.loads(args.manifest.read_text(encoding="utf-8"))
    errors = validate(data)
    if errors:
        print(json.dumps({"status": "FAIL", "errors": errors}, indent=2))
        return 2
    plan = {
        "schema_version": "1.0",
        "programme": "PUI89",
        "plan_status": "PLANNED_NOT_EXECUTED",
        "product_count": 6,
        "topic_count": 12,
        "topic_work_packages": [
            {"topic_id": topic["id"], "title": topic["title"], "product_id": topic["product_id"],
             "parallel_lanes": [lane["id"] for lane in data["execution_lanes"]],
             "status": "NOT_RUN", "next_gate": "GENERATE_AND_AUDIT_SYNTHETIC_DATA"}
            for topic in data["topics"]
        ],
        "products": [
            {"product_id": product["id"], "name": product["name"], "topics": product["topics"],
             "status": "CONCEPT_ONLY"}
            for product in data["products"]
        ],
        "shared_ai_core_slots": data["shared_ai_core"]["product_topic_infrastructure_slots"],
        "note": "A plan is not evidence of execution, training, physical validation or Q1 readiness."
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "plan_status": plan["plan_status"],
        "products": 6, "topics": 12, "topic_work_packages": 12, "output": str(args.output)}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
