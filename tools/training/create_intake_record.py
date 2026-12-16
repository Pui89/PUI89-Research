#!/usr/bin/env python3
"""Create a HOLD-by-default PUI89 intake manifest record for a local asset.

This tool reads the selected file only to compute SHA-256. It does not upload,
copy, train on, or grant rights to the file.
"""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit

PRODUCTS = {
    "coconut-harvest-ai", "sentinel", "ai-home", "ai-nomad",
    "global-suv", "step-through-scooter",
}
TOPIC_PRODUCTS = {"C01":"coconut-harvest-ai","C02":"coconut-harvest-ai","S01":"sentinel","S02":"sentinel","H01":"ai-home","H02":"ai-home","N01":"ai-nomad","N02":"ai-nomad","V01":"global-suv","V02":"global-suv","M01":"step-through-scooter","M02":"step-through-scooter"}
CANONICAL_TOPIC_IDS = set(TOPIC_PRODUCTS)

def is_http_url(value):
    try:
        parsed = urlsplit(value)
        return parsed.scheme in {"http", "https"} and bool(parsed.netloc)
    except ValueError:
        return False

def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("asset", type=Path, help="Existing local file; never uploaded or copied")
    parser.add_argument("--sample-id", required=True)
    parser.add_argument("--product-id", required=True, choices=sorted(PRODUCTS))
    parser.add_argument("--topic-id", "--workstream-id", dest="topic_id", required=True, choices=sorted(CANONICAL_TOPIC_IDS), help="Canonical research topic ID (e.g. C01); --workstream-id is a deprecated alias")
    parser.add_argument("--source-url", required=True)
    parser.add_argument("--source-owner", required=True)
    parser.add_argument("--licence-name", required=True)
    parser.add_argument("--rights-evidence-url", required=True)
    parser.add_argument("--origin-country", required=True)
    parser.add_argument("--beneficial-owner-country", required=True)
    parser.add_argument("--processing-country", required=True)
    parser.add_argument("--group-id", required=True)
    parser.add_argument("--output", type=Path, required=True, help="JSONL output path")
    args = parser.parse_args()

    if not args.asset.is_file():
        parser.error("asset must be an existing regular file")
    for label, value in (("source-url", args.source_url), ("rights-evidence-url", args.rights_evidence_url)):
        if not is_http_url(value):
            parser.error(f"--{label} must be a valid HTTP(S) URL")
    if args.product_id != TOPIC_PRODUCTS[args.topic_id]:
        parser.error(f"topic {args.topic_id} belongs to product {TOPIC_PRODUCTS[args.topic_id]}, not {args.product_id}")
    if args.output.exists():
        parser.error("output already exists; refusing to overwrite")

    record = {
        "sample_id": args.sample_id,
        "source_url": args.source_url,
        "source_owner": args.source_owner,
        "licence_name": args.licence_name,
        "commercial_training": False,
        "commercial_deployment": False,
        "rights_evidence_url": args.rights_evidence_url,
        "rights_review": "hold",
        "origin_country": args.origin_country,
        "beneficial_owner_country": args.beneficial_owner_country,
        "processing_country": args.processing_country,
        "china_control_review": "hold",
        "provenance_review": "hold",
        "group_id": args.group_id,
        "split": "train",
        "label_status": "hold",
        "privacy_review": "hold",
        "product_id": args.product_id,
        "topic_id": args.topic_id,
        "workstream_id": args.topic_id,
        "asset_sha256": sha256_file(args.asset)
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"Created HOLD record: {args.output}")
    print(f"SHA-256: {record['asset_sha256']}")
    print("Not approved for training. Rights, provenance, privacy and control reviews remain HOLD.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
