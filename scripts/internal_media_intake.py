#!/usr/bin/env python3
"""Fail-closed, evidence-gated media intake for PUI89.

Only assets with explicit commercial-use permission and verified non-China
origin/control declarations may be downloaded. A passing metadata gate is not
a substitute for human legal review of the exact asset and its evidence.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys
import urllib.request

ALLOWED_PRODUCTS = {
    "coconut_harvest_ai", "sentinel", "ai_home", "ai_nomad",
    "global_suv", "step_through_scooter"
}
# Narrow allow-list. Share-alike is commercially usable but still requires
# asset-level compatibility review; no broad licence-family matching.
LICENSE_ALIASES = {
    "cc0-1.0": "cc0-1.0",
    "cc0-1-0": "cc0-1.0",
    "cc-by-4.0": "cc-by-4.0",
    "cc-by-sa-4.0": "cc-by-sa-4.0",
    "public-domain": "public-domain",
    "public domain": "public-domain",
    "pd": "public-domain",
}
CHINA_COUNTRY_NAMES = {
    "china", "prc", "p.r.c.", "people's republic of china",
    "people’s republic of china", "mainland china"
}


def normalize_license(value: str) -> str:
    value = re.sub(r"\s+", " ", (value or "").strip().lower())
    value = value.replace("_", "-")
    value = re.sub(r"\s*-\s*", "-", value)
    value = re.sub(r"\s+", "-", value)
    return LICENSE_ALIASES.get(value, value)


def license_allowed(value: str, commercial_permission: bool) -> tuple[bool, str]:
    if commercial_permission is not True:
        return False, "commercial_permission_not_explicit"
    normalized = normalize_license(value)
    if not normalized:
        return False, "missing_license"
    if normalized not in {"cc0-1.0", "cc-by-4.0", "cc-by-sa-4.0", "public-domain"}:
        return False, "license_not_on_pui89_allowlist_or_requires_review"
    return True, "license_candidate_requires_asset_level_review"


def _https(value: object) -> bool:
    return isinstance(value, str) and value.startswith("https://")


def validate_asset(item: dict) -> tuple[bool, str]:
    """Validate required declarations without inferring provenance or rights."""
    if item.get("product") not in ALLOWED_PRODUCTS:
        return False, "unknown_product"
    if item.get("media_type") not in ("image", "video"):
        return False, "unsupported_media_type"

    ok, reason = license_allowed(item.get("license", ""), item.get("commercial_permission") is True)
    if not ok:
        return False, reason

    if item.get("china_origin") is not False:
        return False, "non_china_origin_not_explicitly_verified"
    if item.get("china_controlled") is not False:
        return False, "non_china_control_not_explicitly_verified"
    country = re.sub(r"\s+", " ", str(item.get("origin_country", "")).strip().lower())
    if not country:
        return False, "origin_country_missing"
    if country in CHINA_COUNTRY_NAMES:
        return False, "china_origin_prohibited"
    if not item.get("rights_holder"):
        return False, "rights_holder_missing"
    for field in ("license_url", "source_page", "url"):
        if not _https(item.get(field)):
            return False, f"{field}_must_be_https"
    return True, "metadata_gate_passed_pending_human_review"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--out", default="intake")
    parser.add_argument("--max-total-mb", type=int, default=430)
    parser.add_argument("--max-file-mb", type=int, default=100)
    args = parser.parse_args()
    if not (1 <= args.max_total_mb <= 430) or not (1 <= args.max_file_mb <= 100):
        raise SystemExit("Hard limits: max-total-mb 1..430; max-file-mb 1..100")

    manifest = json.loads(pathlib.Path(args.manifest).read_text(encoding="utf-8"))
    if manifest.get("policy") != "PUI89_COMMERCIAL_USE_ONLY":
        raise SystemExit("Manifest policy must be PUI89_COMMERCIAL_USE_ONLY")

    assets = manifest.get("assets", [])
    if not isinstance(assets, list):
        raise SystemExit("Manifest assets must be a list")

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    total_limit = args.max_total_mb * 1024 * 1024
    file_limit = args.max_file_mb * 1024 * 1024
    total = accepted = rejected = 0
    report = []

    for index, item in enumerate(assets):
        if not isinstance(item, dict):
            item = {}
        record = {
            "id": item.get("id", f"asset-{index:04d}"),
            "product": item.get("product"),
            "source_url": item.get("url"),
            "license": item.get("license"),
            "media_type": item.get("media_type"),
            "status": "rejected",
        }
        ok, reason = validate_asset(item)
        if not ok:
            record["reason"] = reason
            rejected += 1
            report.append(record)
            continue
        if total >= total_limit:
            record["reason"] = "total_size_cap_reached"
            rejected += 1
            report.append(record)
            continue

        name = pathlib.Path(
            item.get("filename") or item["url"].split("?", 1)[0].rstrip("/").split("/")[-1]
        ).name
        if not name or name in (".", ".."):
            name = f"{record['id']}.bin"
        dest = out / item["product"] / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(
            item["url"], headers={"User-Agent": "PUI89-Commercial-Media-Intake/1.0"}
        )
        digest = hashlib.sha256()
        size = 0
        try:
            with urllib.request.urlopen(req, timeout=30) as response, dest.open("wb") as target:
                content_type = response.headers.get("Content-Type", "").split(";")[0].lower()
                if not (
                    content_type.startswith("image/")
                    or content_type.startswith("video/")
                    or name.lower().endswith((
                        ".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff",
                        ".mp4", ".mov", ".avi", ".mkv"
                    ))
                ):
                    raise ValueError(f"not_image_or_video:{content_type}")
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    size += len(chunk)
                    if size > file_limit or total + size > total_limit:
                        raise ValueError("size_limit_exceeded")
                    digest.update(chunk)
                    target.write(chunk)
            total += size
            record.update(
                status="downloaded_pending_human_review",
                filename=str(dest),
                bytes=size,
                sha256=digest.hexdigest(),
                detected_content_type=content_type,
                license_url=item["license_url"],
                source_page=item["source_page"],
                rights_holder=item["rights_holder"],
                origin_country=item["origin_country"],
                china_origin=False,
                china_controlled=False,
                commercial_permission=True,
                use_restriction="COMMERCIAL_USE_ONLY_PENDING_ASSET_LEVEL_HUMAN_REVIEW",
            )
            accepted += 1
        except Exception as exc:
            if dest.exists():
                dest.unlink()
            record["reason"] = f"download_or_validation_failed:{type(exc).__name__}:{exc}"
            rejected += 1
        report.append(record)

    summary = {
        "policy": "PUI89_COMMERCIAL_USE_ONLY",
        "notice": "A metadata pass is not legal approval. Human review of exact asset, licence, provenance and commercial ML rights remains mandatory before training or product use.",
        "accepted": accepted,
        "rejected": rejected,
        "downloaded_bytes": total,
        "assets": report,
    }
    (out / "intake_report.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("policy", "accepted", "rejected", "downloaded_bytes")}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
