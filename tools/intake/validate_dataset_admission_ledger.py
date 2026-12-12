#!/usr/bin/env python3
"""Fail-closed validation for the PUI89 source-level dataset admission ledger."""
from __future__ import annotations
import argparse,csv,re
from pathlib import Path
REQUIRED={"source_id","dataset","official_url","version","origin_capture_country","rights_holder_country","license","reported_scale","modalities","decision","download_authorized","training_authorized","permitted_pui89_scope","restrictions_or_blockers","evidence_checked_utc"}
DECISIONS={"PASS_FOR_NO_COST_ACQUISITION","PASS_FOR_NO_COST_ACQUISITION_SAMPLE_FIRST","CONDITIONAL_SHAREALIKE_REVIEW","REJECT_CHINA_ORIGIN_PLATFORM","REJECT_NO_DERIVATIVES_FOR_TRAINING"}
YES_NO={"YES","NO"}
UNKNOWN={"","unknown","undisclosed","unspecified","multiple","various","various countries","not stated","n/a","na"}
REVIEW_MARKERS=("confirm","verify","to be verified","pending","multi-environment","sequence-level","multiple countries","countries;")
def china_linked(value:str)->bool:
    v=value.strip().lower()
    return bool(re.search(r"\\b(china|prc|mainland china|people'?s republic of china)\\b",v))
def country_unresolved(value:str)->bool:
    v=value.strip().lower()
    return v in UNKNOWN or any(marker in v for marker in REVIEW_MARKERS) or bool(re.search(r"\\b\\d+\\s+(?:[a-z -]+\\s+)?countries\\b",v))
def validate(path:Path)->list[str]:
    errors=[]
    try:
        with path.open(encoding="utf-8-sig",newline="") as f:
            reader=csv.DictReader(f); missing=REQUIRED-set(reader.fieldnames or [])
            if missing:return ["missing columns: "+", ".join(sorted(missing))]
            rows=list(reader)
    except (OSError,UnicodeError,csv.Error) as exc:return [f"cannot read ledger: {exc}"]
    if not rows:return ["ledger contains no source rows"]
    seen=set()
    for n,row in enumerate(rows,start=2):
        sid=(row.get("source_id") or "").strip(); prefix=f"row {n} [{sid}]"
        if not sid or sid in seen:errors.append(prefix+": source_id blank or duplicated")
        seen.add(sid)
        decision=(row.get("decision") or "").strip(); download=(row.get("download_authorized") or "").strip(); training=(row.get("training_authorized") or "").strip()
        if decision not in DECISIONS:errors.append(prefix+": unknown decision")
        if download not in YES_NO:errors.append(prefix+": download_authorized must be YES/NO")
        if training!="NO":errors.append(prefix+": source-level ledger must never authorize training")
        if not (row.get("official_url") or "").strip().startswith("https://"):errors.append(prefix+": official_url must be HTTPS")
        for field in ("origin_capture_country","rights_holder_country"):
            value=(row.get(field) or "").strip()
            if country_unresolved(value) and decision.startswith("PASS"):errors.append(prefix+f": {field} unresolved; PASS admission is prohibited")
            if china_linked(value) and not decision.startswith("REJECT"):errors.append(prefix+f": China-linked {field} cannot be admitted")
        if decision.startswith("REJECT") and download!="NO":errors.append(prefix+": rejected source cannot authorize download")
        if decision.startswith("CONDITIONAL") and download!="NO":errors.append(prefix+": conditional source cannot authorize download")
        if decision.startswith("PASS") and download!="YES":errors.append(prefix+": PASS source must explicitly authorize acquisition")
        for field in ("dataset","version","license","reported_scale","modalities","permitted_pui89_scope","restrictions_or_blockers","evidence_checked_utc"):
            if not (row.get(field) or "").strip():errors.append(prefix+f": {field} must not be blank")
    return errors
def main()->int:
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("ledger",type=Path);a=p.parse_args();errors=validate(a.ledger)
    if errors:
        for e in errors:print("ERROR:",e)
        return 2
    print("PASS: source-level ledger structure and fail-closed policy checks")
    print("NOTE: no file bytes, legal interpretation, or asset-level training approval is implied")
    return 0
if __name__=="__main__":raise SystemExit(main())
