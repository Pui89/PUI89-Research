"""Frozen, leakage-resistant train/validation/test protocol manifests.

Whole scene/trajectory groups are assigned together. This module does not train
models, select hyperparameters, or authorize use of any dataset.
"""
from __future__ import annotations
import hashlib
import json
import math
from collections import defaultdict
from typing import Any, Iterable

_PARTITIONS = ("train", "validation", "test")


def _stable_hash(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def build_frozen_experiment_manifest(
    records: Iterable[dict[str, Any]], *, seed: int = 89,
    fractions: tuple[float, float, float] = (0.70, 0.15, 0.15),
) -> dict[str, Any]:
    """Create a reproducible group-isolated split and content fingerprint."""
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("seed must be an integer")
    if not isinstance(fractions, (tuple, list)) or len(fractions) != 3:
        raise ValueError("fractions must contain train, validation, test values")
    if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x <= 0 for x in fractions):
        raise ValueError("all split fractions must be finite positive numbers")
    total_fraction = sum(fractions)
    if abs(total_fraction - 1.0) > 1e-9:
        raise ValueError("split fractions must sum to 1")
    rows = list(records)
    if not rows:
        raise ValueError("records must not be empty")
    topic_codes, groups, seen_ids = set(), defaultdict(list), set()
    normalized = []
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError(f"record {index} must be an object")
        topic, group, record_id = row.get("topic_code"), row.get("sequence_id"), row.get("record_id")
        if not isinstance(topic, str) or not topic:
            raise ValueError(f"record {index} missing topic_code")
        if not isinstance(group, str) or not group:
            raise ValueError(f"record {index} missing sequence_id")
        if not isinstance(record_id, str) or not record_id:
            raise ValueError(f"record {index} missing record_id")
        if record_id in seen_ids:
            raise ValueError(f"duplicate record_id: {record_id}")
        seen_ids.add(record_id)
        topic_codes.add(topic)
        groups[group].append(record_id)
        normalized.append(row)
    if len(topic_codes) != 1:
        raise ValueError("one canonical topic per experiment is required")
    if len(groups) < 3:
        raise ValueError("at least three independent groups are required")

    targets = {name: float(fractions[i]) * len(rows) for i, name in enumerate(_PARTITIONS)}
    counts = {name: 0 for name in _PARTITIONS}
    assignments: dict[str, str] = {}
    # Largest groups first; stable seeded hash resolves equal-size ties.
    ordered = sorted(groups, key=lambda g: (-len(groups[g]), _stable_hash(f"{seed}|{g}")))
    for index, group in enumerate(ordered):
        if index < 3:
            partition = _PARTITIONS[index]
        else:
            partition = max(
                _PARTITIONS,
                key=lambda name: ((targets[name] - counts[name]) / max(targets[name], 1.0),
                                  -_PARTITIONS.index(name)),
            )
        assignments[group] = partition
        counts[partition] += len(groups[group])

    ids = {
        name: sorted(record_id for group, members in groups.items()
                     if assignments[group] == name for record_id in members)
        for name in _PARTITIONS
    }
    group_ids = {
        name: sorted(group for group, partition in assignments.items() if partition == name)
        for name in _PARTITIONS
    }
    id_sets = [set(ids[name]) for name in _PARTITIONS]
    group_sets = [set(group_ids[name]) for name in _PARTITIONS]
    if any(id_sets[i] & id_sets[j] for i in range(3) for j in range(i + 1, 3)):
        raise AssertionError("record leakage detected")
    if any(group_sets[i] & group_sets[j] for i in range(3) for j in range(i + 1, 3)):
        raise AssertionError("group leakage detected")

    canonical = ("".join(json.dumps(row, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False, allow_nan=False) + "\n"
                         for row in sorted(normalized, key=lambda item: item["record_id"]))).encode("utf-8")
    return {
        "schema_version": "pui89.frozen_experiment_manifest.v1",
        "topic_code": next(iter(topic_codes)),
        "seed": seed,
        "fractions_requested": dict(zip(_PARTITIONS, map(float, fractions))),
        "group_key": "sequence_id",
        "record_count": len(rows),
        "group_count": len(groups),
        "partition_record_counts": counts,
        "partition_group_counts": {name: len(group_ids[name]) for name in _PARTITIONS},
        "partition_record_ids": ids,
        "partition_group_ids": group_ids,
        "dataset_sha256": hashlib.sha256(canonical).hexdigest(),
        "split_algorithm": "largest_group_first_seeded_sha256_deficit_assignment_v1",
        "split_leakage_check": "PASS",
        "training_authorized": False,
        "hyperparameter_selection_authorized": False,
        "evidence_status": "SPLIT_MANIFEST_IMPLEMENTED_NOT_RUNTIME_VERIFIED",
        "limitations": [
            "Groups, not individual frames, are the unit of separation.",
            "The caller must ensure sequence_id denotes a complete independent scene or trajectory.",
            "The split does not establish class balance, distribution representativeness, or external validity.",
            "No training, tuning, or performance evaluation is performed.",
        ],
    }
