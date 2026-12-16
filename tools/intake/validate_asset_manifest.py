#!/usr/bin/env python3
"""LEGACY P01-P12 asset-level intake CSV validator; not for active C01-M02 intake.

Use tools/training/validate_dataset_manifest.py for the current canonical topic-ID manifest contract.

Validate PUI89 legacy asset-level intake CSV using Python standard library only.

This tool checks metadata consistency and optional local file integrity.
It does not grant rights, approve privacy, or authorize training by itself.
"""
from __future__ import annotations
import argparse, csv, hashlib, re, sys
from pathlib import Path

REQUIRED = {
    "intake_id", "asset_id", "source_name", "source_url", "product_ids",
    "topic_ids", "modality", "license_name", "commercial_ai_training",
    "copy_retention_allowed", "gate", "decision", "download_authorized",
    "training_authorized"
}
PRODUCTS = {"COCONUT", "SENTINEL", "HOME", "NOMAD", "SUV", "SCOOTER"}
TOPICS = {f"P{i:02d}" for i in range(1, 13)}
GATES = {"D0", "D0.5", "D1-L", "D1-M", "D1-S", "D2", "D3", "D4", "D5", "D6", "D7", "D8"}
DECISIONS = {"PASS", "CONDITIONAL", "HOLD", "REJECT"}
YES_NO = {"YES", "NO"}
RIGHTS = {"YES", "NO", "UNCLEAR", "WRITTEN_PERMISSION"}

def truth(value: str) -> bool:
    return value.strip().upper() == "YES"

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="Asset-level intake CSV")
    parser.add_argument("--root", type=Path, help="Optional root containing acquired files; original_filename is resolved beneath this directory")
    args = parser.parse_args()
    errors, warnings = [], []
    if not args.manifest.is_file():
        print(f"ERROR: manifest not found: {args.manifest}")
        return 2
    with args.manifest.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        headers = set(reader.fieldnames or [])
        missing = sorted(REQUIRED - headers)
        if missing:
            print("ERROR: missing columns: " + ", ".join(missing))
            return 2
        rows = list(reader)
    if not rows:
        print("ERROR: manifest has no asset records (header-only template is not an intake).")
        return 2
    seen = set()
    for number, row in enumerate(rows, start=2):
        prefix = f"row {number} [{row.get('asset_id','')}]"
        for field in REQUIRED:
            if not (row.get(field) or "").strip():
                errors.append(f"{prefix}: required field '{field}' is blank")
        asset_id = (row.get("asset_id") or "").strip()
        if asset_id in seen:
            errors.append(f"{prefix}: duplicate asset_id")
        seen.add(asset_id)
        if not re.fullmatch(r"INT-[0-9]{3,}", (row.get("intake_id") or "").strip()):
            errors.append(f"{prefix}: intake_id must look like INT-001")
        for field, allowed in (("commercial_ai_training", RIGHTS), ("copy_retention_allowed", RIGHTS)):
            value = (row.get(field) or "").strip().upper()
            if value not in allowed:
                errors.append(f"{prefix}: invalid {field}={value!r}")
        gate = (row.get("gate") or "").strip()
        decision = (row.get("decision") or "").strip().upper()
        if gate not in GATES:
            errors.append(f"{prefix}: invalid gate {gate!r}")
        if decision not in DECISIONS:
            errors.append(f"{prefix}: invalid decision {decision!r}")
        products = {v.strip() for v in (row.get("product_ids") or "").split(";") if v.strip()}
        topics = {v.strip() for v in (row.get("topic_ids") or "").split(";") if v.strip()}
        if not products or not products <= PRODUCTS:
            errors.append(f"{prefix}: product_ids must be semicolon-separated approved product codes")
        if not topics or not topics <= TOPICS:
            errors.append(f"{prefix}: topic_ids must be semicolon-separated P01-P12 codes")
        if truth(row.get("download_authorized", "")):
            if decision != "PASS" or (row.get("copy_retention_allowed") or "").upper() not in {"YES", "WRITTEN_PERMISSION"}:
                errors.append(f"{prefix}: download_authorized=YES requires PASS and copy/retention permission")
        if truth(row.get("training_authorized", "")):
            if decision != "PASS" or gate not in {"D7", "D8"}:
                errors.append(f"{prefix}: training_authorized=YES requires PASS and D7/D8")
            for field in ("commercial_ai_training", "copy_retention_allowed"):
                if (row.get(field) or "").upper() not in {"YES", "WRITTEN_PERMISSION"}:
                    errors.append(f"{prefix}: training authorization requires {field} permission")
            if not re.fullmatch(r"[a-fA-F0-9]{64}", (row.get("sha256") or "").strip()):
                errors.append(f"{prefix}: training authorization requires a 64-character SHA-256")
            if (row.get("provenance_status") or "").upper() != "VERIFIED":
                errors.append(f"{prefix}: training authorization requires verified provenance")
            if (row.get("privacy_risk") or "").upper() not in {"LOW", "MEDIUM"}:
                errors.append(f"{prefix}: training authorization requires reviewed privacy risk")
            if (row.get("annotation_status") or "").upper() != "APPROVED":
                errors.append(f"{prefix}: training authorization requires approved annotation status")
            if (row.get("split") or "").upper() not in {"TRAIN", "VALIDATION", "TEST", "EXTERNAL_TEST"}:
                errors.append(f"{prefix}: training authorization requires TRAIN/VALIDATION/TEST/EXTERNAL_TEST split")
            if not (row.get("evidence_ref") or "").strip():
                errors.append(f"{prefix}: training authorization requires rights/privacy approval evidence_ref")
            if not (row.get("reviewed_by") or "").strip():
                errors.append(f"{prefix}: training authorization requires a named human reviewer")
            if (row.get("privacy_risk") or "").upper() == "MEDIUM" and (row.get("redaction_status") or "").upper() != "COMPLETED":
                errors.append(f"{prefix}: MEDIUM privacy risk requires completed redaction")
        if args.root and (row.get("original_filename") or "").strip():
            relative = Path(row["original_filename"])
            if relative.is_absolute() or ".." in relative.parts:
                errors.append(f"{prefix}: original_filename must be a safe relative path")
            else:
                target = (args.root / relative).resolve()
                root = args.root.resolve()
                if root not in target.parents and target != root:
                    errors.append(f"{prefix}: file path escapes --root")
                elif not target.is_file():
                    errors.append(f"{prefix}: file not found under --root: {relative}")
                else:
                    expected = (row.get("sha256") or "").strip().lower()
                    if expected and sha256_file(target) != expected:
                        errors.append(f"{prefix}: SHA-256 mismatch for {relative}")
                    if row.get("byte_size", "").strip():
                        if target.stat().st_size != int(row["byte_size"]):
                            errors.append(f"{prefix}: byte_size mismatch for {relative}")
        if decision in {"CONDITIONAL", "HOLD"} and truth(row.get("training_authorized", "")):
            errors.append(f"{prefix}: CONDITIONAL/HOLD assets cannot train")
    print(f"Records checked: {len(rows)}")
    print(f"Errors: {len(errors)}")
    for item in errors:
        print("ERROR:", item)
    for item in warnings:
        print("WARNING:", item)
    if errors:
        print("RESULT: FAIL — do not ingest into training.")
        return 1
    print("RESULT: STRUCTURE PASS — this is not legal, privacy, annotation, or training approval.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
