#!/usr/bin/env python3
"""Lawful, approval-gated public Zenodo file acquisition. No login, cookies or bypass."""
from __future__ import annotations
import argparse, hashlib, json, os, re, sys, tempfile, urllib.request
from pathlib import Path
from urllib.parse import urlparse

ZENODO_API = "https://zenodo.org/api/records/"

def probe_record(record_id: str, max_bytes: int = 50_000_000) -> dict:
    if not re.fullmatch(r"[0-9]{4,12}", str(record_id)):
        raise ValueError("record_id must be a numeric Zenodo record ID")
    req = urllib.request.Request(ZENODO_API + record_id, headers={"User-Agent":"PUI89-Open-Data-Intake/1.0"})
    with urllib.request.urlopen(req, timeout=30) as response:
        record = json.load(response)
    metadata = record.get("metadata", {})
    access = record.get("access", {}).get("status")
    license_id = (metadata.get("license") or {}).get("id", "")
    files = []
    for item in record.get("files", []):
        key = item.get("key", "")
        links = item.get("links", {})
        if key.lower().endswith((".mp4", ".mov", ".avi", ".zip", ".jpg", ".jpeg", ".png")):
            files.append({"key":key,"size":item.get("size"),"checksum":item.get("checksum"),
                          "download_url":links.get("content") or links.get("download")})
    eligible = [x for x in files if isinstance(x["size"], int) and x["size"] <= max_bytes and x["download_url"]]
    return {"record_id":str(record_id),"record_url":f"https://zenodo.org/records/{record_id}",
            "access_status":access,"license_id":license_id,"title":metadata.get("title"),
            "creators":metadata.get("creators",[]),"files":files,"small_file_candidates":eligible,
            "probe_only":True,"downloaded":False}

def acquire(approval_path: Path, quarantine: Path) -> dict:
    approval=json.loads(approval_path.read_text(encoding="utf-8"))
    required=("asset_id","file_name","download_url","source_url","rights_evidence_url","license_name",
              "expected_md5","status","access_lawful","download_permission","commercial_use",
              "license_review","rights_review","technology_exclusion_review","processing_country",
              "approved_by","approved_at_utc")
    missing=[k for k in required if approval.get(k) in (None,"")]
    if missing: raise ValueError("missing approval fields: "+", ".join(missing))
    if approval["status"]!="DOWNLOAD-READY" or approval["access_lawful"] is not True or approval["download_permission"] is not True:
        raise PermissionError("exact file is not DOWNLOAD-READY with lawful access and download permission")
    if approval["commercial_use"] is not True or approval["license_review"]!="PASS" or approval["rights_review"]!="PASS":
        raise PermissionError("commercial-use rights and exact-file licence review must PASS")
    if approval["technology_exclusion_review"]!="PASS":
        raise PermissionError("technology-origin/dependency exclusion review must PASS")
    if "china" in str(approval["processing_country"]).lower() or "prc" in str(approval["processing_country"]).lower():
        raise PermissionError("China-based processing is prohibited")
    parsed=urlparse(approval["download_url"])
    if parsed.scheme!="https" or parsed.hostname not in {"zenodo.org","www.zenodo.org"}:
        raise PermissionError("only HTTPS direct file links from the approved Zenodo host are supported")
    if not re.search(r"/api/records/[0-9]+/files/[^/]+/(content|download)$", parsed.path):
        raise PermissionError("download URL must identify one exact public Zenodo record file")
    max_bytes=int(approval.get("max_bytes",50_000_000))
    quarantine.mkdir(parents=True,exist_ok=True)
    target=quarantine/Path(approval["file_name"]).name
    if target.exists(): raise FileExistsError(str(target))
    sha=hashlib.sha256(); md5=hashlib.md5(); total=0
    req=urllib.request.Request(approval["download_url"],headers={"User-Agent":"PUI89-Open-Data-Intake/1.0"})
    fd,tmp=tempfile.mkstemp(prefix=".pui89-",dir=quarantine)
    try:
        with os.fdopen(fd,"wb") as out, urllib.request.urlopen(req,timeout=45) as response:
            final=urlparse(response.geturl())
            host=final.hostname or ""
            if final.scheme!="https" or not (host in {"zenodo.org","www.zenodo.org"} or
                    (host.startswith("zenodo") and host.endswith(".s3.amazonaws.com"))):
                raise PermissionError("unexpected redirect host; only Zenodo or its named S3 object-storage host is allowed")
            while True:
                chunk=response.read(1024*1024)
                if not chunk: break
                total+=len(chunk)
                if total>max_bytes: raise ValueError("file exceeds approved max_bytes")
                sha.update(chunk); md5.update(chunk); out.write(chunk)
        if approval["expected_md5"] and md5.hexdigest().lower()!=str(approval["expected_md5"]).split(":")[-1].lower():
            raise ValueError("MD5 mismatch against the official record")
        os.replace(tmp,target)
    except Exception:
        try: os.unlink(tmp)
        except FileNotFoundError: pass
        raise
    evidence={**approval,"acquired_file":target.name,"size_bytes":total,"file_sha256":sha.hexdigest(),
              "computed_md5":md5.hexdigest(),"status":"QUARANTINE","privacy_review":"PENDING",
              "annotation_authorized":False,"training_authorized":False}
    sidecar=target.with_suffix(target.suffix+".provenance.json")
    sidecar.write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    return evidence

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest="cmd",required=True)
    q=sub.add_parser("probe");q.add_argument("record_id");q.add_argument("--max-bytes",type=int,default=50_000_000)
    a=sub.add_parser("acquire");a.add_argument("--approval",type=Path,required=True);a.add_argument("--quarantine",type=Path,required=True)
    args=p.parse_args()
    try:
        result=probe_record(args.record_id,args.max_bytes) if args.cmd=="probe" else acquire(args.approval,args.quarantine)
        print(json.dumps(result,indent=2,ensure_ascii=False))
    except Exception as exc:
        print(json.dumps({"status":"BLOCKED","error":str(exc)},indent=2),file=sys.stderr);return 2
    return 0
if __name__=="__main__": raise SystemExit(main())
