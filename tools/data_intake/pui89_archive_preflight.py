#!/usr/bin/env python3
"""Offline, non-extracting ZIP preflight for PUI89 dataset quarantine."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import stat
import sys
import zipfile
from collections import Counter
from pathlib import Path, PurePosixPath

DEFAULT_MAX_TOTAL_BYTES = 2 * 1024**3
DEFAULT_MAX_FILES = 100_000
DEFAULT_MAX_RATIO = 100.0

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def validate_member(info: zipfile.ZipInfo, max_ratio: float) -> list[str]:
    problems: list[str] = []
    raw = info.filename.replace("\\", "/")
    member = PurePosixPath(raw)
    if raw.startswith("/") or (len(raw) > 1 and raw[1] == ":"):
        problems.append("absolute_path")
    if ".." in member.parts:
        problems.append("path_traversal")
    mode = (info.external_attr >> 16) & 0xFFFF
    if stat.S_ISLNK(mode):
        problems.append("symlink")
    if info.flag_bits & 0x1:
        problems.append("encrypted_member")
    if info.file_size > 0 and info.compress_size == 0:
        problems.append("invalid_compressed_size")
    elif info.compress_size > 0 and info.file_size / info.compress_size > max_ratio:
        problems.append("compression_ratio_limit")
    return problems

def inspect_zip(path: Path, max_total_bytes: int, max_files: int,
                max_ratio: float, expected_sha256: str | None) -> dict:
    digest = sha256_file(path)
    report = {
        "archive": path.name, "archive_bytes": path.stat().st_size,
        "sha256": digest, "expected_sha256": expected_sha256,
        "sha256_match": None if expected_sha256 is None else digest.lower() == expected_sha256.lower(),
        "member_count": 0, "expanded_bytes": 0, "extensions": {},
        "issues": [], "status": "PASS", "extracted": False, "downloaded": False,
    }
    if expected_sha256 and not report["sha256_match"]:
        report["issues"].append("archive_sha256_mismatch")
    try:
        with zipfile.ZipFile(path, "r") as archive:
            infos = archive.infolist()
            report["member_count"] = len(infos)
            report["expanded_bytes"] = sum(i.file_size for i in infos)
            extensions = Counter(
                PurePosixPath(i.filename).suffix.lower() or "[no_extension]"
                for i in infos if not i.is_dir()
            )
            report["extensions"] = dict(sorted(extensions.items()))
            if len(infos) > max_files:
                report["issues"].append("member_count_limit")
            if report["expanded_bytes"] > max_total_bytes:
                report["issues"].append("expanded_size_limit")
            for info in infos:
                for issue in validate_member(info, max_ratio):
                    report["issues"].append(f"{issue}:{info.filename}")
            # Avoid decompressing content when structural/resource limits already fail.
            if not report["issues"]:
                bad_member = archive.testzip()
                if bad_member:
                    report["issues"].append(f"crc_failure:{bad_member}")
    except (zipfile.BadZipFile, OSError, RuntimeError) as exc:
        report["issues"].append(f"archive_read_error:{type(exc).__name__}")
    if report["issues"]:
        report["status"] = "HOLD"
    return report

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Existing local ZIP file; no download")
    parser.add_argument("--expected-sha256")
    parser.add_argument("--max-total-bytes", type=int, default=DEFAULT_MAX_TOTAL_BYTES,
                        help="Maximum expanded archive size (default: 2 GiB)")
    parser.add_argument("--max-files", type=int, default=DEFAULT_MAX_FILES)
    parser.add_argument("--max-ratio", type=float, default=DEFAULT_MAX_RATIO)
    parser.add_argument("--output", type=Path, help="Optional JSON report path")
    args = parser.parse_args(argv)
    if not args.archive.is_file():
        parser.error("archive must be an existing local file")
    result = inspect_zip(args.archive, args.max_total_bytes, args.max_files,
                         args.max_ratio, args.expected_sha256)
    rendered = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.write_text(rendered + os.linesep, encoding="utf-8")
    print(rendered)
    return 0 if result["status"] == "PASS" else 2

if __name__ == "__main__":
    sys.exit(main())
