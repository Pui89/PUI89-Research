#!/usr/bin/env python3
"""Fail-closed PUI89 dataset rights and automatic-ground-truth readiness gate.

The highest automated outcome is READY_FOR_FOUNDER_APPROVAL. This tool never
grants training authorization and never downloads, opens, annotates, or trains
on media. Human annotation, manual label correction and pseudo-labels are
prohibited; human review of rights and governance evidence remains required.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

TOPIC_IDS = {"C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02"}
GROUND_TRUTH_SOURCES = {
    "synthetic_scene_geometry", "simulator_state", "physics",
    "direct_sensor_measurement", "calibrated_geometry",
    "deterministic_rule", "traceable_metadata",
}
PASS = {"PASS", "APPROVED", "VERIFIED", "TRUE"}
CHINA_TERMS = ("china", "prc", "people's republic of china", "mainland china")


def norm(value: object) -> str:
    return str(value).strip().lower() if value is not None else ""


def valid_url(value: object) -> bool:
    try:
        parsed = urlsplit(str(value))
        return parsed.scheme in {"http", "https"} and bool(parsed.netloc)
    except ValueError:
        return False


def is_china(value: object) -> bool:
    text = norm(value)
    return any(term in text for term in CHINA_TERMS)


def evaluate(manifest: dict, labels: dict, splits: dict) -> dict:
    blockers: list[str] = []
    warnings: list[str] = []
    assets = manifest.get("assets")
    if not isinstance(assets, list) or not assets:
        blockers.append("NO_ASSETS")
        assets = []

    seen_assets: set[str] = set()
    group_splits: dict[str, set[str]] = {}
    valid_split_names = {"train", "validation", "test"}
    asset_fields = (
        "asset_id", "topic_id", "source_url", "rights_holder", "licence_name",
        "rights_evidence_url", "media_origin_country",
        "technology_dependency_origin", "processing_country",
        "sha256", "group_id", "split",
    )
    for index, asset in enumerate(assets):
        prefix = f"ASSET_{index}"
        if not isinstance(asset, dict):
            blockers.append(f"{prefix}_NOT_OBJECT")
            continue
        for field in asset_fields:
            if asset.get(field) in (None, ""):
                blockers.append(f"{prefix}_MISSING_{field.upper()}")
        asset_id = str(asset.get("asset_id", ""))
        if asset_id:
            if asset_id in seen_assets:
                blockers.append(f"DUPLICATE_ASSET_ID:{asset_id}")
            seen_assets.add(asset_id)
        if asset.get("topic_id") not in TOPIC_IDS:
            blockers.append(f"{prefix}_UNKNOWN_TOPIC_ID")
        for field in ("source_url", "rights_evidence_url"):
            if asset.get(field) and not valid_url(asset[field]):
                blockers.append(f"{prefix}_INVALID_{field.upper()}")
        if asset.get("access_lawful") is not True:
            blockers.append(f"{prefix}_ACCESS_NOT_CLEARED")
        if asset.get("download_permission") is not True:
            blockers.append(f"{prefix}_DOWNLOAD_NOT_CLEARED")
        if asset.get("commercial_use") is not True:
            blockers.append(f"{prefix}_COMMERCIAL_USE_NOT_CLEARED")
        if asset.get("ai_training_permission") is not True:
            blockers.append(f"{prefix}_AI_TRAINING_NOT_CLEARED")
        if asset.get("derivative_permission") is not True:
            blockers.append(f"{prefix}_DERIVATIVE_USE_NOT_CLEARED")
        for field in ("rights_review", "provenance_review", "privacy_review",
                      "technology_exclusion_review"):
            if norm(asset.get(field)).upper() not in PASS:
                blockers.append(f"{prefix}_{field.upper()}_NOT_PASSED")
        if not re.fullmatch(r"[0-9a-fA-F]{64}", str(asset.get("sha256", ""))):
            blockers.append(f"{prefix}_INVALID_SHA256")
        unknown_values = {"unknown", "not disclosed", "tbd", "n/a"}
        for field in ("media_origin_country", "technology_dependency_origin", "processing_country"):
            if norm(asset.get(field)) in unknown_values:
                blockers.append(f"{prefix}_UNRESOLVED_{field.upper()}")
        for field in ("rights_holder", "licence_name"):
            if norm(asset.get(field)) in unknown_values:
                blockers.append(f"{prefix}_UNRESOLVED_{field.upper()}")
        # Media origin is provenance only: China-origin media is not rejected.
        # Technology dependencies and processing infrastructure remain restricted.
        if is_china(asset.get("technology_dependency_origin")):
            blockers.append(f"{prefix}_CHINA_ORIGIN_OR_CONTROL_TECHNOLOGY_PROHIBITED")
        if is_china(asset.get("processing_country")):
            blockers.append(f"{prefix}_CHINA_BASED_PROCESSING_PROHIBITED")
        split = norm(asset.get("split"))
        group = str(asset.get("group_id", ""))
        if split not in valid_split_names:
            blockers.append(f"{prefix}_INVALID_SPLIT")
        if not group:
            blockers.append(f"{prefix}_MISSING_GROUP_ID")
        elif split in valid_split_names:
            group_splits.setdefault(group, set()).add(split)

    observed_splits = set().union(*group_splits.values()) if group_splits else set()
    if observed_splits != valid_split_names:
        blockers.append("TRAIN_VALIDATION_TEST_SPLITS_REQUIRED")
    for group, assigned in group_splits.items():
        if len(assigned) > 1:
            blockers.append(f"GROUP_LEAKAGE:{group}:{','.join(sorted(assigned))}")

    partitions = splits.get("partitions") if isinstance(splits, dict) else None
    if not isinstance(partitions, dict) or not valid_split_names.issubset(partitions):
        blockers.append("SPLIT_MANIFEST_PARTITIONS_MISSING")
    else:
        for split_name in sorted(valid_split_names):
            declared = partitions.get(split_name)
            if not isinstance(declared, list) or not declared:
                blockers.append(f"SPLIT_MANIFEST_EMPTY:{split_name}")
                continue
            if len(declared) != len(set(declared)):
                blockers.append(f"SPLIT_MANIFEST_DUPLICATE_GROUP:{split_name}")
            observed = {group for group, assigned in group_splits.items() if split_name in assigned}
            if set(declared) != observed:
                blockers.append(f"SPLIT_MANIFEST_GROUP_MISMATCH:{split_name}")
    label_records = labels.get("records") if isinstance(labels, dict) else None
    if not isinstance(label_records, list) or not label_records:
        blockers.append("NO_AUTOMATIC_GROUND_TRUTH_RECORDS")
        label_records = []
    covered_asset_ids: set[str] = set()
    for index, record in enumerate(label_records):
        prefix = f"LABEL_{index}"
        if not isinstance(record, dict):
            blockers.append(f"{prefix}_NOT_OBJECT")
            continue
        if record.get("topic_id") not in TOPIC_IDS:
            blockers.append(f"{prefix}_UNKNOWN_TOPIC_ID")
        linked_assets = record.get("asset_ids")
        if not isinstance(linked_assets, list) or not linked_assets:
            blockers.append(f"{prefix}_ASSET_IDS_REQUIRED")
        else:
            for linked_id in linked_assets:
                if linked_id not in seen_assets:
                    blockers.append(f"{prefix}_UNKNOWN_ASSET_ID:{linked_id}")
                covered_asset_ids.add(str(linked_id))
        if record.get("ground_truth_source") not in GROUND_TRUTH_SOURCES:
            blockers.append(f"{prefix}_GROUND_TRUTH_SOURCE_NOT_ALLOWED")
        for field in ("human_annotation_used", "manual_correction_used", "pseudo_labels_used"):
            if record.get(field) is not False:
                blockers.append(f"{prefix}_{field.upper()}_MUST_BE_FALSE")
        if norm(record.get("unknown_policy")).upper() != "UNKNOWN":
            blockers.append(f"{prefix}_UNKNOWN_POLICY_MUST_BE_UNKNOWN")
        if not str(record.get("source_ref", "")).strip():
            blockers.append(f"{prefix}_MISSING_SOURCE_REF")
        if record.get("ground_truth_source") in {"ai_prediction", "model_prediction", "pseudo_label", "human_annotation"}:
            blockers.append(f"{prefix}_PROHIBITED_GROUND_TRUTH_SOURCE")

    for missing_asset_id in sorted(seen_assets - covered_asset_ids):
        blockers.append(f"ASSET_MISSING_AUTOMATIC_GROUND_TRUTH:{missing_asset_id}")

    if manifest.get("human_annotation_used") is not False:
        blockers.append("MANIFEST_HUMAN_ANNOTATION_MUST_BE_FALSE")
    if manifest.get("manual_correction_used") is not False:
        blockers.append("MANIFEST_MANUAL_CORRECTION_MUST_BE_FALSE")
    if manifest.get("pseudo_labels_used") is not False:
        blockers.append("MANIFEST_PSEUDO_LABELS_MUST_BE_FALSE")

    status = "BLOCKED" if blockers else "READY_FOR_FOUNDER_APPROVAL"
    return {
        "schema_version": 2,
        "status": status,
        "blockers": sorted(set(blockers)),
        "warnings": warnings,
        "training_approved": False,
        "founder_approval_required": True,
        "human_annotation_allowed": False,
        "manual_correction_allowed": False,
        "pseudo_labels_allowed": False,
        "notice": "READY_FOR_FOUNDER_APPROVAL is not training authorization. An authorized reviewer must verify the exact rights evidence, licensor authority, provenance, privacy, technology-origin exclusions, label-source evidence and split integrity before separately approving training."
    }


def load(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path}: root must be a JSON object")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--labels", required=True, type=Path)
    parser.add_argument("--splits", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    try:
        report = evaluate(load(args.manifest), load(args.labels), load(args.splits))
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"status": report["status"], "blocker_count": len(report["blockers"]),
                      "training_approved": False, "report": str(args.out)}, indent=2))
    return 0 if report["status"] == "READY_FOR_FOUNDER_APPROVAL" else 1


if __name__ == "__main__":
    raise SystemExit(main())
