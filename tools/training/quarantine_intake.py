"""Offline, content-addressed quarantine for user-authorized local asset files.

This utility copies a supplied file into a restricted quarantine folder, computes
SHA-256 while copying, never extracts archives, and never marks data train-ready.
"""
from __future__ import annotations
import hashlib, json, os, shutil, stat, tempfile
from pathlib import Path
from .asset_intake_gate import screen_asset_candidate

class QuarantineBlocked(ValueError): pass

def _sha256_path(path):
    digest=hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda:handle.read(1024*1024),b""):
            digest.update(chunk)
    return digest.hexdigest()

def quarantine_local_file(source_path, quarantine_root, metadata, *, max_bytes=20_000_000_000):
    decision=screen_asset_candidate(metadata)
    if not decision["quarantine_eligible"]:
        raise QuarantineBlocked("asset_not_eligible_for_quarantine:"+",".join(decision["reasons"]))
    src_input=Path(source_path)
    if src_input.is_symlink(): raise QuarantineBlocked("source_symlink_not_allowed")
    try: src=src_input.resolve(strict=True)
    except FileNotFoundError as exc: raise QuarantineBlocked("source_file_not_found") from exc
    if not src.is_file(): raise QuarantineBlocked("source_must_be_regular_file")
    before=src.stat()
    if before.st_size<=0 or before.st_size>max_bytes: raise QuarantineBlocked("source_size_out_of_policy")
    root=Path(quarantine_root)
    root.mkdir(parents=True,exist_ok=True)
    root=root.resolve(strict=True)
    if src==root or root in src.parents: raise QuarantineBlocked("source_inside_quarantine_root")
    tmp_path=None
    digest=hashlib.sha256(); copied=0
    try:
        with src.open("rb") as reader, tempfile.NamedTemporaryFile(mode="wb",dir=root,prefix=".incoming-",delete=False) as writer:
            tmp_path=Path(writer.name)
            os.chmod(tmp_path,stat.S_IRUSR|stat.S_IWUSR)
            while True:
                chunk=reader.read(1024*1024)
                if not chunk: break
                copied+=len(chunk)
                if copied>max_bytes: raise QuarantineBlocked("source_size_exceeded_during_copy")
                digest.update(chunk); writer.write(chunk)
            writer.flush(); os.fsync(writer.fileno())
        after=src.stat()
        if (before.st_size,before.st_mtime_ns,before.st_ino)!=(after.st_size,after.st_mtime_ns,after.st_ino):
            raise QuarantineBlocked("source_changed_during_copy")
        sha=digest.hexdigest()
        if copied!=before.st_size: raise QuarantineBlocked("copied_size_mismatch")
        destination_dir=root/sha[:2]
        destination_dir.mkdir(mode=0o700,exist_ok=True)
        os.chmod(destination_dir,stat.S_IRWXU)
        destination=destination_dir/sha
        if destination.exists():
            if _sha256_path(destination)!=sha:
                raise QuarantineBlocked("existing_content_address_collision")
            tmp_path.unlink(missing_ok=True)
        else:
            os.replace(tmp_path,destination)
            os.chmod(destination,stat.S_IRUSR|stat.S_IWUSR)
        record={"asset_id":metadata["asset_id"],"sha256":sha,"size_bytes":copied,
                "quarantine_path":str(destination.relative_to(root)),
                "status":"QUARANTINED_NOT_TRAIN_READY",
                "screening":decision,"metadata":metadata,
                "archive_extracted":False,"training_authorized":False}
        sidecar=destination.with_name(destination.name+".intake.json")
        sidecar.write_text(json.dumps(record,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        os.chmod(sidecar,stat.S_IRUSR|stat.S_IWUSR)
        return record
    finally:
        if tmp_path is not None and tmp_path.exists(): tmp_path.unlink()
