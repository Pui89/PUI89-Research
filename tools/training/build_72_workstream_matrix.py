#!/usr/bin/env python3
"""Build and validate the PUI89 6-product x 12-topic execution matrix."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "tools/training/workstream_label_schemas.json"
DEFAULT_OUTPUT = ROOT / "tools/training/pui89_72_workstream_matrix.json"

def build(registry_path=REGISTRY):
    schemas = json.loads(Path(registry_path).read_text(encoding="utf-8"))["workstreams"]
    if len(schemas) != 12:
        raise ValueError("Expected exactly 12 canonical research topics")
    products = [
        ("coconut-harvest-ai", "Coconut Harvest AI"),
        ("sentinel", "PUI89 Sentinel"),
        ("ai-home", "AI HOME"),
        ("ai-nomad", "AI NOMAD"),
        ("global-suv", "PUI89 AI Global SUV"),
        ("step-through-scooter", "PUI89 AI Step-Through Scooter"),
    ]
    rows = []
    for product_id, product_name in products:
        for schema in schemas:
            native = product_id == schema["product_id"]
            topic_id = schema["id"]
            rows.append({
                "workstream_id": f"{product_id}__{topic_id}",
                "product_id": product_id,
                "product_name": product_name,
                "research_topic_id": topic_id,
                "canonical_owner_product_id": schema["product_id"],
                "task_type": schema["task_type"],
                "relationship": "NATIVE" if native else "TRANSFER_CANDIDATE",
                "execution_status": "SCHEMA_DEFINED_NOT_DATA_READY" if native else "HOLD_ADAPTER_AND_SAFETY_REVIEW",
                "required_gates": [
                    "asset_rights_and_provenance", "privacy_and_jurisdiction",
                    "annotation_qc", "product_adapter_validation",
                    "founder_training_approval", "approved_backend"
                ],
                "data_assets_approved": 0,
                "production_models_approved": 0,
                "label_schema_ref": f"tools/training/workstream_label_schemas.json#{topic_id}",
                "note": (
                    "Canonical topic schema only; no approved data or trained model is implied."
                    if native else
                    "Research transfer candidate only; require product-specific labels, safety limits and adapter validation before execution."
                )
            })
    if len(rows) != 72:
        raise AssertionError(f"Expected 72 product-topic slots, got {len(rows)}")
    if sum(r["relationship"] == "NATIVE" for r in rows) != 12:
        raise AssertionError("Expected 12 native topic-owner slots")
    return {
        "schema_version": "1.0",
        "status": "72_SLOT_EXECUTION_MATRIX_NOT_TRAINING_READY",
        "product_count": 6,
        "canonical_research_topic_count": 12,
        "workstream_count": 72,
        "native_workstream_count": 12,
        "transfer_candidate_count": 60,
        "policy": "The 72 slots are the Cartesian product of six products and twelve topics. The twelve canonical topics retain their owner-product mapping; the other sixty are transfer candidates, not approved use cases.",
        "products": [{"id": p, "name": n} for p, n in products],
        "research_topics": [
            {"id": s["id"], "title": s.get("title", s["id"]),
             "canonical_owner_product_id": s["product_id"], "task_type": s["task_type"]}
            for s in schemas
        ],
        "workstreams": rows
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=REGISTRY)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    payload = build(args.registry)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8")
    print(f"PASS: generated {payload['workstream_count']} slots "
          f"({payload['native_workstream_count']} native, "
          f"{payload['transfer_candidate_count']} transfer candidates).")
    print("NOT TRAINING READY: matrix generation does not approve assets, models, training or deployment.")

if __name__ == "__main__":
    main()
