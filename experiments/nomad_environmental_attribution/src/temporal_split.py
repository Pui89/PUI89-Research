"""Frozen episode-level train/validation/test split for temporal synthetic data."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path


def assign_split(episode_id: str, seed: int = 89) -> str:
    digest = hashlib.sha256(f"{seed}:{episode_id}".encode("utf-8")).hexdigest()
    bucket = int(digest[:8], 16) % 100
    if bucket < 70:
        return "train"
    if bucket < 85:
        return "validation"
    return "test"


def build_manifest(path: Path, seed: int = 89):
    raw = path.read_bytes()
    episodes = set()
    for line in raw.decode("utf-8").splitlines():
        if line.strip():
            episodes.add(str(json.loads(line)["episode_id"]))
    if len(episodes) < 3:
        raise ValueError("at least 3 distinct episodes are required")
    mapping = {episode: assign_split(episode, seed) for episode in sorted(episodes)}
    if set(mapping.values()) != {"train", "validation", "test"}:
        raise ValueError("split does not populate all three partitions; generate more episodes or change seed")
    grouped = defaultdict(list)
    for episode, split_name in mapping.items():
        grouped[split_name].append(episode)
    return {
        "schema_version": "1.0",
        "seed": seed,
        "dataset_sha256": hashlib.sha256(raw).hexdigest(),
        "strategy": "sha256 episode-level deterministic 70/15/15 buckets",
        "episode_to_split": mapping,
        "episode_counts": {name: len(grouped[name]) for name in ("train", "validation", "test")},
        "leakage_check": "PASS: each episode_id is assigned to exactly one split",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--seed", type=int, default=89)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    manifest = build_manifest(args.input, args.seed)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.out), "episode_counts": manifest["episode_counts"],
                      "leakage_check": manifest["leakage_check"]}, sort_keys=True))


if __name__ == "__main__":
    main()
