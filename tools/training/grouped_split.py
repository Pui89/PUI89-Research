#!/usr/bin/env python3
"""Create deterministic group-level train/validation/test assignments.

Groups (for example orchard/tree/session, vehicle/drive, building/room, or
robot/mission) are kept wholly within one split to reduce correlated-frame
leakage. This is a split planner only: it does not copy files, inspect rights,
or authorize training.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path, PurePosixPath


def validate_relative_path(value: object) -> str:
    if not isinstance(value, str) or not value or "\x00" in value:
        raise ValueError("each file needs a non-empty relative path")
    normalized = value.replace("\\", "/")
    path = PurePosixPath(normalized)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        raise ValueError(f"unsafe relative path: {value!r}")
    return path.as_posix()


def assign_group(group_id: str, seed: str, train: float, validation: float) -> str:
    digest = hashlib.sha256(f"{seed}\0{group_id}".encode("utf-8")).digest()
    bucket = int.from_bytes(digest[:8], "big") / 2**64
    if bucket < train:
        return "train"
    if bucket < train + validation:
        return "validation"
    return "test"


def plan(manifest: object, seed: str = "pui89-v1",
         train: float = 0.70, validation: float = 0.15) -> dict:
    if not isinstance(manifest, dict) or not isinstance(manifest.get("files"), list):
        raise ValueError("manifest must contain a files list")
    if not isinstance(seed, str) or not seed:
        raise ValueError("seed must be a non-empty string")
    if not (0 < train < 1 and 0 <= validation < 1 and train + validation < 1):
        raise ValueError("split ratios must be valid and leave a positive test ratio")

    seen_paths: set[str] = set()
    group_splits: dict[str, str] = {}
    rows = []
    for index, entry in enumerate(manifest["files"]):
        if not isinstance(entry, dict):
            raise ValueError(f"files[{index}] must be an object")
        path = validate_relative_path(entry.get("path"))
        group = entry.get("group_id")
        if not isinstance(group, str) or not group.strip():
            raise ValueError(f"files[{index}] needs a non-empty group_id")
        if path in seen_paths:
            raise ValueError(f"duplicate path: {path}")
        seen_paths.add(path)
        group = group.strip()
        split = group_splits.setdefault(
            group, assign_group(group, seed, train, validation)
        )
        rows.append({"path": path, "group_id": group, "split": split})

    counts = {name: sum(row["split"] == name for row in rows)
              for name in ("train", "validation", "test")}
    return {
        "schema_version": 1,
        "method": "sha256_group_assignment",
        "seed": seed,
        "ratios": {"train": train, "validation": validation,
                   "test": 1.0 - train - validation},
        "file_counts": counts,
        "group_counts": {name: sum(value == name for value in group_splits.values())
                         for name in ("train", "validation", "test")},
        "assignments": rows,
        "training_approved": False,
        "notice": (
            "Planning output only. Verify group definitions, class balance, source "
            "independence, rights, provenance, privacy, and labels before training. "
            "Ratios are target thresholds; small datasets may be imbalanced."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--seed", default="pui89-v1")
    parser.add_argument("--train", type=float, default=0.70)
    parser.add_argument("--validation", type=float, default=0.15)
    args = parser.parse_args()
    try:
        source = json.loads(args.manifest.read_text(encoding="utf-8"))
        result = plan(source, args.seed, args.train, args.validation)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(result, indent=2), encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"file_counts": result["file_counts"],
                      "group_counts": result["group_counts"],
                      "training_approved": False, "report": str(args.out)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
