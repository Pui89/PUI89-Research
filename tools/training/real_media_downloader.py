#!/usr/bin/env python3
"""Download individually cleared real-media files into quarantine; never trains."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import URLError

MAX_BYTES=250_000_000
CHUNK=1024*1024
BLOCKED={"china","prc","mainland china","people's republic of china","中国","hong kong","macau","macao"}

def gate(item):
    if not isinstance(item,dict): return ["asset_record_not_object"]
    required=("asset_id","url","allowed_host","expected_sha256","rights_evidence_ref",
              "provenance_evidence_ref","licence_id","source_country","beneficial_owner_country",
              "controller_country","processing_country")
    missing=[k for k in required if not str(item.get(k,"")).strip()]
    for key in ("beneficial_owner_country","controller_country","processing_country"):
        if str(item.get(key,"")).strip().casefold() in BLOCKED: missing.append("prohibited_"+key)
    if item.get("commercial_use_permission") is not True: missing.append("commercial_use_permission_not_verified")
    if item.get("ai_training_permission") is not True: missing.append("ai_training_permission_not_verified")
    if item.get("adaptation_permission") is not True: missing.append("adaptation_permission_not_verified")
    if item.get("privacy_review_passed") is not True: missing.append("privacy_review_not_passed")
    if item.get("rights_review_passed") is not True: missing.append("rights_review_not_passed")
    if item.get("founder_download_approval") is not True: missing.append("founder_download_approval_missing")
    parsed=urlsplit(str(item.get("url","")))
    if parsed.scheme!="https" or not parsed.hostname: missing.append("https_url_required")
    elif parsed.hostname.casefold()!=str(item.get("allowed_host","")).casefold(): missing.append("host_allowlist_mismatch")
    if not re.fullmatch(r"[0-9a-fA-F]{64}",str(item.get("expected_sha256",""))): missing.append("expected_sha256_invalid")
    return sorted(set(missing))

class SameHostRedirect:
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        old=urlsplit(req.full_url).hostname; new=urlsplit(newurl).hostname
        if old!=new: raise URLError("cross-host redirect blocked")
        return super().redirect_request(req,fp,code,msg,headers,newurl)

def download(item,root):
    errors=gate(item)
    if errors: raise ValueError("BLOCKED: "+",".join(errors))
    target=root/item["asset_id"]
    if target.exists(): raise FileExistsError("refusing to overwrite existing quarantine asset")
    target.mkdir(parents=True,exist_ok=False)
    file_path=target/"asset.bin"; digest=hashlib.sha256(); total=0
    try:
        from urllib.request import build_opener, HTTPHandler, HTTPSHandler
        opener=build_opener(HTTPSHandler(),SameHostRedirect())
        req=Request(item["url"],headers={"User-Agent":"PUI89-RealMedia-Intake/1.0"})
        with opener.open(req,timeout=45) as response, file_path.open("xb") as out:
            if response.status!=200: raise ValueError("unexpected_http_status")
            length=response.headers.get("Content-Length")
            if length and int(length)>MAX_BYTES: raise ValueError("file_exceeds_250MB_limit")
            while True:
                block=response.read(CHUNK)
                if not block: break
                total+=len(block)
                if total>MAX_BYTES: raise ValueError("stream_exceeds_250MB_limit")
                digest.update(block); out.write(block)
        actual=digest.hexdigest()
        if actual.casefold()!=item["expected_sha256"].casefold(): raise ValueError("sha256_mismatch")
        record={**item,"actual_sha256":actual,"actual_size_bytes":total,
                "status":"QUARANTINED_NOT_TRAIN_READY","training_authorized":False}
        (target/"intake-manifest.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
        return record
    except Exception:
        if target.exists():
            for p in target.iterdir(): p.unlink(missing_ok=True)
            target.rmdir()
        raise

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--manifest",required=True,type=Path); ap.add_argument("--quarantine",type=Path,default=Path("quarantine/real-media")); args=ap.parse_args()
    data=json.loads(args.manifest.read_text(encoding="utf-8")); items=data.get("assets",[])
    if not isinstance(items,list) or not items: print("NO_CLEARED_ASSETS: manifest contains no assets",file=sys.stderr); return 4
    done=0; blocked=0
    for item in items:
        errors=gate(item)
        if errors:
            blocked+=1; print(f"HOLD {item.get('asset_id','?')}: {','.join(errors)}"); continue
        try:
            result=download(item,args.quarantine); done+=1; print(f"QUARANTINED_NOT_TRAIN_READY {result['asset_id']} sha256={result['actual_sha256']}")
        except Exception as exc:
            blocked+=1; print(f"FAILED {item.get('asset_id','?')}: {exc}")
    print(json.dumps({"downloaded_to_quarantine":done,"blocked_or_failed":blocked,"training_authorized":0}))
    return 0 if done and not blocked else (4 if not done else 5)
if __name__=="__main__": raise SystemExit(main())
