#!/usr/bin/env python3
"""Dependency-free validator for PUI89 Product Digital Identity manifests."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

PRODUCT_CODES = {"CHA", "SEN", "HOM", "NOM", "SUV", "SCO"}
IDENTITY_STATUSES = {"design-record", "prototype", "production", "retired"}
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def is_timestamp(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return parsed.tzinfo is not None
    except ValueError:
        return False


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_manifest(data: object, manifest_path: Path, verify_assets: bool = False) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["manifest root must be a JSON object"]

    required = ("schema_version", "identity_scheme", "identity_status",
                "product_code", "product_instance_id", "assigned_at",
                "hardware", "software", "assets", "lifecycle_events")
    for key in required:
        if key not in data:
            errors.append(f"missing required field: {key}")

    if data.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'")
    if data.get("identity_scheme") != "PUI89-PDI-1":
        errors.append("identity_scheme must be 'PUI89-PDI-1'")
    if data.get("identity_status") not in IDENTITY_STATUSES:
        errors.append(f"identity_status must be one of {sorted(IDENTITY_STATUSES)}")
    if data.get("product_code") not in PRODUCT_CODES:
        errors.append(f"product_code must be one of {sorted(PRODUCT_CODES)}")

    try:
        parsed_uuid = uuid.UUID(str(data.get("product_instance_id", "")))
        if parsed_uuid.version != 4:
            errors.append("product_instance_id must be a UUIDv4")
    except (ValueError, AttributeError, TypeError):
        errors.append("product_instance_id must be a valid UUIDv4")

    if not is_timestamp(data.get("assigned_at")):
        errors.append("assigned_at must be an ISO-8601 timestamp with timezone")

    for section in ("hardware", "software"):
        if not isinstance(data.get(section), dict):
            errors.append(f"{section} must be a JSON object")

    assets = data.get("assets")
    if not isinstance(assets, list):
        errors.append("assets must be a list")
    else:
        seen_paths: set[str] = set()
        for index, asset in enumerate(assets):
            prefix = f"assets[{index}]"
            if not isinstance(asset, dict):
                errors.append(f"{prefix} must be an object")
                continue
            rel = asset.get("path")
            digest = asset.get("sha256")
            if not isinstance(rel, str) or not rel:
                errors.append(f"{prefix}.path must be a non-empty relative path")
                continue
            if Path(rel).is_absolute() or ".." in Path(rel).parts:
                errors.append(f"{prefix}.path must stay within the manifest directory")
                continue
            if rel in seen_paths:
                errors.append(f"duplicate asset path: {rel}")
            seen_paths.add(rel)
            if not isinstance(digest, str) or not SHA256_RE.fullmatch(digest):
                errors.append(f"{prefix}.sha256 must be 64 lowercase hexadecimal characters")
                continue
            if verify_assets:
                asset_path = manifest_path.parent / rel
                if not asset_path.is_file():
                    errors.append(f"{prefix} file not found: {rel}")
                elif sha256_file(asset_path) != digest:
                    errors.append(f"{prefix} SHA-256 mismatch: {rel}")

    events = data.get("lifecycle_events")
    if not isinstance(events, list):
        errors.append("lifecycle_events must be a list")
    else:
        for index, event in enumerate(events):
            prefix = f"lifecycle_events[{index}]"
            if not isinstance(event, dict):
                errors.append(f"{prefix} must be an object")
                continue
            for field in ("event_id", "event_type", "occurred_at", "actor_role", "evidence_refs"):
                if field not in event:
                    errors.append(f"{prefix} missing {field}")
            try:
                uuid.UUID(str(event.get("event_id", "")))
            except (ValueError, AttributeError, TypeError):
                errors.append(f"{prefix}.event_id must be a UUID")
            if not is_timestamp(event.get("occurred_at")):
                errors.append(f"{prefix}.occurred_at must be an ISO-8601 timestamp with timezone")
            if not isinstance(event.get("evidence_refs", []), list):
                errors.append(f"{prefix}.evidence_refs must be a list")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--verify-assets", action="store_true",
                        help="hash local evidence files and compare with manifest SHA-256")
    args = parser.parse_args()
    try:
        with args.manifest.open("r", encoding="utf-8") as stream:
            data = json.load(stream)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read JSON manifest: {exc}", file=sys.stderr)
        return 2

    errors = validate_manifest(data, args.manifest.resolve(), args.verify_assets)
    if errors:
        print("FAIL: PUI89 PDI manifest")
        for error in errors:
            print(f"- {error}")
        return 1

    print("PASS: PUI89 PDI manifest structure and identifiers")
    if args.verify_assets:
        print("PASS: referenced asset hashes")
    print("NOTE: structural integrity checks do not establish authenticity, legal compliance, or product validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
