#!/usr/bin/env python3
"""Download one pinned, allowlisted PUI89 model binary into local quarantine.

This tool never downloads datasets, executes model code, installs packages, or
commits binaries. It fails closed unless rights and non-China attestations are
provided by an authorized reviewer. A successful SHA-256 check is integrity
evidence only, not legal clearance or training approval.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import urllib.request

MODEL = {
    "model_id": "HuggingFaceTB/SmolVLM2-500M-Video-Instruct",
    "revision": "3444947b810d9efa1173515e44396d7710ba1042",
    "filename": "model.safetensors",
    "url": "https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct/resolve/3444947b810d9efa1173515e44396d7710ba1042/model.safetensors",
    "size_bytes": 2_030_000_000,
    "sha256": "b9bfd456c9472c0acd5719d6e514c4b859891af205ee1a736552fd3497b8b0c3",
    "license": "Apache-2.0 (checkpoint license as stated by publisher)",
}

CHUNK = 8 * 1024 * 1024
MAX_DOWNLOAD_BYTES = 2_500_000_000  # hard ceiling; publisher size is approximate


def validate_download_size(content_length: str | None, max_bytes: int = MAX_DOWNLOAD_BYTES) -> None:
    """Reject oversized responses before or during transfer."""
    if content_length is None:
        return
    try:
        size = int(content_length)
    except (TypeError, ValueError):
        raise RuntimeError("Invalid Content-Length header")
    if size < 0 or size > max_bytes:
        raise RuntimeError(f"Download exceeds safety limit ({size} > {max_bytes} bytes)")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(CHUNK), b""):
            digest.update(block)
    return digest.hexdigest()


def require_attestations(args: argparse.Namespace) -> None:
    required = {
        "rights_review_id": args.rights_review_id,
        "commercial_training_rights_evidence": args.commercial_training_rights_evidence,
        "origin_control_review_id": args.origin_control_review_id,
        "source_country": args.source_country,
        "beneficial_owner_country": args.beneficial_owner_country,
        "controller_country": args.controller_country,
        "processing_country": args.processing_country,
        "code_dependency_review_id": args.code_dependency_review_id,
    }
    missing = [key for key, value in required.items() if not value.strip()]
    if missing:
        raise SystemExit("BLOCKED: missing reviewer evidence: " + ", ".join(missing))
    placeholders = {"todo", "tbd", "unknown", "n/a", "na", "none", "null", "verified country",
                    "rights-review-id", "origin-control-review-id", "evidence reference"}
    invalid = [key for key, value in required.items() if value.strip().casefold() in placeholders]
    if invalid:
        raise SystemExit("BLOCKED: placeholder values are not evidence: " + ", ".join(invalid))
    countries = [
        args.source_country,
        args.beneficial_owner_country,
        args.controller_country,
        args.processing_country,
    ]
    prohibited = ("china", "中国", "prc", "people's republic of china",
                  "mainland china", "hong kong", "香港", "macau", "macao", "澳门")
    if any(any(term in country.casefold() for term in prohibited) for country in countries):
        raise SystemExit("REJECTED: PUI89 excludes China-origin, China-controlled, or China-processed resources.")
    if not args.founder_approval:
        raise SystemExit("BLOCKED: explicit Founder approval flag is required.")


def download(url: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=destination.parent, prefix=".pui89-", delete=False) as tmp:
        temp_path = Path(tmp.name)
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "PUI89-model-intake/1.0"})
            with urllib.request.urlopen(request, timeout=60) as response:
                if response.status != 200:
                    raise RuntimeError(f"Unexpected HTTP status: {response.status}")
                validate_download_size(response.headers.get("Content-Length"))
                total = 0
                while True:
                    block = response.read(CHUNK)
                    if not block:
                        break
                    total += len(block)
                    if total > MAX_DOWNLOAD_BYTES:
                        raise RuntimeError(
                            f"Download exceeded safety limit ({total} > {MAX_DOWNLOAD_BYTES} bytes)"
                        )
                    tmp.write(block)
            tmp.flush()
            os.fsync(tmp.fileno())
        except Exception:
            temp_path.unlink(missing_ok=True)
            raise
    temp_path.replace(destination)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quarantine", type=Path, default=Path("quarantine/models"))
    parser.add_argument("--rights-review-id", default="")
    parser.add_argument("--commercial-training-rights-evidence", default="")
    parser.add_argument("--origin-control-review-id", default="")
    parser.add_argument("--source-country", default="")
    parser.add_argument("--beneficial-owner-country", default="")
    parser.add_argument("--controller-country", default="")
    parser.add_argument("--processing-country", default="")
    parser.add_argument("--code-dependency-review-id", default="")
    parser.add_argument("--founder-approval", action="store_true")
    args = parser.parse_args()

    require_attestations(args)
    target = args.quarantine / MODEL["sha256"] / MODEL["filename"]
    manifest_path = target.parent / "intake-manifest.json"
    if target.exists():
        actual = sha256_file(target)
        if actual != MODEL["sha256"]:
            raise SystemExit(f"QUARANTINE INTEGRITY FAILURE: expected {MODEL['sha256']}, got {actual}")
        print(f"ALREADY_PRESENT_VERIFIED sha256={actual} path={target}")
        return 0

    print(f"Downloading pinned model binary ({MODEL['size_bytes']} bytes expected).")
    download(MODEL["url"], target)
    actual = sha256_file(target)
    if actual != MODEL["sha256"]:
        target.unlink(missing_ok=True)
        raise SystemExit(f"SHA-256 mismatch; file deleted. expected={MODEL['sha256']} actual={actual}")

    record = {
        **MODEL,
        "actual_size_bytes": target.stat().st_size,
        "actual_sha256": actual,
        "status": "QUARANTINED_NOT_TRAIN_READY",
        "rights_review_id": args.rights_review_id,
        "commercial_training_rights_evidence": args.commercial_training_rights_evidence,
        "origin_control_review_id": args.origin_control_review_id,
        "source_country": args.source_country,
        "beneficial_owner_country": args.beneficial_owner_country,
        "controller_country": args.controller_country,
        "processing_country": args.processing_country,
        "code_dependency_review_id": args.code_dependency_review_id,
        "founder_approval_for_acquisition": True,
        "training_approval": False,
        "note": "Hash verifies integrity only. Independent model-code, dependency, data provenance, license obligations, safety and training gates remain required.",
    }
    manifest_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"QUARANTINED_NOT_TRAIN_READY sha256={actual} path={target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
