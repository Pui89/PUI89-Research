"""Fail-closed legacy synthetic generator for the 12-topic portfolio.

Topic membership is current; label generation remains disabled until each topic's
canonical ground-truth contract is implemented and reviewed. Never use AI
predictions, human annotation, manual correction or pseudo-labels as ground truth.
"""
from typing import Any

GENERATOR_VERSION = "deprecated-legacy"
POLICY = "disabled-until-canonical-topic-contracts"
TOPIC_PRODUCTS = {
    "C01": "Coconut Harvest AI", "C02": "Coconut Harvest AI",
    "S01": "PUI89 Sentinel", "S02": "PUI89 Sentinel",
    "H01": "AI HOME", "H02": "AI HOME",
    "N01": "AI NOMAD", "N02": "AI NOMAD",
    "V01": "PUI89 AI Global SUV", "V02": "PUI89 AI Global SUV",
    "M01": "AI Step-Through Scooter", "M02": "AI Step-Through Scooter",
}


def _disabled(*args, **kwargs):
    raise RuntimeError(
        "Legacy synthetic generator disabled: canonical per-topic ground-truth "
        "contracts require implementation and review."
    )


def generate_topic_records(topic_code: str, count: int = 100, seed: int = 89) -> list[dict[str, Any]]:
    code = topic_code.upper()
    if code not in TOPIC_PRODUCTS:
        raise ValueError(f"Unknown PUI89 topic code: {topic_code}")
    return _disabled(topic_code, count, seed)


def canonical_jsonl(rows):
    return _disabled(rows)


def build_manifest(rows):
    return _disabled(rows)


def validate_topic_records(rows):
    return _disabled(rows)
