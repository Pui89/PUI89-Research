"""Leakage-resistant deterministic group splits for PUI89 synthetic experiments."""
from __future__ import annotations
import hashlib, math
from collections import Counter
from typing import Any, Iterable

def _bucket(group_id: str, seed: int) -> int:
    payload = f"pui89-group-split-v1|{seed}|{group_id}".encode("utf-8")
    return int.from_bytes(hashlib.sha256(payload).digest()[:8], "big") % 10000

def build_group_split(records: Iterable[dict[str, Any]], *, seed: int = 89,
                      test_fraction: float = 0.2) -> dict[str, Any]:
    """Assign complete sequence_id groups deterministically to train or test."""
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("seed must be an integer")
    if isinstance(test_fraction, bool) or not isinstance(test_fraction, (int, float)):
        raise ValueError("test_fraction must be a finite number")
    if not math.isfinite(test_fraction) or not 0.05 <= test_fraction <= 0.5:
        raise ValueError("test_fraction must be between 0.05 and 0.5")
    rows = list(records)
    if not rows:
        raise ValueError("records must not be empty")
    groups, topics = {}, set()
    for i, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError(f"record {i} must be an object")
        group, topic = row.get("sequence_id"), row.get("topic_code")
        if not isinstance(group, str) or not group:
            raise ValueError(f"record {i} missing sequence_id")
        if not isinstance(topic, str) or not topic:
            raise ValueError(f"record {i} missing topic_code")
        if not isinstance(row.get("record_id"), str) or not row["record_id"]:
            raise ValueError(f"record {i} missing record_id")
        groups.setdefault(group, []).append(row)
        topics.add(topic)
    if len(topics) != 1:
        raise ValueError("one topic per split is required")
    if len(groups) < 2:
        raise ValueError("at least two independent groups are required")
    threshold = round(float(test_fraction) * 10000)
    assignment = {g: ("test" if _bucket(g, seed) < threshold else "train")
                  for g in sorted(groups)}
    if "test" not in assignment.values():
        chosen = min(groups, key=lambda g: (_bucket(g, seed), g))
        assignment[chosen] = "test"
    if "train" not in assignment.values():
        chosen = max(groups, key=lambda g: (_bucket(g, seed), g))
        assignment[chosen] = "train"
    train_groups = sorted(g for g, v in assignment.items() if v == "train")
    test_groups = sorted(g for g, v in assignment.items() if v == "test")
    train_ids = [r["record_id"] for r in rows if assignment[r["sequence_id"]] == "train"]
    test_ids = [r["record_id"] for r in rows if assignment[r["sequence_id"]] == "test"]
    overlap = set(train_groups) & set(test_groups)
    if overlap:
        raise AssertionError("group leakage detected")
    return {
        "schema_version": "pui89.group_split.v1", "topic_code": next(iter(topics)),
        "seed": seed, "test_fraction_requested": float(test_fraction),
        "group_key": "sequence_id", "group_count": len(groups), "record_count": len(rows),
        "train_group_count": len(train_groups), "test_group_count": len(test_groups),
        "train_record_count": len(train_ids), "test_record_count": len(test_ids),
        "train_group_ids": train_groups, "test_group_ids": test_groups,
        "train_record_ids": train_ids, "test_record_ids": test_ids,
        "group_overlap_count": len(overlap),
        "partition_record_counts": dict(Counter(
            assignment[r["sequence_id"]] for r in rows)),
        "split_method": "sha256_stable_group_hash_whole_group_assignment",
        "training_authorized": False,
        "evidence_status": "IMPLEMENTED_NOT_RUNTIME_VERIFIED",
        "limitations": [
            "No model training or performance evaluation is performed.",
            "Independent single-sample scenes remain independent groups, not trajectories.",
            "For correlated trajectories, sequence_id must identify the entire trajectory.",
            "External validation and distribution-shift evaluation remain required."
        ]
    }
