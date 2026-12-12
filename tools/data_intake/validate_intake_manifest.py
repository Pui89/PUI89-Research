#!/usr/bin/env python3
"""Validate an intake manifest and, optionally, its quarantined files.

This is an integrity/provenance preflight only. It does not grant legal clearance,
inspect image pixels/video frames, assess labels, or authorize model training.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath

REQUIRED_CLEARANCES = (
    "rights_reviewed",
    "commercial_ml_cleared",
    "asset_provenance_reviewed",
    "privacy_reviewed",
    "training_approved",
)
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def safe_relative_path(value: object) -> bool:
    if not isinstance(value, str) or not value or "\x00" in value:
        return False
    normalized = value.replace("\\", "/")
    path = PurePosixPath(normalized)
    return (
        not path.is_absolute()
        and not re.match(r"^[A-Za-z]:", normalized)
        and all(part not in ("", ".", "..") for part in path.parts)
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate(data: object, root: Path | None = None) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["manifest root must be a JSON object"]

    for field in REQUIRED_CLEARANCES:
        if data.get(field) is not True:
            errors.append(f"{field} is not explicitly true")

    files = data.get("files")
    if not isinstance(files, list) or not files:
        errors.append("files must be a non-empty list")
        return errors

    seen: set[str] = set()
    total_bytes = 0
    kind_counts: dict[str, int] = {}
    image_count = video_count = 0

    for index, entry in enumerate(files):
        prefix = f"files[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{prefix} must be an object")
            continue
        rel = entry.get("path")
        if not safe_relative_path(rel):
            errors.append(f"{prefix}.path is not a safe relative path")
            continue
        if rel in seen:
            errors.append(f"duplicate file path: {rel}")
            continue
        seen.add(rel)

        size = entry.get("bytes")
        if isinstance(size, bool) or not isinstance(size, int) or size < 0:
            errors.append(f"{prefix}.bytes must be a non-negative integer")
        else:
            total_bytes += size

        digest = entry.get("sha256")
        if not isinstance(digest, str) or not SHA256_RE.fullmatch(digest):
            errors.append(f"{prefix}.sha256 must be a lowercase SHA-256 hex digest")

        kind = entry.get("kind")
        if not isinstance(kind, str) or not kind:
            errors.append(f"{prefix}.kind must be a non-empty string")
        else:
            kind_counts[kind] = kind_counts.get(kind, 0) + 1
            image_count += kind == "image_candidate"
            video_count += kind == "video_candidate"

        if root is not None:
            root_input = Path(root).absolute()
            try:
                quarantine_root = root_input.resolve(strict=True)
                candidate = quarantine_root / Path(*PurePosixPath(rel).parts)
                # Reject symlinks in every path component below the quarantine root.
                # Checking only candidate.is_symlink() misses symlinked parent folders.
                current = candidate
                symlink_component = False
                while current != quarantine_root:
                    if current.is_symlink():
                        symlink_component = True
                        break
                    current = current.parent
                resolved = candidate.resolve(strict=True)
                resolved.relative_to(quarantine_root)
            except (OSError, ValueError):
                errors.append(f"file missing or escapes quarantine root: {rel}")
                continue
            if symlink_component:
                errors.append(f"symlinked path component is not allowed: {rel}")
                continue
            if not resolved.is_file():
                errors.append(f"not a regular, non-symlink file: {rel}")
                continue
            if isinstance(size, int) and not isinstance(size, bool) and resolved.stat().st_size != size:
                errors.append(f"size mismatch: {rel}")
            if isinstance(digest, str) and SHA256_RE.fullmatch(digest):
                if sha256_file(resolved) != digest:
                    errors.append(f"SHA-256 mismatch: {rel}")

    summary = data.get("summary")
    if not isinstance(summary, dict):
        errors.append("summary must be an object")
    else:
        expected = {
            "files": len(files),
            "image_candidates": image_count,
            "video_candidates": video_count,
            "uncompressed_bytes": total_bytes,
        }
        for key, actual in expected.items():
            if summary.get(key) != actual:
                errors.append(f"summary.{key} mismatch (expected {actual})")
        if summary.get("by_kind") != kind_counts:
            errors.append("summary.by_kind mismatch")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--root", type=Path, help="Quarantine root; verify every file's size and SHA-256")
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"BLOCKED: cannot read valid manifest: {exc}", file=sys.stderr)
        return 2

    errors = validate(data, args.root)
    if errors:
        print("BLOCKED: manifest integrity/clearance checks failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 3
    print("PASS: manifest structure, clearance flags, summary and requested file hashes are consistent.")
    print("LIMIT: this does not independently prove rights, provenance, privacy, labels, or training suitability.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
