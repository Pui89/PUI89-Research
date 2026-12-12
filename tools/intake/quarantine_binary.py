#!/usr/bin/env python3
"""Offline, single-file PUI89 quarantine intake. No extraction, network or training approval."""
from __future__ import annotations
import argparse, hashlib, json, os, re, shutil, tempfile
from datetime import datetime, timezone
from pathlib import Path

ALLOWED = {".jpg",".jpeg",".png",".tif",".tiff",".bmp",".webp",".mp4",".mov",".mkv",".avi",
           ".m4v",".mpg",".mpeg",".pcd",".ply",".las",".laz",".bag",".db3",".mcap",
           ".csv",".json",".bin",".dat",".npy",".npz",".zip",".tar",".gz",".7z"}
UNKNOWN = {"", "unknown", "undisclosed", "unspecified", "multiple", "various", "various countries", "not stated", "n/a", "na"}

def blocked_country(value: str) -> bool:
    text = str(value).strip().lower()
    negative = re.search(r"\\b(outside|not\\s+(?:in|based\\s+in|processed\\s+in|from)|no|exclude|excluding)\\s+(?:of\\s+)?(china|prc|mainland\\s+china|people'?s\\s+republic\\s+of\\s+china)\\b", text)
    if negative:
        return False
    return bool(re.search(r"\\b(china|prc|mainland\\s+china|people'?s\\s+republic\\s+of\\s+china)\\b", text))

def validate_country(value: str, field: str) -> str:
    text = str(value).strip()
    if text.lower() in UNKNOWN or any(x in text.lower() for x in ("unknown", "undisclosed", "unspecified", "various countries", "multiple countries")):
        raise ValueError(f"{field} must be a verified country; unknown origin/control is HOLD")
    if blocked_country(text):
        raise ValueError(f"{field} is China-linked; PUI89 excludes China-origin/controlled resources")
    return text

def digest(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

def quarantine(source: Path, root: Path, asset_id: str, evidence_ref: str, max_bytes: int,
               media_origin_country: str, beneficial_owner_country: str, processing_country: str):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{1,80}",asset_id):
        raise ValueError("asset_id must be 2-81 safe characters")
    if not evidence_ref.strip(): raise ValueError("lawful download/copy-retention evidence_ref is required")
    media_origin_country=validate_country(media_origin_country,"media_origin_country")
    beneficial_owner_country=validate_country(beneficial_owner_country,"beneficial_owner_country")
    processing_country=validate_country(processing_country,"processing_country")
    if source.is_symlink() or not source.is_file(): raise ValueError("source must be a regular non-symlink file")
    if source.suffix.lower() not in ALLOWED: raise ValueError(f"file extension not allowlisted: {source.suffix}")
    size=source.stat().st_size
    if size<=0 or size>max_bytes: raise ValueError(f"file size {size} outside allowed range 1..{max_bytes}")
    if root.is_symlink(): raise ValueError("quarantine root must not be a symlink")
    root.mkdir(parents=True,exist_ok=True,mode=0o700)
    root=root.resolve()
    repo_root=Path(__file__).resolve().parents[2]
    try:
        root.relative_to(repo_root)
    except ValueError:
        pass
    else:
        raise ValueError("quarantine root must be outside the Git repository; never commit raw media")
    os.chmod(root,0o700)
    dest_dir=root/asset_id
    dest_dir.mkdir(mode=0o700,exist_ok=False)
    dest=dest_dir/(asset_id+source.suffix.lower())
    fd,tmp=tempfile.mkstemp(prefix=".incoming-",dir=dest_dir)
    h=hashlib.sha256()
    try:
        with os.fdopen(fd,"wb") as out, source.open("rb") as inp:
            for block in iter(lambda:inp.read(1024*1024),b""):
                out.write(block); h.update(block)
            out.flush(); os.fsync(out.fileno())
        os.chmod(tmp,0o400)
        os.replace(tmp,dest)
        record={"asset_id":asset_id,"original_filename":source.name,"stored_filename":dest.name,
                "byte_size":size,"sha256":h.hexdigest(),"received_utc":datetime.now(timezone.utc).isoformat(),
                "copy_retention_evidence_ref":evidence_ref,"media_origin_country":media_origin_country,
                "beneficial_owner_country":beneficial_owner_country,"processing_country":processing_country,
                "status":"QUARANTINE_ONLY","rights_reviewed":False,"privacy_reviewed":False,
                "training_authorized":False,"archive_extracted":False}
        meta=dest_dir/"quarantine-record.json"
        with meta.open("x",encoding="utf-8") as f:
            json.dump(record,f,indent=2); f.write("\\n")
        os.chmod(meta,0o400)
        return record
    except Exception:
        try: os.unlink(tmp)
        except FileNotFoundError: pass
        shutil.rmtree(dest_dir,ignore_errors=True)
        raise

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",required=True,type=Path); p.add_argument("--root",required=True,type=Path)
    p.add_argument("--asset-id",required=True); p.add_argument("--evidence-ref",required=True)
    p.add_argument("--media-origin-country",required=True); p.add_argument("--beneficial-owner-country",required=True)
    p.add_argument("--processing-country",required=True)
    p.add_argument("--max-bytes",type=int,default=2*1024**3)
    a=p.parse_args()
    try:
        print(json.dumps(quarantine(a.source,a.root,a.asset_id,a.evidence_ref,a.max_bytes,
            a.media_origin_country,a.beneficial_owner_country,a.processing_country),indent=2))
        return 0
    except Exception as e:
        print(f"QUARANTINE REJECTED: {e}")
        return 2

if __name__=="__main__": raise SystemExit(main())
