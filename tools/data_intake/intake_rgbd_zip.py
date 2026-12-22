#!/usr/bin/env python3
"""Safely inventory a ZIP dataset and write a SHA-256 intake manifest.

This tool does not decide legal clearance or training suitability. Those fields
remain false until a human reviews the source package and assets.
"""
from __future__ import annotations
import argparse, hashlib, json, re, shutil, stat, sys, zipfile
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone

IMAGE_EXTS = {'.png', '.jpg', '.jpeg', '.tif', '.tiff', '.bmp', '.webp', '.gif'}
VIDEO_EXTS = {'.mp4', '.mov', '.avi', '.mkv', '.webm', '.mpeg', '.mpg', '.m4v'}
AUDIO_EXTS = {'.wav', '.mp3', '.flac', '.m4a', '.ogg'}
TABULAR_EXTS = {'.csv', '.tsv', '.xlsx', '.xls', '.parquet', '.json', '.jsonl'}
DEPTH_EXTS = {'.npy', '.npz', '.pfm', '.exr', '.dpt'}

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def safe_member_name(name: str) -> bool:
    p = PurePosixPath(name.replace('\\', '/'))
    return not p.is_absolute() and '..' not in p.parts and not re.match(r'^[A-Za-z]:', name)

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--archive', required=True, type=Path)
    ap.add_argument('--out', required=True, type=Path, help='New or existing empty extraction directory')
    ap.add_argument('--manifest', required=True, type=Path)
    ap.add_argument('--max-uncompressed-gb', type=float, default=8.0)
    args = ap.parse_args()
    archive, out, manifest_path = args.archive.resolve(), args.out.resolve(), args.manifest.resolve()
    if not archive.is_file():
        print(f'ERROR: archive not found: {archive}', file=sys.stderr); return 2
    if not zipfile.is_zipfile(archive):
        print('ERROR: input is not a valid ZIP archive', file=sys.stderr); return 2
    if out.exists() and any(out.iterdir()):
        print(f'ERROR: extraction directory is not empty: {out}', file=sys.stderr); return 2
    out.mkdir(parents=True, exist_ok=True)
    entries, total = [], 0
    with zipfile.ZipFile(archive) as zf:
        infos = zf.infolist()
        for info in infos:
            if not safe_member_name(info.filename):
                print(f'ERROR: unsafe archive path: {info.filename}', file=sys.stderr); return 3
            mode = (info.external_attr >> 16) & 0xFFFF
            if stat.S_ISLNK(mode):
                print(f'ERROR: symlink entry blocked: {info.filename}', file=sys.stderr); return 3
            if info.is_dir(): continue
            total += info.file_size
            if total > args.max_uncompressed_gb * (1024 ** 3):
                print('ERROR: archive exceeds configured uncompressed-size limit', file=sys.stderr); return 3
        for info in infos:
            if info.is_dir(): continue
            dest = (out / Path(*PurePosixPath(info.filename.replace('\\','/')).parts)).resolve()
            if out not in dest.parents:
                print(f'ERROR: extraction path escaped output directory: {info.filename}', file=sys.stderr); return 3
            dest.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, dest.open('wb') as dst: shutil.copyfileobj(src, dst)
            rel = dest.relative_to(out).as_posix()
            ext = dest.suffix.lower()
            if ext in IMAGE_EXTS: kind = 'image_candidate'
            elif ext in VIDEO_EXTS: kind = 'video_candidate'
            elif ext in AUDIO_EXTS: kind = 'audio_candidate'
            elif ext in TABULAR_EXTS: kind = 'tabular_candidate'
            elif ext in DEPTH_EXTS: kind = 'depth_or_array_candidate'
            else: kind = 'other'
            entries.append({'path': rel, 'bytes': dest.stat().st_size, 'sha256': sha256_file(dest), 'kind': kind})
    counts = {}
    for entry in entries:
        counts[entry['kind']] = counts.get(entry['kind'], 0) + 1
    image_files = [e for e in entries if e['kind'] == 'image_candidate']
    video_files = [e for e in entries if e['kind'] == 'video_candidate']
    result = {
        'schema_version': 1, 'created_utc': datetime.now(timezone.utc).isoformat(),
        'source_archive': archive.name, 'archive_sha256': sha256_file(archive),
        'extraction_root': str(out),
        'summary': {'files': len(entries), 'image_candidates': len(image_files), 'video_candidates': len(video_files), 'by_kind': counts, 'uncompressed_bytes': total},
        'rights_reviewed': False, 'commercial_ml_cleared': False,
        'asset_provenance_reviewed': False, 'privacy_reviewed': False, 'training_approved': False,
        'files': entries,
        'notice': 'Inventory only. No training clearance is implied.'
    }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result['summary'], indent=2)); print(f'MANIFEST: {manifest_path}')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
