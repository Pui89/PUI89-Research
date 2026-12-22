#!/usr/bin/env python3
"""Fail-closed preflight for PUI89 model-training runs.

This utility validates an explicitly approved training manifest, verifies every
local asset SHA-256, and checks split-group isolation. It does NOT download data,
install packages, start training, invoke a GPU, or contact a network service.
A successful result means only that the manifest is structurally ready for a
separately approved training implementation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

PRODUCTS = {
    "coconut_harvest_ai", "sentinel", "ai_home", "ai_nomad",
    "global_suv", "step_through_scooter",
}
MODEL_LICENSES = {"mit", "apache-2.0", "bsd-3-clause", "bsd-2-clause"}
EXCLUDED_TECHNOLOGY_ORIGINS = {
    "china", "cn", "chn", "prc", "p.r.c.", "people's republic of china",
    "people’s republic of china", "mainland china", "hong kong", "hong kong sar",
    "macau", "macau sar", "macao",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def aware_timestamp(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None


def approved_record(record: object, scope: str) -> bool:
    if not isinstance(record, dict) or record.get("status") != "APPROVED":
        return False
    reviewer = record.get("reviewer")
    evidence = record.get("evidence_url")
    return (
        isinstance(reviewer, str) and bool(reviewer.strip())
        and isinstance(evidence, str) and evidence.startswith("https://")
        and record.get("scope") == scope
        and aware_timestamp(record.get("reviewed_at"))
    )


def validate_manifest(data: dict[str, Any], root: Path) -> dict[str, Any]:
    errors: list[str] = []
    if data.get("policy") != "PUI89_TRAINING_APPROVED":
        errors.append("policy_must_be_PUI89_TRAINING_APPROVED")
    if data.get("manifest_status") != "APPROVED":
        errors.append("training_manifest_not_approved")
    if data.get("product") not in PRODUCTS:
        errors.append("unknown_product")
    if not approved_record(data.get("experiment_approval"), "TRAINING_RUN"):
        errors.append("missing_or_invalid_experiment_approval")

    config = data.get("training_config")
    if not isinstance(config, dict):
        errors.append("training_config_missing")
        config = {}
    for field in ("task", "framework", "code_revision", "primary_metric"):
        if not isinstance(config.get(field), str) or not config[field].strip():
            errors.append(f"training_config_{field}_missing")
    if re.fullmatch(r"[0-9a-fA-F]{40}", str(config.get("code_revision", ""))) is None:
        errors.append("training_config_code_revision_must_be_40_char_sha")
    if not isinstance(config.get("seed"), int) or config.get("seed") < 0:
        errors.append("training_config_seed_invalid")
    if not isinstance(config.get("epochs"), int) or config.get("epochs") < 1:
        errors.append("training_config_epochs_invalid")
    if not isinstance(config.get("batch_size"), int) or config.get("batch_size") < 1:
        errors.append("training_config_batch_size_invalid")

    model = data.get("model")
    if not isinstance(model, dict):
        errors.append("model_record_missing")
        model = {}
    if not isinstance(model.get("name"), str) or not model["name"].strip():
        errors.append("model_name_missing")
    model_license = str(model.get("license", "")).strip().lower()
    if model_license not in MODEL_LICENSES:
        errors.append("model_license_not_on_allowlist")
    origin = str(model.get("technology_origin_country", "")).strip()
    if not origin:
        errors.append("model_technology_origin_missing")
    elif origin.strip().lower() in EXCLUDED_TECHNOLOGY_ORIGINS:
        errors.append("china_origin_model_or_technology_not_permitted")
    if model.get("china_controlled") is not False:
        errors.append("china_controlled_model_or_technology_not_permitted")
    if model.get("weights_source_url") and not str(model["weights_source_url"]).startswith("https://"):
        errors.append("weights_source_url_must_be_https")

    assets = data.get("assets")
    if not isinstance(assets, list) or not assets:
        errors.append("assets_missing_or_not_list")
        assets = []

    split_groups: dict[str, set[str]] = defaultdict(set)
    counts: dict[str, int] = defaultdict(int)
    seen_paths: set[str] = set()
    for index, asset in enumerate(assets):
        prefix = f"asset_{index}"
        if not isinstance(asset, dict):
            errors.append(f"{prefix}_not_object")
            continue
        split = str(asset.get("split", "")).lower()
        if split not in {"train", "validation", "test"}:
            errors.append(f"{prefix}_invalid_split")
        else:
            counts[split] += 1
        group = str(asset.get("group_id", "")).strip()
        if not group:
            errors.append(f"{prefix}_group_id_missing")
        elif split in {"train", "validation", "test"}:
            split_groups[group].add(split)

        for field in ("source_url", "rights_holder", "license", "sha256", "relative_path"):
            if not isinstance(asset.get(field), str) or not asset[field].strip():
                errors.append(f"{prefix}_{field}_missing")
        if not str(asset.get("source_url", "")).startswith("https://"):
            errors.append(f"{prefix}_source_url_must_be_https")
        if asset.get("rights_status") != "APPROVED":
            errors.append(f"{prefix}_rights_not_approved")
        if asset.get("privacy_status") != "APPROVED":
            errors.append(f"{prefix}_privacy_not_approved")
        if asset.get("annotation_status") != "APPROVED":
            errors.append(f"{prefix}_annotation_not_approved")
        if asset.get("training_permission") is not True:
            errors.append(f"{prefix}_training_permission_missing")
        if not approved_record(asset.get("asset_approval"), "ASSET_TRAINING"):
            errors.append(f"{prefix}_asset_approval_missing")

        relative = str(asset.get("relative_path", ""))
        if relative:
            candidate = (root / relative).resolve()
            if root.resolve() not in candidate.parents:
                errors.append(f"{prefix}_path_outside_manifest_root")
            elif not candidate.is_file():
                errors.append(f"{prefix}_file_missing")
            elif re.fullmatch(r"[0-9a-fA-F]{64}", str(asset.get("sha256", ""))) is None:
                errors.append(f"{prefix}_sha256_invalid")
            elif sha256_file(candidate).lower() != str(asset["sha256"]).lower():
                errors.append(f"{prefix}_sha256_mismatch")
            if relative in seen_paths:
                errors.append(f"{prefix}_duplicate_file_path")
            seen_paths.add(relative)

    for split in ("train", "validation", "test"):
        if counts[split] == 0:
            errors.append(f"{split}_split_empty")
    for group, splits in split_groups.items():
        if len(splits) > 1:
            errors.append(f"group_leakage:{group}:{','.join(sorted(splits))}")

    return {
        "passed": not errors,
        "status": "PREFLIGHT_PASSED_TRAINING_NOT_EXECUTED" if not errors else "BLOCKED",
        "product": data.get("product"),
        "model": model.get("name"),
        "asset_count": len(assets),
        "split_counts": dict(counts),
        "errors": errors,
        "training_started": False,
        "network_used": False,
        "gpu_used": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("manifest_root_must_be_object")
        report = validate_manifest(data, args.manifest.parent)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        report = {
            "passed": False, "status": "BLOCKED",
            "errors": [f"manifest_read_error:{type(exc).__name__}:{exc}"],
            "training_started": False, "network_used": False, "gpu_used": False,
        }
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.report:
        args.report.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if report["passed"] else 2


if __name__ == "__main__":
    sys.exit(main())
