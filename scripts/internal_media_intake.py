#!/usr/bin/env python3
"""Bounded, license-gated media intake for PUI89 internal research.

Downloads only explicitly listed assets. It does not crawl arbitrary sites.
No commercial/product use is permitted for this internal-only collection.
"""
from __future__ import annotations
import argparse, hashlib, json, pathlib, re, sys, urllib.request

ALLOWED_PRODUCTS = {
    "coconut_harvest_ai", "sentinel", "ai_home", "ai_nomad",
    "global_suv", "step_through_scooter"
}
# Research-only policy accepts non-commercial and attribution/share-alike
# licenses for internal experiments, but blocks unknown, all-rights-reserved,
# and NoDerivatives terms pending manual review.
ALLOWED_LICENSE_MARKERS = (
    "cc0", "cc-by", "cc-by-sa", "cc-by-nc", "cc-by-nc-sa",
    "public domain", "public-domain", "research-only", "non-commercial",
    "noncommercial", "academic research"
)
BLOCKED_LICENSE_MARKERS = ("cc-by-nd", "cc-by-nc-nd", "all rights reserved", "unknown", "proprietary")

def license_allowed(value: str, research_permission: bool) -> tuple[bool, str]:
    text = re.sub(r"\\s+", "-", (value or "").strip().lower().replace("_", "-"))
    if not research_permission:
        return False, "research_permission_not_explicit"
    if not text:
        return False, "missing_license"
    if any(marker in text for marker in BLOCKED_LICENSE_MARKERS):
        return False, "restricted_or_no_derivatives_license"
    if any(marker in text for marker in ALLOWED_LICENSE_MARKERS):
        return True, "internal_research_only"
    return False, "unrecognized_license"

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--out", default="intake")
    parser.add_argument("--max-total-mb", type=int, default=430)
    parser.add_argument("--max-file-mb", type=int, default=100)
    args = parser.parse_args()
    if not (1 <= args.max_total_mb <= 430) or not (1 <= args.max_file_mb <= 100):\n        raise SystemExit("Hard limits: max-total-mb 1..430; max-file-mb 1..100")\n    manifest = json.loads(pathlib.Path(args.manifest).read_text(encoding="utf-8"))
    if manifest.get("policy") != "INTERNAL_RESEARCH_ONLY":
        raise SystemExit("Manifest policy must be INTERNAL_RESEARCH_ONLY")
    assets = manifest.get("assets", [])
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    total_limit = args.max_total_mb * 1024 * 1024
    file_limit = args.max_file_mb * 1024 * 1024
    total = accepted = rejected = 0
    report = []
    for index, item in enumerate(assets):
        record = {"id": item.get("id", f"asset-{index:04d}"), "product": item.get("product"),
                  "source_url": item.get("url"), "license": item.get("license"),
                  "media_type": item.get("media_type"), "status": "rejected"}
        product = item.get("product")
        ok, reason = license_allowed(item.get("license", ""), item.get("research_permission") is True)
        if product not in ALLOWED_PRODUCTS:
            reason = "unknown_product"
            ok = False
        if item.get("media_type") not in ("image", "video"):
            reason = "unsupported_media_type"
            ok = False
        if not item.get("license_url") or not item.get("source_page"):
            reason = "missing_license_or_source_evidence"
            ok = False
        if not item.get("url", "").startswith("https://"):
            reason = "https_required"
            ok = False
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
        name = pathlib.Path(item.get("filename") or item["url"].split("?",1)[0].rstrip("/").split("/")[-1]).name
        if not name or name in (".", ".."):
            name = f"{record['id']}.bin"
        dest = out / product / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(item["url"], headers={"User-Agent":"PUI89-Internal-Research-Intake/1.0"})
        digest = hashlib.sha256()
        size = 0
        try:
            with urllib.request.urlopen(req, timeout=30) as response, dest.open("wb") as target:
                content_type = response.headers.get("Content-Type", "").split(";")[0].lower()
                if not (content_type.startswith("image/") or content_type.startswith("video/") or
                        name.lower().endswith((".jpg",".jpeg",".png",".webp",".bmp",".tif",".tiff",".mp4",".mov",".avi",".mkv"))):
                    raise ValueError(f"not_image_or_video:{content_type}")
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk: break
                    size += len(chunk)
                    if size > file_limit or total + size > total_limit:
                        raise ValueError("size_limit_exceeded")
                    digest.update(chunk)
                    target.write(chunk)
            total += size
            record.update(status="downloaded_internal_only", filename=str(dest), bytes=size,
                          sha256=digest.hexdigest(), detected_content_type=content_type,
                          license_url=item["license_url"], source_page=item["source_page"],
                          use_restriction="INTERNAL_RESEARCH_ONLY_NOT_FOR_COMMERCIAL_PRODUCTS")
            accepted += 1
        except Exception as exc:
            if dest.exists(): dest.unlink()
            record["reason"] = f"download_or_validation_failed:{type(exc).__name__}:{exc}"
            rejected += 1
        report.append(record)
    summary = {"policy":"INTERNAL_RESEARCH_ONLY", "accepted":accepted, "rejected":rejected,
               "downloaded_bytes":total, "assets":report}
    (out / "intake_report.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps({k:summary[k] for k in ("policy","accepted","rejected","downloaded_bytes")}, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
