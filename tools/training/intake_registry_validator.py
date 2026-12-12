"""Fail-closed structural validation for the PUI89 intake registry."""
from __future__ import annotations

EXPECTED_WORKSTREAMS = {f"T{i:02d}" for i in range(1, 13)}
EXPECTED_PRODUCTS = {
    "COCONUT_HARVEST_AI", "PUI89_SENTINEL", "AI_HOME", "AI_NOMAD",
    "PUI89_AI_GLOBAL_SUV", "PUI89_AI_STEP_THROUGH_SCOOTER",
}


def validate_registry(data: dict) -> list[str]:
    errors: list[str] = []
    products = data.get("products", [])
    workstreams = data.get("workstream_status", [])
    datasets = data.get("datasets", [])
    product_ids = [p.get("product_id") for p in products]
    status_ids = [w.get("workstream_id") for w in workstreams]

    if len(products) != 6 or set(product_ids) != EXPECTED_PRODUCTS or len(set(product_ids)) != len(product_ids):
        errors.append("products must contain the six expected unique product IDs")
    if len(workstreams) != 12 or set(status_ids) != EXPECTED_WORKSTREAMS or len(set(status_ids)) != len(status_ids):
        errors.append("workstream_status must contain unique T01-T12 entries")

    mapped: list[str] = []
    product_for_workstream: dict[str, str] = {}
    for product in products:
        ids = product.get("workstreams", [])
        if len(ids) != 2 or len(set(ids)) != 2:
            errors.append(f"{product.get('product_id')} must map exactly two unique workstreams")
        for workstream_id in ids:
            if workstream_id in product_for_workstream:
                errors.append(f"{workstream_id} is mapped to more than one product")
            product_for_workstream[workstream_id] = product.get("product_id")
            mapped.append(workstream_id)
    if set(mapped) != EXPECTED_WORKSTREAMS or len(mapped) != 12:
        errors.append("product mappings must cover T01-T12 exactly once")

    for row in workstreams:
        wsid = row.get("workstream_id")
        if product_for_workstream.get(wsid) != row.get("product_id"):
            errors.append(f"{wsid} product_id does not match product mapping")
    for dataset in datasets:
        unknown = set(dataset.get("intended_workstreams", [])) - EXPECTED_WORKSTREAMS
        if unknown:
            errors.append(f"{dataset.get('dataset_id')} references unknown workstreams: {sorted(unknown)}")
        if dataset.get("training_status") == "APPROVED" and dataset.get("quarantine_status") != "PASSED":
            errors.append(f"{dataset.get('dataset_id')} cannot be training-approved before quarantine passes")
        if dataset.get("quarantine_status") == "NOT_DOWNLOADED" and dataset.get("training_status") != "NOT_APPROVED":
            errors.append(f"{dataset.get('dataset_id')} cannot be training-approved when not downloaded")

    policy = data.get("policy", {})
    if not policy.get("commercial_use_only") or not policy.get("ai_training_and_adaptation_permission_required"):
        errors.append("commercial-use and AI-training/adaptation rights gates must remain enabled")
    if not policy.get("zero_cost_only") or not policy.get("quarantine_before_training"):
        errors.append("zero-cost and quarantine-before-training gates must remain enabled")
    if not policy.get("capture_origin_exception") or not policy.get("prohibited_jurisdictions_scope"):
        errors.append("China-origin screening exception and prohibited-jurisdiction scope must be explicit")
    return errors
