"""Fail-closed structural validator for the PUI89 12-topic / 6-product registry."""
from __future__ import annotations
import argparse, json
from pathlib import Path

EXPECTED_PRODUCTS = {"C", "S", "H", "N", "V", "M"}
EXPECTED_TOPICS = {"C01", "C02", "S01", "S02", "H01", "H02", "N01", "N02", "V01", "V02", "M01", "M02"}
REQUIRED_TOPIC_FIELDS = {"id", "product_id", "title", "synthetic_strategy", "ground_truth", "primary_metrics", "baseline", "gate"}

def validate(data):
    errors = []
    programme = data.get("programme", {})
    if programme.get("products") != 6 or programme.get("topics") != 12:
        errors.append("programme must declare exactly six products and twelve topics")
    if programme.get("execution_mode") != "PARALLEL":
        errors.append("execution_mode must be PARALLEL")
    for flag in ("human_annotation", "pseudo_labels", "manual_label_correction"):
        if programme.get(flag) is not False:
            errors.append(f"{flag} must remain false")
    products = data.get("products", [])
    product_ids = [p.get("id") for p in products]
    if set(product_ids) != EXPECTED_PRODUCTS or len(product_ids) != 6:
        errors.append("product registry must contain exactly C,S,H,N,V,M")
    topics = data.get("topics", [])
    topic_ids = [t.get("id") for t in topics]
    if set(topic_ids) != EXPECTED_TOPICS or len(topic_ids) != 12:
        errors.append("topic registry must contain exactly the twelve canonical IDs")
    mapping = {p.get("id"): set(p.get("topics", [])) for p in products}
    for topic in topics:
        missing = REQUIRED_TOPIC_FIELDS - set(topic)
        if missing:
            errors.append(f"{topic.get('id')}: missing fields {sorted(missing)}")
            continue
        if topic["product_id"] not in EXPECTED_PRODUCTS:
            errors.append(f"{topic['id']}: unknown product_id")
        elif topic["id"] not in mapping[topic["product_id"]]:
            errors.append(f"{topic['id']}: product/topic mapping mismatch")
        if not topic["synthetic_strategy"].strip() or not topic["ground_truth"].strip():
            errors.append(f"{topic['id']}: synthetic strategy and ground truth are mandatory")
        if not topic["primary_metrics"] or not topic["baseline"].strip():
            errors.append(f"{topic['id']}: metrics and baseline are mandatory")
    for product_id, mapped in mapping.items():
        actual = {t.get("id") for t in topics if t.get("product_id") == product_id}
        if mapped != actual or len(mapped) != 2:
            errors.append(f"{product_id}: exactly two correctly mapped topics required")
    return {"status": "PASS" if not errors else "FAIL", "products": len(products), "topics": len(topics), "errors": errors}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("registry", type=Path)
    args = parser.parse_args()
    data = json.loads(args.registry.read_text(encoding="utf-8"))
    result = validate(data)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
