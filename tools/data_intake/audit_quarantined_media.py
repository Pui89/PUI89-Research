#!/usr/bin/env python3
"""Audit quarantined image/video files without changing them or approving training.

Images are decoded with Pillow when installed. Videos are probed with ffprobe
when installed. Missing optional decoders are reported as NOT_INSPECTED.
No network access, downloads, extraction, uploads, or model training occur.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path, PurePosixPath

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp", ".webp", ".gif"}
VIDEO_EXTS = {".mp4", ".mov", ".avi", ".mkv", ".webm", ".mpeg", ".mpg", ".m4v"}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def resolve_member(root: Path, relative: object) -> Path:
    if not isinstance(relative, str) or not relative or "\x00" in relative:
        raise ValueError("invalid relative path")
    normalized = relative.replace("\\", "/")
    rel = PurePosixPath(normalized)
    if rel.is_absolute() or any(part in ("", ".", "..") for part in rel.parts):
        raise ValueError("unsafe relative path")
    candidate = root.joinpath(*rel.parts)
    resolved = candidate.resolve(strict=True)
    resolved.relative_to(root.resolve(strict=True))
    if candidate.is_symlink() or not resolved.is_file():
        raise ValueError("not a regular file")
    return resolved


def inspect_image(path: Path) -> dict:
    try:
        from PIL import Image
    except ImportError:
        return {"status": "NOT_INSPECTED", "reason": "Pillow is not installed"}
    try:
        with Image.open(path) as image:
            image.verify()
        with Image.open(path) as image:
            return {
                "status": "DECODED",
                "format": image.format,
                "width": image.width,
                "height": image.height,
                "frames": getattr(image, "n_frames", 1),
                "has_exif": bool(image.getexif()),
            }
    except Exception as exc:
        return {"status": "CORRUPT_OR_UNSUPPORTED", "reason": type(exc).__name__}


def inspect_video(path: Path, timeout: int) -> dict:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        return {"status": "NOT_INSPECTED", "reason": "ffprobe is not installed"}
    command = [
        ffprobe, "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=codec_name,width,height,avg_frame_rate,nb_frames,duration",
        "-of", "json", str(path),
    ]
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, timeout=timeout, check=False
        )
        if completed.returncode != 0:
            return {"status": "CORRUPT_OR_UNSUPPORTED", "reason": "ffprobe failed"}
        payload = json.loads(completed.stdout)
        streams = payload.get("streams", [])
        if not streams:
            return {"status": "NO_VIDEO_STREAM"}
        stream = streams[0]
        return {
            "status": "PROBED_METADATA_ONLY",
            "codec": stream.get("codec_name"),
            "width": stream.get("width"),
            "height": stream.get("height"),
            "frame_rate": stream.get("avg_frame_rate"),
            "frame_count": stream.get("nb_frames"),
            "duration_seconds": stream.get("duration"),
            "notice": "Metadata probe only; full video decode and frame review not performed.",
        }
    except subprocess.TimeoutExpired:
        return {"status": "TIMEOUT"}
    except (OSError, json.JSONDecodeError):
        return {"status": "PROBE_ERROR"}


def audit(manifest: object, root: Path, timeout: int = 20) -> dict:
    if not isinstance(manifest, dict) or not isinstance(manifest.get("files"), list):
        raise ValueError("manifest must contain a files list")
    results = []
    for entry in manifest["files"]:
        if not isinstance(entry, dict):
            results.append({"status": "INVALID_MANIFEST_ENTRY"})
            continue
        rel = entry.get("path")
        ext = Path(str(rel)).suffix.lower()
        if ext not in IMAGE_EXTS | VIDEO_EXTS:
            continue
        try:
            path = resolve_member(root, rel)
            actual_hash = sha256_file(path)
            expected_hash = entry.get("sha256")
            hash_status = "MATCH" if expected_hash == actual_hash else "MISMATCH_OR_UNDECLARED"
            if ext in IMAGE_EXTS:
                media = inspect_image(path)
                media_type = "image"
            else:
                media = inspect_video(path, timeout)
                media_type = "video"
            results.append({
                "path": rel, "media_type": media_type, "bytes": path.stat().st_size,
                "sha256": actual_hash, "manifest_hash_status": hash_status, **media,
            })
        except (OSError, ValueError) as exc:
            results.append({"path": rel, "status": "BLOCKED_PATH_OR_FILE", "reason": str(exc)})

    counts = {}
    for item in results:
        status = item.get("status", "UNKNOWN")
        counts[status] = counts.get(status, 0) + 1
    return {
        "schema_version": 1,
        "media_items_audited": len(results),
        "status_counts": counts,
        "results": results,
        "training_approved": False,
        "notice": (
            "Technical preflight only. Metadata/decode results do not establish rights, "
            "provenance, privacy, annotation quality, task fit, or training approval."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--timeout", type=int, default=20)
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        report = audit(manifest, args.root, max(1, args.timeout))
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"media_items_audited": report["media_items_audited"],
                      "status_counts": report["status_counts"],
                      "report": str(args.out)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
