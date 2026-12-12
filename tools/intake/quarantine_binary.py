#!/usr/bin/env python3
"""Offline, single-file quarantine intake. Never extracts archives or approves training."""
from __future__ import annotations
import argparse, hashlib, json, os, re, shutil, stat, tempfile
from datetime import datetime, timezone
from pathlib import Path

ALLOWED = {".jpg",".jpeg",".png",".tif",".tiff",".bmp",".webp",".mp4",".mov",".mkv",".avi",
           ".m4v",".mpg",".mpeg",".pcd",".ply",".las",".laz",".bag",".db3",".mcap",
           ".csv",".json",".bin",".dat",".npy",".npz",".zip",".tar",".gz",".7z"}
def digest(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()
def quarantine(source: Path, root: Path, asset_id: str, evidence_ref: str, max_bytes: int):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{1,80}",asset_id):
        raise ValueError("asset_id must be 2-81 safe characters")
    if not evidence_ref.strip(): raise ValueError("rights/copy-retention evidence_ref is required")
    if source.is_symlink() or not source.is_file(): raise ValueError("source must be a regular non-symlink file")
    if source.suffix.lower() not in ALLOWED: raise ValueError(f"file extension not allowlisted: {source.suffix}")
    size=source.stat().st_size
    if size<=0 or size>max_bytes: raise ValueError(f"file size {size} outside allowed range 1..{max_bytes}")
    root.mkdir(parents=True,exist_ok=True)
    root=root.resolve()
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
        os.chmod(tmp,0o600)
        os.replace(tmp,dest)
        record={"asset_id":asset_id,"original_filename":source.name,"stored_filename":dest.name,
                "byte_size":size,"sha256":h.hexdigest(),"received_utc":datetime.now(timezone.utc).isoformat(),
                "copy_retention_evidence_ref":evidence_ref,"status":"QUARANTINE_ONLY",
                "training_authorized":False,"archive_extracted":False}
        meta=dest_dir/"quarantine-record.json"
        with meta.open("x",encoding="utf-8") as f: json.dump(record,f,indent=2); f.write("\n")
        os.chmod(meta,0o600)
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
    p.add_argument("--max-bytes",type=int,default=2*1024**3)
    a=p.parse_args()
    try: print(json.dumps(quarantine(a.source,a.root,a.asset_id,a.evidence_ref,a.max_bytes),indent=2)); return 0
    except Exception as e: print(f"QUARANTINE REJECTED: {e}"); return 2
if __name__=="__main__": raise SystemExit(main())
