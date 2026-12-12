#!/usr/bin/env python3
"""Fail-closed preflight for PUI89 sample dataset intake.

This checks evidence metadata only. It does not download files or grant legal approval.
A candidate may proceed to sample acquisition only after explicit asset-level rights,
country provenance, no-China screening, and human approval are recorded.
"""
from __future__ import annotations
import argparse
import csv
import re
import sys
from pathlib import Path

REQUIRED = {
    "source_id", "dataset", "official_url", "license_name",
    "commercial_ai_training", "copy_retention_allowed", "media_origin_country",
    "rights_holder_country", "asset_level_provenance", "china_origin_screen",
    "decision", "download_authorized", "sample_scope", "human_approval_ref",
}
YES_NO = {"YES", "NO"}
RIGHTS = {"YES", "NO", "UNCLEAR", "WRITTEN_PERMISSION"}
DECISIONS = {"PASS", "CONDITIONAL", "HOLD", "REJECT"}
UNKNOWN_COUNTRY = {"", "unknown", "undisclosed", "unspecified", "multiple",
                   "various", "various countries", "not stated", "n/a", "na"}
CHINA = re.compile(r"\b(china|prc|mainland china|people'?s republic of china)\b", re.I)


def verified_country(value: str) -> bool:
    v = (value or "").strip()
    return bool(v) and v.lower() not in UNKNOWN_COUNTRY and not any(
        marker in v.lower() for marker in ("unknown", "undisclosed", "unspecified",
                                           "multiple countries", "various countries",
                                           "sequence-level", "pending", "verify", "confirm", "unverified", "not verified")
    ) and not re.search(r"\b\d+\s+(?:[a-z -]+\s+)?countries\b", v, re.I)


def row_errors(row: dict[str, str]) -> list[str]:
    errors: list[str] = []
    for field in REQUIRED:
        if not (row.get(field) or "").strip():
            errors.append(f"{field} is blank")
    decision = (row.get("decision") or "").strip().upper()
    if decision not in DECISIONS:
        errors.append(f"invalid decision {decision!r}")
    for field in ("commercial_ai_training", "copy_retention_allowed"):
        value = (row.get(field) or "").strip().upper()
        if value not in RIGHTS:
            errors.append(f"invalid {field}={value!r}")
    download = (row.get("download_authorized") or "").strip().upper()
    if download not in YES_NO:
        errors.append("download_authorized must be YES or NO")
    if download == "YES":
        if decision != "PASS":
            errors.append("download YES requires decision PASS")
        for field in ("commercial_ai_training", "copy_retention_allowed"):
            if (row.get(field) or "").strip().upper() not in {"YES", "WRITTEN_PERMISSION"}:
                errors.append(f"download YES requires {field}=YES or WRITTEN_PERMISSION")
        for field in ("media_origin_country", "rights_holder_country"):
            country = (row.get(field) or "").strip()
            if not verified_country(country):
                errors.append(f"download YES requires verified {field}")
            if CHINA.search(country):
                errors.append(f"{field} is China-linked; PUI89 excludes China-origin/controlled sources")
        if (row.get("asset_level_provenance") or "").strip().upper() != "VERIFIED":
            errors.append("download YES requires asset_level_provenance=VERIFIED")
        if (row.get("china_origin_screen") or "").strip().upper() != "PASS":
            errors.append("download YES requires china_origin_screen=PASS")
        if not (row.get("human_approval_ref") or "").strip():
            errors.append("download YES requires a human_approval_ref")
        if not (row.get("sample_scope") or "").strip():
            errors.append("download YES requires a bounded sample_scope")
    if decision in {"HOLD", "CONDITIONAL", "REJECT"} and download == "YES":
        errors.append(f"{decision} candidates cannot authorize download")
    if decision == "REJECT" and download != "NO":
        errors.append("REJECT candidates must have download_authorized=NO")
    return errors


def validate(path: Path) -> tuple[int, list[str]]:
    if not path.is_file():
        return 2, [f"manifest not found: {path}"]
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            missing = sorted(REQUIRED - set(reader.fieldnames or []))
            if missing:
                return 2, ["missing columns: " + ", ".join(missing)]
            rows = list(reader)
    except (OSError, UnicodeError, csv.Error) as exc:
        return 2, [f"cannot read manifest: {exc}"]
    if not rows:
        return 2, ["manifest contains no candidate records"]
    errors: list[str] = []
    seen: set[str] = set()
    authorized = 0
    for line, row in enumerate(rows, start=2):
        sid = (row.get("source_id") or "").strip()
        prefix = f"row {line} [{sid or 'NO-ID'}]"
        if not sid or sid in seen:
            errors.append(prefix + ": source_id blank or duplicated")
        seen.add(sid)
        url = (row.get("official_url") or "").strip()
        license_url = (row.get("license_url") or "").strip()
        if not url.startswith("https://"):
            errors.append(prefix + ": official_url must be HTTPS")
        if license_url and not license_url.startswith("https://"):
            errors.append(prefix + ": license_url must be HTTPS when supplied")
        row_issue = row_errors(row)
        errors.extend(prefix + ": " + issue for issue in row_issue)
        if (row.get("download_authorized") or "").strip().upper() == "YES" and not row_issue:
            authorized += 1
    return (1 if errors else 0), [
        f"Candidates checked: {len(rows)}",
        f"Sample-acquisition authorized: {authorized}",
        *[("ERROR: " + e) for e in errors],
        ("RESULT: FAIL — do not acquire samples." if errors else
         "RESULT: STRUCTURE PASS — only rows with download_authorized=YES passed the explicit evidence gate."),
        "NOTE: this tool does not download, grant rights, or authorize model training.",
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    code, messages = validate(args.manifest)
    print("\n".join(messages))
    return code


if __name__ == "__main__":
    sys.exit(main())
