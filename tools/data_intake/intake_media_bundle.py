#!/usr/bin/env python3
"""Local, rights-neutral intake for image/video/audio/tabular/sensor bundles.

ZIP extraction is path-safe. The generated manifest never grants legal clearance.
Optional inspection tools (Pillow/ffprobe) are used only when already installed.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, re, shutil, stat, subprocess, sys, zipfile
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone

EXT = {
    "image": {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp", ".webp"},
    "video": {".mp4", ".mov", ".avi", ".mkv", ".webm", ".m4v"},
    "audio": {".wav", ".flac", ".mp3", ".m4a"},
    "tabular": {".csv", ".tsv", ".parquet", ".json", ".jsonl", ".xlsx", ".xls"},
    "sensor": {".bag", ".mcap", ".pcd", ".ply", ".las", ".laz", ".bin"},
    "document": {".pdf", ".txt", ".md", ".xml", ".yaml", ".yml"},
}
def kind(p: Path) -> str:
    return next((k for k, exts in EXT.items() if p.suffix.lower() in exts), "other")
def digest(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1024 * 1024), b""): h.update(b)
    return h.hexdigest()
def safe_name(name: str) -> bool:
    p = PurePosixPath(name.replace("\\", "/"))
    return not p.is_absolute() and ".." not in p.parts and not re.match(r"^[A-Za-z]:", name)
def extract_zip(archive: Path, out: Path, limit: int) -> None:
    if not zipfile.is_zipfile(archive): raise ValueError("not a valid ZIP archive")
    if out.exists() and any(out.iterdir()): raise ValueError("output directory must be empty")
    out.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as z:
        infos = z.infolist()
        total = sum(i.file_size for i in infos if not i.is_dir())
        if total > limit: raise ValueError("uncompressed archive exceeds size limit")
        for i in infos:
            if not safe_name(i.filename): raise ValueError(f"unsafe path blocked: {i.filename}")
            mode = (i.external_attr >> 16) & 0xffff
            if stat.S_ISLNK(mode): raise ValueError(f"symlink blocked: {i.filename}")
        for i in infos:
            if i.is_dir(): continue
            dest = (out / Path(*PurePosixPath(i.filename.replace("\\", "/")).parts)).resolve()
            if out.resolve() not in dest.parents: raise ValueError("archive path escaped output")
            dest.parent.mkdir(parents=True, exist_ok=True)
            with z.open(i) as src, dest.open("wb") as dst: shutil.copyfileobj(src, dst)
def inspect_image(p: Path):
    try:
        from PIL import Image
        with Image.open(p) as im:
            im.verify()
        with Image.open(p) as im:
            return {"valid": True, "width": im.width, "height": im.height, "mode": im.mode}
    except ImportError: return {"inspection": "skipped_pillow_not_installed"}
    except Exception as e: return {"valid": False, "error": str(e)[:240]}
def inspect_video(p: Path):
    exe = shutil.which("ffprobe")
    if not exe: return {"inspection": "skipped_ffprobe_not_installed"}
    try:
        x = subprocess.run([exe, "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate", "-of", "json", str(p)], capture_output=True, text=True, timeout=30, check=True)
        return {"ffprobe": json.loads(x.stdout)}
    except Exception as e: return {"inspection_error": str(e)[:240]}
def inspect_csv(p: Path):
    if p.suffix.lower() not in {".csv", ".tsv"}: return {}
    try:
        with p.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f, delimiter="\t" if p.suffix.lower()==".tsv" else ",")
            header = next(reader, [])
            sample = [r for _, r in zip(range(5), reader)]
        return {"columns": header[:100], "sample_rows": len(sample)}
    except Exception as e: return {"table_inspection_error": str(e)[:240]}
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", required=True, type=Path, help="ZIP archive or existing directory")
    ap.add_argument("--out", required=True, type=Path, help="Extraction directory (ZIP only)")
    ap.add_argument("--manifest", required=True, type=Path)
    ap.add_argument("--max-uncompressed-gb", type=float, default=20.0)
    a = ap.parse_args()
    src = a.source.resolve(); out = a.out.resolve()
    if not src.exists(): print("ERROR: source not found", file=sys.stderr); return 2
    try:
        if src.is_file(): extract_zip(src, out, int(a.max_uncompressed_gb * 1024**3)); root = out
        elif src.is_dir(): root = src
        else: raise ValueError("source must be a ZIP or directory")
        files = []
        for p in sorted(x for x in root.rglob("*") if x.is_file()):
            k = kind(p); item = {"path": p.relative_to(root).as_posix(), "bytes": p.stat().st_size, "sha256": digest(p), "kind": k}
            if k == "image": item["inspection"] = inspect_image(p)
            elif k == "video": item["inspection"] = inspect_video(p)
            elif k == "tabular": item["inspection"] = inspect_csv(p)
            files.append(item)
        counts = {k: sum(x["kind"] == k for x in files) for k in [*EXT, "other"]}
        manifest = {
            "schema_version": 2, "created_utc": datetime.now(timezone.utc).isoformat(),
            "source": src.name, "data_root": str(root), "summary": {"files": len(files), "by_kind": counts},
            "rights_reviewed": False, "commercial_ml_cleared": False,
            "asset_provenance_reviewed": False, "privacy_reviewed": False, "training_approved": False,
            "files": files, "notice": "Inventory and technical inspection only; no licence or training clearance implied."
        }
        a.manifest.parent.mkdir(parents=True, exist_ok=True)
        a.manifest.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        print(json.dumps(manifest["summary"], indent=2)); print(f"MANIFEST: {a.manifest}")
        return 0
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr); return 3
if __name__ == "__main__": raise SystemExit(main())
