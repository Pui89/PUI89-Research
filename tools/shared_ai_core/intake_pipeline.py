#!/usr/bin/env python3
"""Offline-first, fail-closed intake pipeline for PUI89 Shared AI Core.

This utility records candidate sources, screens declared terms, copies only explicitly
quarantine-permitted local files, hashes them, and checks D2-D6 evidence. It never
crawls the web, accepts remote URLs, grants training rights, or starts training.
"""
from __future__ import annotations
import argparse, hashlib, json, shutil, sys
from datetime import datetime, timezone
from pathlib import Path

STATUSES = {"PASS", "CONDITIONAL", "HOLD", "REJECT"}
PRODUCTS = {
    "PR01": "Coconut Harvest AI", "PR02": "PUI89 Sentinel",
    "PR03": "AI HOME", "PR04": "AI NOMAD",
    "PR05": "PUI89 AI Global SUV", "PR06": "PUI89 AI Step-Through Scooter",
}
TOPICS = [f"P{i:02d}" for i in range(1, 13)]
REQUIRED_GATES = ("d2_rights", "d3_privacy", "d4_integrity", "d5_annotation", "d6_split")
def now(): return datetime.now(timezone.utc).isoformat()
def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
def dump(path, obj):
    p=Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()
def workstream_ids():
    return [f"{p}-{t}" for p in PRODUCTS for t in TOPICS]
def screen(candidate):
    """Conservative screen from declared evidence; human review remains mandatory."""
    status = candidate.get("decision","HOLD")
    if candidate.get("technology_origin_review") == "REJECT":
        return "REJECT", ["technology dependency is China-origin/China-controlled or otherwise prohibited"]
    if candidate.get("technology_origin_review") == "HOLD":
        return "HOLD", ["technology dependency origin/control review is unresolved"]
    if status not in STATUSES: return "HOLD", ["decision must be PASS, CONDITIONAL, HOLD or REJECT"]
    reasons=[]
    license_name=str(candidate.get("license","")).upper()
    if not license_name or any(x in license_name for x in ("UNKNOWN","UNCLEAR","TBD")):
        reasons.append("licence is missing or unclear")
    if any(x in license_name for x in ("CC BY-NC","NON-COMMERCIAL","CC BY-NC-SA")):
        return "REJECT", ["non-commercial restriction conflicts with PUI89 commercial use"]
    if candidate.get("commercial_ai_training") is not True:
        reasons.append("commercial AI-training permission not explicitly evidenced")
    if candidate.get("adaptation_allowed") is not True:
        reasons.append("adaptation/processing permission not explicitly evidenced")
    if not candidate.get("rights_evidence_ref"):
        reasons.append("rights evidence reference missing")
    if candidate.get("privacy_status") not in ("CLEARED","NOT_PERSONAL_DATA"):
        reasons.append("privacy/consent status not cleared")
    if not candidate.get("provenance_ref"):
        reasons.append("source provenance reference missing")
    if candidate.get("decision")=="REJECT": return "REJECT", reasons or ["human reviewer rejected source"]
    if candidate.get("decision")=="HOLD": return "HOLD", reasons or ["human review required"]
    if reasons: return "CONDITIONAL", reasons
    if status == "CONDITIONAL": return "CONDITIONAL", ["candidate remains conditional pending human review"]
    return "PASS", ["declared evidence complete; independent human verification still required"]
def ingest(candidate, source_path, quarantine_root):
    if candidate.get("decision") not in ("PASS","CONDITIONAL"):
        raise ValueError("Only screened PASS/CONDITIONAL candidates may enter quarantine")
    if candidate.get("quarantine_copy_allowed") is not True:
        raise ValueError("Source terms do not explicitly permit quarantine copying/retention")
    src=Path(source_path)
    if not src.is_file(): raise ValueError("source_path must be an existing local file; remote URLs are not accepted")
    digest=sha256(src)
    asset_id=candidate.get("asset_id") or candidate.get("candidate_id","ASSET-UNASSIGNED")
    dest=Path(quarantine_root)/asset_id/digest[:12]/src.name
    dest.parent.mkdir(parents=True,exist_ok=True)
    if not dest.exists(): shutil.copy2(src,dest)
    return {"asset_id":asset_id,"sha256":digest,"quarantine_path":str(dest),
            "bytes":dest.stat().st_size,"ingested_at":now(),"training_authorized":False,
            "status":"QUARANTINED_NOT_TRAINABLE"}
def check_gates(asset):
    errors=[]
    for key in ("asset_id","sha256","rights_evidence_ref","privacy_evidence_ref",
                "provenance_evidence_ref","annotation_version","split","reviewer"):
        if not asset.get(key): errors.append(f"missing {key}")
    if asset.get("decision")!="PASS": errors.append("decision must be PASS")
    for gate in REQUIRED_GATES:
        if asset.get(gate) is not True: errors.append(f"{gate} must be true")
    if asset.get("split") not in ("TRAIN","VALIDATION","TEST","EXTERNAL_TEST"):
        errors.append("split must be TRAIN, VALIDATION, TEST or EXTERNAL_TEST")
    digest=asset.get("sha256","")
    if len(digest)!=64 or any(c not in "0123456789abcdefABCDEF" for c in digest):
        errors.append("sha256 must be a 64-character hex digest")
    return errors
def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    q=sub.add_parser("screen"); q.add_argument("--candidate",required=True); q.add_argument("--out",required=True)
    q=sub.add_parser("ingest"); q.add_argument("--candidate",required=True); q.add_argument("--source-path",required=True); q.add_argument("--quarantine-root",required=True); q.add_argument("--out",required=True)
    q=sub.add_parser("gate-check"); q.add_argument("--asset",required=True); q.add_argument("--out",required=True)
    q=sub.add_parser("coverage"); q.add_argument("--out",required=True)
    a=p.parse_args()
    try:
        if a.cmd=="screen":
            c=load(a.candidate); status,reasons=screen(c)
            result={"candidate_id":c.get("candidate_id"),"screen_status":status,"reasons":reasons,
                    "screened_at":now(),"human_verification_required":True,"training_authorized":False}
        elif a.cmd=="ingest":
            c=load(a.candidate); result=ingest(c,a.source_path,a.quarantine_root)
        elif a.cmd=="gate-check":
            asset=load(a.asset); errors=check_gates(asset)
            result={"asset_id":asset.get("asset_id"),"status":"READY_FOR_FOUNDER_D7_REVIEW" if not errors else "BLOCKED",
                    "errors":errors,"training_started":False,"d7_authorized":False}
        else:
            rows=[{"workstream_id":w,"intake_enabled":True,"candidate_assets":0,
                   "d2_d6_approved_assets":0,"d7_authorized_assets":0,
                   "status":"OPEN_FOR_DISCOVERY_NOT_TRAINABLE"} for w in workstream_ids()]
            Path(a.out).parent.mkdir(parents=True,exist_ok=True)
            import csv
            with open(a.out,"w",newline="",encoding="utf-8") as f:
                writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
            result={"workstreams":len(rows),"products":len(PRODUCTS),"topics":len(TOPICS),"report":a.out}
        dump(a.out,result) if a.cmd!="coverage" else None
        print(json.dumps(result,indent=2,ensure_ascii=False))
        return 0
    except (OSError,ValueError,KeyError,json.JSONDecodeError) as e:
        print(json.dumps({"status":"BLOCKED","error":str(e)},indent=2),file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
