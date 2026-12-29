"""Zero-cost fast-track coordinator for PUI89's 6-product × 12-topic portfolio.

Builds and schedules screening packets only. It does not download data, approve rights,
generate labels, train models, or claim scientific validation.
"""
from __future__ import annotations
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from typing import Any, Callable, Dict, List, Mapping, Sequence, Tuple

EXPECTED_PRODUCTS = 6
EXPECTED_TOPICS = 12
EXPECTED_WORKSTREAMS = EXPECTED_PRODUCTS * EXPECTED_TOPICS
CANONICAL_PRODUCTS = (
    "Coconut Harvest AI", "PUI89 Sentinel", "AI HOME", "AI-Mobile-Assistant-Robot",
    "PUI89 AI Global SUV", "AI Step-Through Scooter",
)
PIPELINE_WAVES = {
    1: ("video", "segmentation", "temporal"),
    2: ("depth", "lidar", "ros_bag"),
    3: ("sensor_fusion",),
}
REQUIRED_EXECUTION_GATES = (
    "rights_approved", "provenance_verified", "privacy_screened",
    "dataset_hash_verified", "ground_truth_method_approved",
)

@dataclass(frozen=True)
class WorkstreamPacket:
    workstream_id: str
    product: str
    topic_id: str
    title: str
    applicability: str
    lane: str
    next_action: str
    execution_gates: Tuple[str, ...] = REQUIRED_EXECUTION_GATES

def validate_portfolio(portfolio: Mapping[str, Any]) -> None:
    products, topics, workstreams = (
        portfolio.get("products", []), portfolio.get("topics", []),
        portfolio.get("workstreams", []),
    )
    if tuple(products) != CANONICAL_PRODUCTS:
        raise ValueError("Portfolio products must match the six canonical PUI89 product names and order")
    topic_ids = [t.get("id") for t in topics]
    if len(topic_ids) != EXPECTED_TOPICS or len(set(topic_ids)) != EXPECTED_TOPICS:
        raise ValueError("Portfolio must contain exactly twelve unique canonical topics")
    topic_owners = {t["id"]: t.get("product") for t in topics}
    if any(owner not in products for owner in topic_owners.values()):
        raise ValueError("Every canonical topic must name one of the six portfolio products")
    expected_ids = {"C01", "C02", "S01", "S02", "H01", "H02",
                    "N01", "N02", "V01", "V02", "M01", "M02"}
    if set(topic_ids) != expected_ids:
        raise ValueError("Portfolio topic IDs do not match canonical C01-M02 registry")
    if len(workstreams) != EXPECTED_WORKSTREAMS:
        raise ValueError("Portfolio must contain exactly 72 product-topic workstreams")
    keys = [(w.get("product"), w.get("topic_id")) for w in workstreams]
    expected = {(p, t) for p in products for t in topic_ids}
    if len(set(keys)) != EXPECTED_WORKSTREAMS or set(keys) != expected:
        raise ValueError("Workstreams must cover every product × topic pair exactly once")
    for item in workstreams:
        topic_id, product = item["topic_id"], item["product"]
        owner = topic_owners[topic_id]
        if item.get("topic_owner_product") != owner:
            raise ValueError(f"{topic_id} has an inconsistent topic_owner_product")
        expected_applicability = "PRIMARY" if product == owner else "ADAPTATION_REVIEW_REQUIRED"
        if item.get("applicability") != expected_applicability:
            raise ValueError(
                f"{product} × {topic_id} must use {expected_applicability}; "
                "owner-product status cannot be reassigned silently"
            )

def build_packets(portfolio: Mapping[str, Any]) -> List[WorkstreamPacket]:
    """Create all 72 packets; adaptation review is never silently bypassed."""
    validate_portfolio(portfolio)
    topics = {t["id"]: t for t in portfolio["topics"]}
    packets = []
    for index, item in enumerate(portfolio["workstreams"], start=1):
        topic = topics[item["topic_id"]]
        applicability = item.get("applicability", "UNSPECIFIED")
        if applicability == "PRIMARY":
            lane, action = "PRIMARY_FAST_TRACK", "parallel_topic_screen"
        elif applicability == "ADAPTATION_REVIEW_REQUIRED":
            lane, action = "ADAPTATION_GATE", "parallel_adaptation_screen"
        else:
            lane, action = "HOLD_UNSPECIFIED_APPLICABILITY", "resolve_applicability"
        packets.append(WorkstreamPacket(
            f"WS-{index:02d}-{item['topic_id']}", item["product"],
            item["topic_id"], topic["title"], applicability, lane, action,
        ))
    return packets

def execution_gate_report(approvals: Mapping[str, bool]) -> Dict[str, Any]:
    """Missing or false approvals block execution."""
    blocked = [gate for gate in REQUIRED_EXECUTION_GATES if approvals.get(gate) is not True]
    return {
        "execution_authorized": not blocked,
        "passed": [g for g in REQUIRED_EXECUTION_GATES if approvals.get(g) is True],
        "blocked": blocked,
    }

def run_parallel_screening(
    packets: Sequence[WorkstreamPacket],
    screen: Callable[[WorkstreamPacket], Any],
    max_workers: int = 12,
) -> Dict[str, Any]:
    """Run independent screening callbacks concurrently; never runs training."""
    if max_workers < 1:
        raise ValueError("max_workers must be at least one")
    results, errors = {}, {}
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        future_map = {pool.submit(screen, p): p for p in packets}
        for future in as_completed(future_map):
            packet = future_map[future]
            try:
                results[packet.workstream_id] = future.result()
            except Exception as exc:
                errors[packet.workstream_id] = f"{type(exc).__name__}: {exc}"
    return {
        "submitted": len(packets), "completed": len(results), "failed": len(errors),
        "results": results, "errors": errors,
        "training_started": False, "dataset_download_started": False,
    }

def build_execution_blueprint(portfolio: Mapping[str, Any], max_workers: int = 12) -> Dict[str, Any]:
    if not 1 <= max_workers <= EXPECTED_WORKSTREAMS:
        raise ValueError("max_workers must be between 1 and 72")
    packets = build_packets(portfolio)
    lanes = {
        name: sum(p.lane == name for p in packets)
        for name in ("PRIMARY_FAST_TRACK", "ADAPTATION_GATE", "HOLD_UNSPECIFIED_APPLICABILITY")
    }
    return {
        "mode": "FAST_TRACK_PARALLEL_SCREENING",
        "products": EXPECTED_PRODUCTS, "topics": EXPECTED_TOPICS,
        "workstreams": len(packets), "max_workers": max_workers,
        "parallel_screening": True,
        "pipeline_waves": {str(k): list(v) for k, v in PIPELINE_WAVES.items()},
        "lanes": lanes, "execution_gates": list(REQUIRED_EXECUTION_GATES),
        "packets": [asdict(p) for p in packets],
        "training_started": False, "dataset_download_started": False,
        "evidence_status": "PLAN_GENERATED_NOT_EXECUTED",
    }
