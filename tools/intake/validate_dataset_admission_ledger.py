#!/usr/bin/env python3
"""Fail-closed validation for the PUI89 Wave 74 source-level admission ledger.

This validates source-level policy metadata only. It does not validate downloaded
bytes, grant legal rights, or authorize asset-level training.
"""
from __future__ import annotations
import argparse, csv, sys
from pathlib import Path

REQUIRED = {
    "source_id", "dataset", "official_url", "version", "origin_capture_country",
    "rights_holder_country", "license", "reported_scale", "modalities", "decision",
    "download_authorized", "training_authorized", "permitted_pui89_scope",
    "restrictions_or_blockers", "evidence_checked_utc"
}
ALLOWED_DECISIONS = {
    "PASS_FOR_NO_COST_ACQUISITION", "PASS_FOR_NO_COST_ACQUISITION_SAMPLE_FIRST",
    "CONDITIONAL_SHAREALIKE_REVIEW", "REJECT_CHINA_ORIGIN_PLATFORM",
    "REJECT_NO_DERIVATIVES_FOR_TRAINING"
}
YES_NO = {"YES", "NO"}

def validate(path: Path) -> list[str]:
    errors=[]
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader=csv.DictReader(f)
        missing=REQUIRED-set(reader.fieldnames or [])
        if missing: return ["missing columns: "+", ".join(sorted(missing))]
        rows=list(reader)
    if not rows: return ["ledger contains no source rows"]
    seen=set()
    for n,row in enumerate(rows, start=2):
        prefix=f"row {n} [{row.get('source_id','')}]"
        sid=row["source_id"].strip()
        if not sid or sid in seen: errors.append(prefix+": source_id blank or duplicated")
        seen.add(sid)
        if row["decision"] not in ALLOWED_DECISIONS: errors.append(prefix+": unknown decision")
        if row["download_authorized"] not in YES_NO: errors.append(prefix+": download_authorized must be YES/NO")
        if row["training_authorized"] not in YES_NO and row["training_authorized"]!="NO_PENDING_ASSET_GATES":
            errors.append(prefix+": training_authorized must be fail-closed")
        if not row["official_url"].startswith("https://"): errors.append(prefix+": official_url must be HTTPS")
        if not row["origin_capture_country"].strip() or not row["rights_holder_country"].strip():
            errors.append(prefix+": origin and rights-holder country must be recorded")
        if row["decision"].startswith("REJECT") and row["download_authorized"]!="NO":
            errors.append(prefix+": rejected source cannot authorize download")
        if row["decision"].startswith("CONDITIONAL") and row["download_authorized"]!="NO":
            errors.append(prefix+": conditional source cannot authorize download")
        if row["training_authorized"]!="NO":
            errors.append(prefix+": source-level ledger must never authorize training")
        if row["source_id"]=="SRC-005" and (row["download_authorized"]!="NO" or row["decision"]!="REJECT_CHINA_ORIGIN_PLATFORM"):
            errors.append(prefix+": China-origin platform source must remain rejected")
        if row["source_id"]=="SRC-006" and (row["download_authorized"]!="NO" or row["decision"]!="REJECT_NO_DERIVATIVES_FOR_TRAINING"):
            errors.append(prefix+": ND source must remain rejected for training")
    return errors

def main() -> int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("ledger",type=Path)
    args=p.parse_args()
    errors=validate(args.ledger)
    if errors:
        for error in errors: print("ERROR:",error)
        return 2
    print("PASS: source-level ledger structure and fail-closed policy checks")
    print("NOTE: no file bytes, legal interpretation or asset-level training approval is implied")
    return 0

if __name__=="__main__": raise SystemExit(main())
