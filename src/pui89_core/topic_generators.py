"""Deprecated legacy synthetic generator.

The former generator encoded obsolete topic scopes and included retired N02.
It is deliberately fail-closed until canonical per-topic ground-truth contracts
are implemented and reviewed. Do not use this module to create research labels.
"""
from typing import Any

GENERATOR_VERSION = "deprecated-legacy"
POLICY = "disabled-until-canonical-topic-contracts"
TOPIC_PRODUCTS = {
    "C01": "Coconut Harvest AI", "C02": "Coconut Harvest AI",
    "S01": "PUI89 Sentinel", "S02": "PUI89 Sentinel",
    "H01": "AI HOME", "H02": "AI HOME", "N01": "AI NOMAD",
    "V01": "PUI89 AI Global SUV", "V02": "PUI89 AI Global SUV",
    "M01": "AI Step-Through Scooter", "M02": "AI Step-Through Scooter",
}

def _disabled(*args, **kwargs):
    raise RuntimeError("Legacy synthetic generator disabled: topic scopes/GT contracts require canonical 11-topic migration.")

def generate_topic_records(topic_code: str, count: int = 100, seed: int = 89) -> list[dict[str, Any]]:
    if topic_code.upper() == "N02":
        raise ValueError("N02 is retired and is not part of the active PUI89 portfolio.")
    if topic_code.upper() not in TOPIC_PRODUCTS:
        raise ValueError(f"Unknown or retired PUI89 topic code: {topic_code}")
    return _disabled(topic_code, count, seed)

def canonical_jsonl(rows):
    return _disabled(rows)

def build_manifest(rows):
    return _disabled(rows)

def validate_topic_records(rows):
    return _disabled(rows)
