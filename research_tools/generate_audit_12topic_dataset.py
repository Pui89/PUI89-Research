#!/usr/bin/env python3
"""Generate and fail-closed audit all 12 PUI89 structured synthetic datasets.

Outputs are synthetic tabular/geometry records, not rendered imagery or physical
sensor captures. A successful run does not authorize model training.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_core.topic_generators import (  # noqa: E402
    GENERATOR_VERSION,
    TOPIC_PRODUCTS,
    build_manifest,
    canonical_jsonl,
    generate_topic_records,
    validate_topic_records,
)
from pui89_core.synthetic_semantics import validate_semantic_records  # noqa: E402

PIPELINE_VERSION = "1.0.0"
SPLIT_POLICY = "scenario_group_hash_70_15_15_v1"


def _split(topic: str, sequence_id: str) -> str:
    # Reserve the first three groups so even a small smoke run has all splits.
    group_index = int(sequence_id.rsplit("-", 1)[-1])
    if group_index == 0:
        return "train"
    if group_index == 1:
        return "validation"
    if group_index == 2:
        return "test"
    digest = hashlib.sha256(f"{topic}:{sequence_id}".encode("utf-8")).hexdigest()
    bucket = int(digest[:8], 16) % 100
    return "train" if bucket < 70 else "validation" if bucket < 85 else "test"


def build_topic_artifacts(topic: str, count: int, seed: int) -> tuple[bytes, dict[str, Any]]:
    rows = generate_topic_records(topic, count=count, seed=seed)
    for row in rows:
        row["split"] = _split(topic, row["sequence_id"])

    structural = validate_topic_records(rows)
    semantic = validate_semantic_records(rows)
    if structural["status"] != "PASS" or semantic["status"] != "PASS":
        raise ValueError(
            f"{topic} failed closed: structural={structural['errors'][:5]}, "
            f"semantic={semantic['errors'][:5]}"
        )

    payload = canonical_jsonl(rows)
    split_counts = dict(Counter(row["split"] for row in rows))
    groups: dict[str, set[str]] = {}
    for row in rows:
        groups.setdefault(row["sequence_id"], set()).add(row["split"])
    if any(len(assignments) != 1 for assignments in groups.values()):
        raise ValueError(f"{topic} has scenario-group split leakage")
    if set(split_counts) != {"train", "validation", "test"}:
        raise ValueError(f"{topic} does not populate all three data splits")

    base_manifest = build_manifest(rows)
    artifact = {
        **base_manifest,
        "pipeline_version": PIPELINE_VERSION,
        "split_policy": SPLIT_POLICY,
        "split_record_counts": split_counts,
        "split_group_counts": {
            split: sum(split in values for values in groups.values())
            for split in ("train", "validation", "test")
        },
        "sha256_jsonl": hashlib.sha256(payload).hexdigest(),
        "structural_audit": {
            "status": structural["status"],
            "records_checked": structural["records_checked"],
        },
        "semantic_audit": {
            "status": semantic["status"],
            "records_checked": semantic["records_checked"],
            "errors": semantic["errors"],
            "scope": semantic["scope"],
        },
        "training_authorized": False,
        "physical_validation": "NOT_PERFORMED",
        "model_training": "NOT_PERFORMED",
    }
    return payload, artifact


def _build_topic_task(task: tuple[str, int, int]) -> tuple[str, bytes, dict[str, Any]]:
    topic, count, topic_seed = task
    payload, artifact = build_topic_artifacts(topic, count, topic_seed)
    return topic, payload, artifact


def generate_all(
    output_dir: Path, count: int, seed: int, workers: int = 12
) -> dict[str, Any]:
    if type(count) is not int or count < 120:
        raise ValueError("count must be an integer >=120 to support meaningful grouped splits")
    if type(seed) is not int:
        raise ValueError("seed must be an integer")
    if type(workers) is not int or workers < 1 or workers > len(TOPIC_PRODUCTS):
        raise ValueError(f"workers must be an integer between 1 and {len(TOPIC_PRODUCTS)}")
    if output_dir.exists():
        if not output_dir.is_dir():
            raise NotADirectoryError(f"output path is not a directory: {output_dir}")
        if any(output_dir.iterdir()):
            raise FileExistsError(
                f"output directory is not empty: {output_dir}; use a new run directory"
            )
    else:
        output_dir.mkdir(parents=True, exist_ok=False)
    tasks = [
        (topic, count, seed + index * 100_003)
        for index, topic in enumerate(TOPIC_PRODUCTS)
    ]
    # Each topic has an independent seed and output file. Process workers provide
    # real CPU parallelism; results are written in canonical registry order.
    if workers == 1:
        results = map(_build_topic_task, tasks)
        executor = None
    else:
        executor = ProcessPoolExecutor(max_workers=workers)
        results = executor.map(_build_topic_task, tasks)
    topic_artifacts: dict[str, Any] = {}
    total = 0
    try:
        for topic, payload, artifact in results:
            filename = f"{topic}.jsonl"
            destination = output_dir / filename
            fd, temporary = tempfile.mkstemp(prefix=f".{topic}.", suffix=".tmp", dir=output_dir)
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(payload)
                    stream.flush()
                    os.fsync(stream.fileno())
                os.replace(temporary, destination)
            finally:
                if os.path.exists(temporary):
                    os.unlink(temporary)
            artifact["path"] = filename
            artifact["bytes"] = len(payload)
            topic_artifacts[topic] = artifact
            total += artifact["record_count"]
    finally:
        if executor is not None:
            executor.shutdown(wait=True, cancel_futures=True)

    manifest = {
        "manifest_version": 1,
        "pipeline_version": PIPELINE_VERSION,
        "generator_version": GENERATOR_VERSION,
        "seed": seed,
        "records_per_topic": count,
        "total_records": total,
        "topic_count": len(topic_artifacts),
        "topics": topic_artifacts,
        "label_policy": {
            "human_annotation": False,
            "manual_label_correction": False,
            "ai_pseudo_labels": False,
            "unsupported_ground_truth": "UNKNOWN",
        },
        "evidence_boundary": (
            "Structured synthetic records only. Not rendered RGB/video, CAD/mesh, "
            "physical sensor data, simulator-fidelity validation, model evaluation, "
            "or physical validation."
        ),
        "training_authorized": False,
        "physical_validation": "NOT_PERFORMED",
        "model_training": "NOT_PERFORMED",
    }
    manifest_path = output_dir / "manifest.json"
    temporary_manifest = output_dir / ".manifest.json.tmp"
    temporary_manifest.write_text(
        json.dumps(manifest, sort_keys=True, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    os.replace(temporary_manifest, manifest_path)
    return manifest


def _audit_topic_task(task: tuple[str, dict[str, Any], str]) -> tuple[str, int, list[str]]:
    topic, metadata, output_dir = task
    problems: list[str] = []
    root = Path(output_dir).resolve()
    # Only the canonical per-topic filename is accepted. This prevents manifest
    # paths from escaping the run directory or redirecting workers through symlinks.
    expected_name = f"{topic}.jsonl"
    relative_name = metadata.get("path")
    if relative_name != expected_name:
        return topic, 0, [f"{topic}:invalid_artifact_path"]
    path = root / expected_name
    if path.is_symlink() or not path.is_file() or path.resolve().parent != root:
        return topic, 0, [f"{topic}:file_missing_or_unsafe"]
    expected_hash = metadata.get("sha256_jsonl")
    if (not isinstance(expected_hash, str) or len(expected_hash) != 64
        or any(character not in "0123456789abcdef" for character in expected_hash)):
        return topic, 0, [f"{topic}:invalid_manifest_hash"]
    payload = path.read_bytes()
    if hashlib.sha256(payload).hexdigest() != expected_hash:
        return topic, 0, [f"{topic}:sha256_mismatch"]
    try:
        rows = [json.loads(line) for line in payload.decode("utf-8").splitlines() if line.strip()]
    except (UnicodeDecodeError, json.JSONDecodeError):
        return topic, 0, [f"{topic}:invalid_jsonl"]
    if not all(isinstance(row, dict) for row in rows):
        return topic, 0, [f"{topic}:invalid_record_shape"]
    if type(metadata.get("record_count")) is not int or len(rows) != metadata.get("record_count"):
        problems.append(f"{topic}:record_count_mismatch")
    structural = validate_topic_records(rows)
    semantic = validate_semantic_records(rows)
    if structural["status"] != "PASS":
        problems.extend(f"{topic}:structural:{item}" for item in structural["errors"][:10])
    if semantic["status"] != "PASS":
        problems.extend(f"{topic}:semantic:{item}" for item in semantic["errors"][:10])
    groups: dict[str, set[str]] = {}
    split_counts = Counter()
    for row in rows:
        sequence_id = row.get("sequence_id")
        split = row.get("split")
        if not isinstance(sequence_id, str) or split not in {"train", "validation", "test"}:
            problems.append(f"{topic}:invalid_group_or_split_field")
            continue
        split_counts[split] += 1
        groups.setdefault(sequence_id, set()).add(split)
    if any(len(splits) != 1 for splits in groups.values()):
        problems.append(f"{topic}:scenario_group_split_leakage")
    if set(split_counts) != {"train", "validation", "test"}:
        problems.append(f"{topic}:missing_or_invalid_split")
    if metadata.get("split_record_counts") != dict(split_counts):
        problems.append(f"{topic}:split_record_counts_mismatch")
    actual_group_counts = {
        split: sum(split in assignments for assignments in groups.values())
        for split in ("train", "validation", "test")
    }
    if metadata.get("split_group_counts") != actual_group_counts:
        problems.append(f"{topic}:split_group_counts_mismatch")
    return topic, len(rows), problems


def validate_manifest_envelope(manifest: Any) -> list[str]:
    """Validate portfolio-level manifest claims before trusting per-topic files."""
    problems: list[str] = []
    if not isinstance(manifest, dict):
        return ["manifest_not_object"]
    if type(manifest.get("manifest_version")) is not int or manifest["manifest_version"] != 1:
        problems.append("manifest_version_invalid")
    if manifest.get("pipeline_version") != PIPELINE_VERSION:
        problems.append("pipeline_version_mismatch")
    if not isinstance(manifest.get("generator_version"), str) or not manifest["generator_version"].strip():
        problems.append("generator_version_missing")
    seed = manifest.get("seed")
    if type(seed) is not int:
        problems.append("seed_invalid")
    count = manifest.get("records_per_topic")
    if type(count) is not int or count < 120:
        problems.append("records_per_topic_invalid")
    topics = manifest.get("topics")
    if not isinstance(topics, dict):
        return problems + ["topics_not_object"]
    if set(topics) != set(TOPIC_PRODUCTS):
        problems.append("manifest_topic_registry_mismatch")
    if type(manifest.get("topic_count")) is not int or manifest["topic_count"] != len(TOPIC_PRODUCTS):
        problems.append("topic_count_mismatch")
    expected_total = count * len(TOPIC_PRODUCTS) if type(count) is int else None
    if type(manifest.get("total_records")) is not int or manifest["total_records"] != expected_total:
        problems.append("total_record_count_mismatch")
    policy = manifest.get("label_policy")
    if not isinstance(policy, dict):
        problems.append("label_policy_missing")
    else:
        for field in ("human_annotation", "manual_label_correction", "ai_pseudo_labels"):
            if policy.get(field) is not False:
                problems.append(f"label_policy_{field}_must_be_false")
        if policy.get("unsupported_ground_truth") != "UNKNOWN":
            problems.append("unsupported_ground_truth_policy_invalid")
    if manifest.get("training_authorized") is not False:
        problems.append("training_must_remain_unauthorized")
    if manifest.get("physical_validation") != "NOT_PERFORMED":
        problems.append("physical_validation_boundary_invalid")
    if manifest.get("model_training") != "NOT_PERFORMED":
        problems.append("model_training_boundary_invalid")
    if not isinstance(manifest.get("evidence_boundary"), str) or not manifest["evidence_boundary"].strip():
        problems.append("evidence_boundary_missing")
    for topic, metadata in topics.items():
        if not isinstance(metadata, dict):
            problems.append(f"{topic}:metadata_not_object")
            continue
        if type(metadata.get("record_count")) is not int or metadata["record_count"] != count:
            problems.append(f"{topic}:manifest_record_count_invalid")
        if metadata.get("path") != f"{topic}.jsonl":
            problems.append(f"{topic}:manifest_path_invalid")
        digest = metadata.get("sha256_jsonl")
        if not isinstance(digest, str) or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
            problems.append(f"{topic}:manifest_sha256_invalid")
        for field in ("split_record_counts", "split_group_counts"):
            counts = metadata.get(field)
            if (not isinstance(counts, dict)
                or set(counts) != {"train", "validation", "test"}
                or any(type(value) is not int or value < 1 for value in counts.values())):
                problems.append(f"{topic}:{field}_invalid")
        for field in ("structural_audit", "semantic_audit"):
            audit = metadata.get(field)
            if not isinstance(audit, dict) or audit.get("status") != "PASS":
                problems.append(f"{topic}:{field}_not_pass")
            elif type(audit.get("records_checked")) is not int or audit["records_checked"] != count:
                problems.append(f"{topic}:{field}_record_count_mismatch")
        if metadata.get("training_authorized") is not False:
            problems.append(f"{topic}:training_must_remain_unauthorized")
        if metadata.get("physical_validation") != "NOT_PERFORMED":
            problems.append(f"{topic}:physical_validation_boundary_invalid")
        if metadata.get("model_training") != "NOT_PERFORMED":
            problems.append(f"{topic}:model_training_boundary_invalid")
    return problems


def audit_existing(output_dir: Path, workers: int = 12) -> dict[str, Any]:
    if workers < 1 or workers > len(TOPIC_PRODUCTS):
        raise ValueError(f"workers must be between 1 and {len(TOPIC_PRODUCTS)}")
    root = output_dir.resolve()
    manifest_path = root / "manifest.json"
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise ValueError("manifest.json must be a regular file inside the run directory")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise ValueError("manifest must be a JSON object")
    problems = validate_manifest_envelope(manifest)
    topics = manifest.get("topics", {})
    if not isinstance(topics, dict):
        raise ValueError("manifest topics must be an object")
    if any(not isinstance(metadata, dict) for metadata in topics.values()):
        raise ValueError("manifest topic metadata must be objects")
    tasks = [(topic, metadata, str(root)) for topic, metadata in topics.items()]
    if workers == 1:
        results = map(_audit_topic_task, tasks)
        executor = None
    else:
        executor = ProcessPoolExecutor(max_workers=workers)
        results = executor.map(_audit_topic_task, tasks)
    audited = 0
    try:
        for _, count, topic_problems in results:
            audited += count
            problems.extend(topic_problems)
    finally:
        if executor is not None:
            executor.shutdown(wait=True, cancel_futures=True)
    return {
        "status": "PASS" if not problems else "FAIL",
        "topics_expected": len(TOPIC_PRODUCTS),
        "topics_in_manifest": len(topics),
        "records_audited": audited,
        "parallel_workers": workers,
        "parallel_plan": {"products": 6, "topics": 12, "topics_per_product": 2,
                          "scheduling_unit": "topic"},
        "problems": problems,
        "training_authorized": False,
        "scope": "Artifact integrity, deterministic GT consistency and group split isolation only.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    generate = sub.add_parser("generate")
    generate.add_argument("--count", type=int, default=1200)
    generate.add_argument("--seed", type=int, default=8901)
    generate.add_argument("--workers", type=int, default=12, help="parallel topic processes (1-12; default runs all 12 topics concurrently)")
    generate.add_argument("--output-dir", type=Path, default=Path("datasets/synthetic/pui89_12topic_v1"))
    audit = sub.add_parser("audit")
    audit.add_argument("--output-dir", type=Path, default=Path("datasets/synthetic/pui89_12topic_v1"))
    audit.add_argument("--workers", type=int, default=12, help="parallel topic audit processes (1-12; default runs all 12 topics concurrently)")
    args = parser.parse_args()
    try:
        if args.command == "generate":
            result = generate_all(args.output_dir, args.count, args.seed, args.workers)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return 0
        result = audit_existing(args.output_dir, args.workers)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result["status"] == "PASS" else 1
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
