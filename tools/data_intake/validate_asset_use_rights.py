#!/usr/bin/env python3
"""Per-file, per-subset, per-purpose PUI89 rights gate. One JSONL row per asset/subset/use."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path
from urllib.parse import urlsplit

USES = {"access", "download", "quarantine", "annotate", "test", "train", "publish", "redistribute"}
STATUSES = {"FREE-ACCESS-ONLY", "DOWNLOAD-READY", "QUARANTINE", "ANNOTATE-READY", "TEST-ONLY", "TRAIN-READY", "HOLD", "REJECT"}
PASS = {"PASS", "APPROVED", "VERIFIED", "TRUE"}
BLOCKED = {"china", "prc", "people's republic of china", "mainland china"}
UNKNOWN_ORIGIN = {"", "unknown", "undisclosed", "unspecified", "multiple", "various", "various countries", "not stated", "n/a", "na"}

def norm(value):
    return str(value).strip().upper()

def classify_license(value):
    """Classify licence families separately; do not collapse NC, SA, ND or custom."""
    compact = re.sub(r"[\s_-]+", "", str(value).upper())
    if "CUSTOM" in compact:
        return "CUSTOM"
    if "CC0" in compact or "PUBLICDOMAIN" in compact:
        return "CC0"
    if "CCBYNCSA" in compact:
        return "CC-BY-NC-SA"
    if "CCBYNC" in compact:
        return "CC-BY-NC"
    if "CCBYSA" in compact:
        return "CC-BY-SA"
    if "CCBYND" in compact:
        return "CC-BY-ND"
    if "CCBY" in compact:
        return "CC-BY"
    return "OTHER"

def valid_url(value):
    try:
        parsed = urlsplit(str(value))
        return parsed.scheme in {"http", "https"} and bool(parsed.netloc)
    except ValueError:
        return False

def is_china_location(value):
    """Block China-linked locations while allowing explicit negative statements."""
    text = str(value).strip().lower()
    negative = re.search(
        r"\b(outside|not\s+(?:in|based\s+in|processed\s+in|from)|no|exclude|excluding)\s+(?:of\s+)?"
        r"(china|prc|mainland\s+china|people'?s\s+republic\s+of\s+china)\b", text
    )
    if negative:
        return False
    return bool(re.search(r"\b(china|prc|mainland\s+china|people'?s\s+republic\s+of\s+china)\b", text))

def origin_is_unknown(value):
    text = re.sub(r"[\s_-]+", " ", str(value).strip().lower())
    return text in UNKNOWN_ORIGIN or any(token in text for token in ("unknown", "undisclosed", "unspecified", "various countries", "multiple countries", "not stated"))

def validate_record(record, line_no):
    errors = []
    if not isinstance(record, dict):
        return [f"line {line_no}: record must be an object"]
    required = (
        "asset_id", "subset_id", "use_type", "status", "source_url", "rights_holder",
        "license_name", "rights_evidence_url", "access_lawful", "file_level_scope",
        "media_origin_country", "technology_dependency_origin", "processing_country",
        "commercial_use", "ai_training_permission", "evaluation_permission",
        "derivative_permission", "download_permission", "reviewer", "reviewed_at_utc",
    )
    for field in required:
        if field not in record or record[field] is None or record[field] == "":
            errors.append(f"line {line_no}: missing {field}")
    if errors:
        return errors

    use = str(record["use_type"]).lower()
    status = norm(record["status"])
    if use not in USES:
        errors.append(f"line {line_no}: invalid use_type")
    if status not in STATUSES:
        errors.append(f"line {line_no}: invalid status")
    if not valid_url(record["source_url"]) or not valid_url(record["rights_evidence_url"]):
        errors.append(f"line {line_no}: source and rights evidence URLs must be HTTP(S)")

    # PUI89 excludes China-origin and China-controlled media, technology and processing.
    if is_china_location(record["media_origin_country"]):
        errors.append(f"line {line_no}: China-origin media prohibited")
    if is_china_location(record["technology_dependency_origin"]):
        errors.append(f"line {line_no}: China-origin technology dependency prohibited")
    if is_china_location(record["processing_country"]):
        errors.append(f"line {line_no}: China-based processing prohibited")

    # Reuse cannot pass on unknown origin/control. Require an attributable beneficial-owner country.
    if status in {"QUARANTINE", "ANNOTATE-READY", "TEST-ONLY", "TRAIN-READY"}:
        for field in ("media_origin_country", "technology_dependency_origin", "processing_country", "beneficial_owner_country"):
            if field not in record or origin_is_unknown(record.get(field)):
                errors.append(f"line {line_no}: {field} must identify a verified non-China country before reuse")
            elif is_china_location(record.get(field)):
                errors.append(f"line {line_no}: China-linked {field} prohibited")

    license_family = classify_license(record["license_name"])
    if "NC" in license_family and record["commercial_use"] is True and use in {"train", "annotate", "test", "publish", "redistribute"} and status != "REJECT":
        errors.append(f"line {line_no}: CC BY-NC family cannot clear PUI89 commercial reuse")
    if "SA" in license_family and use in {"annotate", "test", "train", "publish", "redistribute"} and norm(record.get("license_review", "")) not in PASS and status not in {"HOLD", "REJECT"}:
        errors.append(f"line {line_no}: CC BY-SA family requires separate exact-use ShareAlike review")
    if "ND" in license_family and use in {"annotate", "train", "publish", "redistribute"} and norm(record.get("license_review", "")) not in PASS and status not in {"HOLD", "REJECT"}:
        errors.append(f"line {line_no}: CC BY-ND family requires separate exact-use no-derivatives review")
    if license_family == "CUSTOM" and use in {"download", "annotate", "test", "train", "publish", "redistribute"} and norm(record.get("license_review", "")) not in PASS and status not in {"HOLD", "REJECT"}:
        errors.append(f"line {line_no}: custom licence requires separate rights-holder and exact-use review")

    if status in {"QUARANTINE", "ANNOTATE-READY", "TEST-ONLY", "TRAIN-READY"}:
        if not re.fullmatch(r"[0-9a-fA-F]{64}", str(record.get("file_sha256", ""))):
            errors.append(f"line {line_no}: acquired asset needs SHA-256")

    if status in {"ANNOTATE-READY", "TEST-ONLY", "TRAIN-READY"}:
        if norm(record.get("provenance_review", "")) not in PASS:
            errors.append(f"line {line_no}: provenance review not passed")
        if norm(record.get("privacy_review", "")) not in PASS:
            errors.append(f"line {line_no}: privacy review not passed")

    if status == "FREE-ACCESS-ONLY":
        if use != "access" or record["access_lawful"] is not True:
            errors.append(f"line {line_no}: FREE-ACCESS-ONLY is access-only, not reuse")
    elif status == "DOWNLOAD-READY":
        if use != "download" or record["access_lawful"] is not True or record["download_permission"] is not True:
            errors.append(f"line {line_no}: DOWNLOAD-READY requires lawful access and exact download permission")
    elif status == "QUARANTINE":
        if use != "quarantine" or record["access_lawful"] is not True or record["download_permission"] is not True:
            errors.append(f"line {line_no}: QUARANTINE requires lawful acquisition and download permission")
    elif status == "ANNOTATE-READY":
        if use != "annotate" or record["access_lawful"] is not True or record["derivative_permission"] is not True:
            errors.append(f"line {line_no}: ANNOTATE-READY requires exact derivative/annotation permission")
        if norm(record.get("rights_review", "")) not in PASS:
            errors.append(f"line {line_no}: annotation rights review must PASS")
    elif status == "TEST-ONLY":
        if use != "test" or record["evaluation_permission"] is not True or record["ai_training_permission"] is True or record["commercial_use"] is not True:
            errors.append(f"line {line_no}: TEST-ONLY requires commercial evaluation permission and forbids training")
        if norm(record.get("rights_review", "")) not in PASS:
            errors.append(f"line {line_no}: evaluation rights review must PASS")
    elif status == "TRAIN-READY":
        if use != "train":
            errors.append(f"line {line_no}: TRAIN-READY must be scoped to train use")
        for field in ("access_lawful", "download_permission", "commercial_use", "ai_training_permission", "derivative_permission"):
            if record[field] is not True:
                errors.append(f"line {line_no}: TRAIN-READY requires {field}=true")
        for field in ("rights_review", "provenance_review", "privacy_review", "technology_exclusion_review"):
            if norm(record.get(field, "")) not in PASS:
                errors.append(f"line {line_no}: TRAIN-READY requires {field}=PASS")
        if not str(record["reviewer"]).strip():
            errors.append(f"line {line_no}: reviewer required")
    elif status in {"HOLD", "REJECT"}:
        if not str(record.get("blocker", "")).strip():
            errors.append(f"line {line_no}: HOLD/REJECT requires blocker")
    return errors

def validate_manifest(path: Path):
    errors, count, seen = [], 0, set()
    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        count += 1
        try:
            record = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_no}: invalid JSON: {exc}")
            continue
        errors.extend(validate_record(record, line_no))
        if isinstance(record, dict):
            key = (record.get("asset_id"), record.get("subset_id"), record.get("use_type"))
            if key in seen:
                errors.append(f"line {line_no}: duplicate asset/subset/use record {key}")
            seen.add(key)
    if count == 0:
        errors.append("manifest has no records")
    return {"records_checked": count, "error_count": len(errors), "errors": errors,
            "training_authorized": False,
            "notice": "Declared-evidence validation only; it never grants legal or training approval."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if not args.manifest.is_file():
        print("BLOCKED: manifest not found", file=sys.stderr)
        return 2
    report = validate_manifest(args.manifest)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if report["error_count"] == 0 else 1

if __name__ == "__main__":
    raise SystemExit(main())
