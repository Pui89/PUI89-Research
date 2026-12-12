#!/usr/bin/env python3
"""Fail-closed manifest gate before any PUI89 training backend is called.

Founder policy (2026-12-13): China-origin real images/videos may be considered
asset-by-asset. China-based control, beneficial ownership, or processing remains
prohibited. Origin is deliberately NOT treated as control.
"""
import argparse, json, re, sys
from pathlib import Path

REQUIRED = (
    "rights_reviewed", "commercial_ml_cleared", "asset_provenance_reviewed",
    "privacy_reviewed", "training_approved", "founder_approval",
    "annotation_approved", "split_approved", "origin_control_passed",
    "zero_cost_compute_approved",
)
PROHIBITED = {"china", "cn", "prc", "mainland china", "people's republic of china"}

def _country(value):
    return str(value or "").strip().lower().replace(".", "")

def validate_training_manifest_data(data, allow_synthetic=False):
    if not isinstance(data, dict):
        return ["manifest_not_object"]
    if allow_synthetic and data.get("synthetic_only") is True:
        if data.get("synthetic_data_only_approval") is not True:
            return ["synthetic_data_only_approval_required"]
        if data.get("files", []) != []:
            return ["synthetic_manifest_must_not_contain_real_assets"]
        return []
    missing = [key for key in REQUIRED if data.get(key) is not True]
    files = data.get("files")
    if not isinstance(files, list) or not files:
        missing.append("nonempty_file_inventory")
    else:
        for i, item in enumerate(files):
            if not isinstance(item, dict):
                missing.append(f"file_{i}_not_object")
                continue
            if item.get("status") != "TRAIN-READY":
                missing.append(f"file_{i}_not_train_ready")
            if not re.fullmatch(r"[0-9a-fA-F]{64}", str(item.get("sha256", ""))):
                missing.append(f"file_{i}_sha256_invalid")
            # Capture/source country may be China under the Founder-approved
            # real-media exception. Only control/ownership/processing are barred.
            for key in ("control_country", "beneficial_owner_country", "processing_country"):
                if _country(item.get(key)) in PROHIBITED:
                    missing.append(f"file_{i}_prohibited_{key}")
            if item.get("commercial_use_permission") != "verified" or item.get("training_permission") != "verified":
                missing.append(f"file_{i}_commercial_training_rights_unverified")
            if item.get("privacy_review_status") != "passed":
                missing.append(f"file_{i}_privacy_review_not_passed")
            if item.get("provenance_review_status") != "verified":
                missing.append(f"file_{i}_provenance_not_verified")
    return sorted(set(missing))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--allow-synthetic", action="store_true")
    args = parser.parse_args()
    if not args.manifest.is_file():
        print("BLOCKED: intake manifest not found", file=sys.stderr)
        return 2
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"BLOCKED: invalid manifest: {exc}", file=sys.stderr)
        return 2
    missing = validate_training_manifest_data(data, allow_synthetic=args.allow_synthetic)
    if missing:
        print("BLOCKED: training prerequisites are not cleared: " + ", ".join(missing), file=sys.stderr)
        return 3
    print("PASS: manifest flags and file-level checks satisfy the gate; human/legal evidence still requires independent review.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
