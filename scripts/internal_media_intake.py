#!/usr/bin/env python3
"""Fail-closed PUI89 media intake.

Default mode is metadata-only. Network downloads are impossible unless both
--download-approved is supplied and the exact asset has a documented PUI89
human review approval. No automated metadata check can establish legal rights.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from datetime import datetime

ALLOWED_PRODUCTS = {
    "coconut_harvest_ai", "sentinel", "ai_home", "ai_nomad",
    "global_suv", "step_through_scooter"
}
# Conservative allow-list; ShareAlike and unclear terms stay on hold.
LICENSE_ALIASES = {
    "cc0-1.0": "cc0-1.0",
    "cc0-1-0": "cc0-1.0",
    "cc-by-4.0": "cc-by-4.0",
    "public-domain": "public-domain",
    "public domain": "public-domain",
    "pd": "public-domain",
}
CHINA_COUNTRY_NAMES = {
    "china", "cn", "chn", "prc", "p.r.c.", "people's republic of china",
    "people’s republic of china", "mainland china", "china mainland",
    "hong kong", "hong kong sar", "macau", "macau sar", "macao"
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
    if normalized not in {"cc0-1.0", "cc-by-4.0", "public-domain"}:
        return False, "license_not_on_pui89_allowlist_or_requires_review"
    return True, "metadata_candidate_only"


def _https(value: object) -> bool:
    return isinstance(value, str) and value.startswith("https://")


def validate_asset(item: dict) -> tuple[bool, str]:
    """Validate declarations only; this does not establish legal approval."""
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
    return True, "metadata_gate_passed_not_legal_approval"


def human_review_is_approved(item: dict) -> bool:
    """Downloads remain disabled until approval can be independently authenticated.

    Reviewer names and HTTPS evidence URLs in an editable manifest are
    assertions, not authenticated identity or proof of approval.
    """
    return False


def download_authorized(item: dict, explicit_flag: bool) -> bool:
    """Fail closed: no manifest field can authorize network retrieval."""
    return False


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--out", default="intake")
    parser.add_argument("--max-total-mb", type=int, default=430)
    parser.add_argument("--max-file-mb", type=int, default=100)
    parser.add_argument(
        "--download-approved", action="store_true",
        help="Explicitly enable downloads for assets with a documented PUI89 human approval."
    )
    args = parser.parse_args()
    if not (1 <= args.max_total_mb <= 430) or not (1 <= args.max_file_mb <= 100):
        raise SystemExit("Hard limits: max-total-mb 1..430; max-file-mb 1..100")
    if args.download_approved:
        raise SystemExit(
            "Downloads are disabled: manifest-supplied reviewer/evidence fields "
            "are not authenticated. Use metadata-only mode."
        )

    manifest = json.loads(pathlib.Path(args.manifest).read_text(encoding="utf-8"))
    if manifest.get("policy") != "PUI89_COMMERCIAL_USE_ONLY":
        raise SystemExit("Manifest policy must be PUI89_COMMERCIAL_USE_ONLY")
    assets = manifest.get("assets", [])
    if not isinstance(assets, list):
        raise SystemExit("Manifest assets must be a list")

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    downloaded = rejected = pending = 0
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
        else:
            record["status"] = "metadata_valid_not_downloaded"
            record["reason"] = "network_download_disabled_pending_authenticated_pui89_approval"
            pending += 1
        report.append(record)

    summary = {
        "policy": "PUI89_COMMERCIAL_USE_ONLY",
        "mode": "metadata_only_network_download_hard_disabled",
        "notice": "Metadata validation is not legal approval. Network downloads are hard-disabled because manifest-supplied reviewer/evidence fields are not authenticated. No asset is eligible for training or product use without a separately implemented and verified approval process plus final file-level rights verification.",
        "downloaded": downloaded,
        "pending": pending,
        "rejected": rejected,
        "downloaded_bytes": total,
        "assets": report,
    }
    (out / "intake_report.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("policy", "mode", "downloaded", "pending", "rejected", "downloaded_bytes")}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
