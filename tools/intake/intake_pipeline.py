"""Per-asset / per-subset PUI89 intake and training gate validator.

This validates evidence records and approval manifests. It does not download,
annotate, train a production model, or grant rights. Only assets explicitly
marked TRAIN-READY for the exact intended use may enter a real training job.
"""
from __future__ import annotations
import json
from pathlib import Path

VALID_STATUSES = {
    "FREE-ACCESS-ONLY", "QUARANTINE", "TEST-ONLY", "TRAIN-READY", "HOLD", "REJECT"
}
LICENSES_REQUIRING_SEPARATE_REVIEW = {"CC-BY-SA", "CC-BY-NC", "CC-BY-ND", "CUSTOM"}
PROHIBITED_COUNTRIES = {"china", "prc", "mainland china"}

def _country(value):
    return str(value or "").strip().lower()

def validate_asset(asset):
    errors = []
    required = ("asset_id", "subset_id", "source_id", "asset_type", "real_or_simulated",
                "canonical_source_url", "capture_country", "rights_holder",
                "license_id", "license_url", "access_permission", "intended_use")
    for key in required:
        if not asset.get(key):
            errors.append(f"missing:{key}")
    status = asset.get("status")
    if status not in VALID_STATUSES:
        errors.append("invalid:status")
    if _country(asset.get("capture_country")) in PROHIBITED_COUNTRIES:
        errors.append("prohibited:china_capture_origin")
    if _country(asset.get("beneficial_owner_country")) in PROHIBITED_COUNTRIES:
        errors.append("prohibited:china_beneficial_control")
    if _country(asset.get("source_origin_country")) in PROHIBITED_COUNTRIES:
        errors.append("prohibited:china_source_origin")
    if _country(asset.get("processing_country")) in PROHIBITED_COUNTRIES:
        errors.append("prohibited:china_processing")
    if asset.get("real_or_simulated") not in {
        "REAL_CAPTURE", "SIMULATED_RENDER", "SYNTHETIC_GENERATED", "UNKNOWN"
    }:
        errors.append("invalid:real_or_simulated")
    if asset.get("real_or_simulated") == "UNKNOWN":
        errors.append("hold:unknown_capture_class")
    if asset.get("asset_type") not in {
        "REAL_IMAGE", "REAL_VIDEO", "REAL_SENSOR", "REAL_MULTIMODAL",
        "ANNOTATION", "SIMULATION", "SYNTHETIC"
    }:
        errors.append("invalid:asset_type")
    if asset.get("status") == "FREE-ACCESS-ONLY" and asset.get("binary_acquired"):
        errors.append("blocked:free_access_only_cannot_be_copied")
    if asset.get("status") == "QUARANTINE":
        if asset.get("access_permission") != "verified":
            errors.append("blocked:quarantine_access_not_verified")
        if asset.get("rights_review") == "approved":
            errors.append("review:quarantine_status_conflicts_with_rights_approved")
    if asset.get("status") == "TEST-ONLY":
        if asset.get("test_permission") != "verified":
            errors.append("blocked:test_only_permission_not_verified")
        if asset.get("training_permission") == "verified":
            errors.append("review:test_only_training_permission_conflict")
        if asset.get("training_job_id"):
            errors.append("blocked:test_only_asset_cannot_train")
    if asset.get("license_id") in LICENSES_REQUIRING_SEPARATE_REVIEW:
        if asset.get("license_obligations_review") not in {"completed", "approved"}:
            errors.append("blocked:license_specific_obligations_not_reviewed")
    if asset.get("license_id") == "CC-BY-NC":
        if asset.get("separate_commercial_permission") != "verified":
            errors.append("blocked:cc_by_nc_requires_separate_commercial_permission")
    if asset.get("status") == "TRAIN-READY":
        for field in (
            "access_permission", "training_permission", "commercial_use_permission",
            "adaptation_permission", "privacy_review", "provenance_review",
            "origin_control_review", "quality_review", "file_hash_verified",
            "license_obligations_review"
        ):
            expected = "verified" if field.endswith("_permission") or field == "access_permission" else "approved"
            if asset.get(field) != expected:
                errors.append(f"blocked:train_ready_requires_{field}_{expected}")
        if asset.get("real_or_simulated") == "UNKNOWN":
            errors.append("blocked:unknown_capture_class")
        if asset.get("status") == "TRAIN-READY" and asset.get("test_permission") == "only":
            errors.append("blocked:test_only_asset_cannot_train")
        if asset.get("intended_use") not in asset.get("approved_uses", []):
            errors.append("blocked:intended_use_not_in_approved_uses")
        if not asset.get("sha256"):
            errors.append("blocked:missing_sha256")
    if asset.get("status") in {"HOLD", "REJECT", "FREE-ACCESS-ONLY", "TEST-ONLY", "QUARANTINE"}:
        if asset.get("training_job_id"):
            errors.append("blocked:non_train_ready_asset_referenced_by_training_job")
    return errors

def validate_training_manifest(manifest):
    errors = []
    if not manifest.get("dataset_version"):
        errors.append("missing:dataset_version")
    if not manifest.get("model_version"):
        errors.append("missing:model_version")
    if not manifest.get("experiment_id"):
        errors.append("missing:experiment_id")
    if not manifest.get("approved_topic"):
        errors.append("missing:approved_topic")
    if not manifest.get("split_strategy"):
        errors.append("missing:split_strategy")
    if manifest.get("leakage_controls") != "documented":
        errors.append("blocked:leakage_controls_not_documented")
    if manifest.get("founder_approval") is not True:
        errors.append("blocked:founder_approval_missing")
    if not manifest.get("assets"):
        errors.append("missing:assets")
    seen = set()
    for asset in manifest.get("assets", []):
        aid = asset.get("asset_id")
        if aid in seen:
            errors.append(f"duplicate:asset_id:{aid}")
        seen.add(aid)
        if asset.get("topic") != manifest.get("approved_topic"):
            errors.append(f"blocked:topic_mismatch:{aid}")
        if asset.get("status") != "TRAIN-READY":
            errors.append(f"blocked:not_train_ready:{aid}")
        errors.extend(f"{aid}:{e}" for e in validate_asset(asset))
    return errors

def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", help="JSON training manifest")
    args = parser.parse_args()
    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    errors = validate_training_manifest(manifest)
    print(json.dumps({"decision": "PASS" if not errors else "BLOCK",
                      "errors": errors}, indent=2))
    raise SystemExit(0 if not errors else 2)

if __name__ == "__main__":
    main()
