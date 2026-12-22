#!/usr/bin/env python3
"""Offline, fail-closed PUI89 exact-file intake gate. Does not download, grant rights, or start training."""
from __future__ import annotations
import argparse, hashlib, json, re, sys
from pathlib import Path
from typing import Any

HEX64 = re.compile(r"^[0-9a-f]{64}$")
BLOCKED = ("china", "prc", "people's republic of china", "中国")

def norm(value: Any) -> str:
    return str(value or "").strip().casefold()

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def validate_file(item: dict[str, Any], use: str) -> list[str]:
    errors: list[str] = []
    fid = str(item.get("file_id") or "<missing-file_id>")
    pfx = fid + ": "
    if not item.get("local_path"):
        return [pfx + "local_path required; file not downloaded/verified"]
    path = Path(str(item["local_path"]))
    if not path.is_file():
        return [pfx + f"local file does not exist: {path}"]
    actual = sha256_file(path)
    declared = norm(item.get("sha256"))
    if not HEX64.fullmatch(declared):
        errors.append(pfx + "sha256 must be 64 lowercase hex characters")
    elif declared != actual:
        errors.append(pfx + f"SHA-256 mismatch; actual={actual}")
    for field in ("source_url","publisher_or_rightsholder","exact_file_or_subset",
                  "license_name","license_url","privacy_legal_basis","provenance_record",
                  "capture_country","hardware_origin","cloud_compute_origin","storage_origin",
                  "ai_model_origin"):
        if not str(item.get(field) or "").strip():
            errors.append(pfx + field + " is required")
    for field in ("hardware_origin","cloud_compute_origin","storage_origin","ai_model_origin"):
        origin = norm(item.get(field))
        if any(token in origin for token in BLOCKED):
            errors.append(pfx + "prohibited China-origin/controlled technology in " + field)
        if origin in ("unknown","unclear","unverified","pending"):
            errors.append(pfx + field + " unresolved; HOLD")
    use_right = "commercial_test_use_allowed" if use == "test" else "commercial_ai_training_allowed"
    if item.get(use_right) is not True:
        errors.append(pfx + use_right + "=true is required")
    for field in ("exact_file_scope_confirmed","privacy_review_passed",
                  "provenance_verified","malware_scan_passed","archive_integrity_passed"):
        if item.get(field) is not True:
            errors.append(pfx + field + "=true is required")
    if item.get("human_annotated_ground_truth") is True:
        errors.append(pfx + "human-annotated ground truth is prohibited")
    if item.get("pseudo_labels_as_ground_truth") is True:
        errors.append(pfx + "pseudo-labels/model predictions cannot be ground truth")
    evidence = norm(item.get("reference_evidence"))
    if use == "train" and item.get("claims_supervised_ground_truth") is True and evidence in (
        "", "none", "unknown", "model_prediction", "pseudo_label", "manual_annotation"):
        errors.append(pfx + "no independent reference; affected target must be UNKNOWN")
    approval = "test_use_approval_ref" if use == "test" else "train_use_approval_ref"
    if not str(item.get(approval) or "").strip():
        errors.append(pfx + approval + " required; test/train approval is separate")
    return errors

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("manifest", type=Path)
    ap.add_argument("--use", choices=("test","train"), required=True)
    args = ap.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
    except Exception as exc:
        print("FAIL: cannot read manifest: " + str(exc), file=sys.stderr)
        return 2
    files = data.get("files") if isinstance(data, dict) else None
    if not isinstance(files, list) or not files:
        print("FAIL: manifest requires a non-empty files array", file=sys.stderr)
        return 2
    errors = []
    for item in files:
        if not isinstance(item, dict):
            errors.append("each files entry must be an object")
        else:
            errors.extend(validate_file(item, args.use))
    if errors:
        print(f"HOLD: {len(errors)} gate failure(s); no approval or execution implied.")
        for error in errors:
            print("- " + error)
        return 1
    print(f"PREFLIGHT_PASSED ({args.use}) for {len(files)} exact file(s).")
    print("Technical preflight only; Founder authorization and downstream gates remain mandatory.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
