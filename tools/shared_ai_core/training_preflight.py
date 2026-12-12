#!/usr/bin/env python3
"""Fail-closed per-asset D2-D7 training preflight for Shared AI Core.

A manifest claim is not sufficient: this tool re-hashes the actual quarantined file,
checks detailed D2-D6 evidence, verifies the exact Founder D7 record, and requires
an approved model candidate, weights, adapter and trainer. It never launches training.
"""
import argparse
import json
import sys
from pathlib import Path

from tools.shared_ai_core.asset_intake import validate_training_asset

D7_APPROVAL_ID = "D7-FOUNDER-2026-12-13-ALL-72"
APPROVED_SPLITS = {"TRAIN", "VALIDATION", "TEST", "EXTERNAL_TEST"}
REQUIRED = (
    "asset_id", "sha256", "local_quarantine_path", "media_kind", "source_url",
    "source_title", "origin_country", "controller", "license_id",
    "rights_evidence_ref", "privacy_evidence_ref", "provenance_evidence_ref",
    "annotation_version", "annotator_qa_ref", "split", "reviewer", "decision",
    "technology_dependency_inventory_ref", "technology_controller_country",
    "technology_dependency_origin_countries", "technology_dependency_control_countries",
    "technology_dependency_review", "d2_commercial_training_rights",
    "d3_privacy_consent", "d4_integrity_provenance",
    "d5_annotation_ground_truth_qa", "d6_leakage_resistant_split",
)

def _d7_check(approval, workstream):
    if not isinstance(approval, dict):
        return False, "D7 approval record is missing"
    if approval.get("approval_id") != D7_APPROVAL_ID:
        return False, "D7 approval_id does not match the approved Founder record"
    if approval.get("approver_role") != "PUI89 Founder" or not approval.get("approved_at_utc"):
        return False, "D7 approver identity or timestamp is incomplete"
    if not isinstance(approval.get("scope"), dict) or approval["scope"].get("products") != 6 or approval["scope"].get("topics") != 12:
        return False, "D7 scope does not cover the 6-product by 12-topic portfolio"
    entry = next((x for x in approval.get("workstreams", [])
                  if isinstance(x, dict) and x.get("workstream_id") == workstream), None)
    if not entry or entry.get("approval") != "D7_APPROVED_CONDITIONAL_ON_D2_D6_AND_MODEL_READINESS":
        return False, "workstream is not explicitly listed in the conditional D7 approval"
    return True, "exact Founder D7 approval verified (conditional on all other gates)"

def check(manifest, workstream, registry, quarantine_root=None, d7_approval=None):
    errors = []
    if not isinstance(manifest, dict) or not isinstance(manifest.get("assets"), list):
        return ["manifest must contain an assets list"]
    if not isinstance(registry, dict) or not isinstance(registry.get("workstreams"), list):
        return ["model registry must contain a workstreams list"]
    if not quarantine_root:
        errors.append("quarantine_root is required to verify actual local file bytes")
    d7_ok, d7_reason = _d7_check(d7_approval, workstream)
    if not d7_ok:
        errors.append(d7_reason)

    model = next((x for x in registry["workstreams"]
                  if x.get("workstream_id") == workstream), None)
    if model is None:
        errors.append("workstream is absent from model registry")
    else:
        for field in ("trainer_status", "model_adapter_status", "weights_status", "model_candidate_status"):
            expected = "APPROVED" if field in ("weights_status", "model_candidate_status") else "REGISTERED"
            if model.get(field) != expected:
                errors.append(f"{field} must be {expected} for training")

    assets = manifest.get("assets", [])
    if not assets:
        errors.append("asset inventory is empty")
    for i, asset in enumerate(assets):
        if not isinstance(asset, dict):
            errors.append(f"assets[{i}] must be an object")
            continue
        for key in REQUIRED:
            if asset.get(key) in (None, "", False, []):
                errors.append(f"assets[{i}] missing/false {key}")
        if asset.get("decision") != "PASS":
            errors.append(f"assets[{i}] decision must be PASS")
        if asset.get("split") not in APPROVED_SPLITS:
            errors.append(f"assets[{i}] split is not approved")
        if workstream not in asset.get("workstreams", []):
            errors.append(f"assets[{i}] is not explicitly assigned to {workstream}")
        if quarantine_root:
            gate = validate_training_asset(asset, quarantine_root)
            if gate.get("status") != "PASS":
                for issue in gate.get("errors", []):
                    errors.append(f"assets[{i}] D2-D6/file gate: {issue}")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--registry", required=True, type=Path)
    parser.add_argument("--workstream", required=True)
    parser.add_argument("--quarantine-root", required=True, type=Path)
    parser.add_argument("--d7-approval", required=True, type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        registry = json.loads(args.registry.read_text(encoding="utf-8"))
        approval = json.loads(args.d7_approval.read_text(encoding="utf-8"))
        errors = check(manifest, args.workstream, registry, args.quarantine_root, approval)
    except (OSError, json.JSONDecodeError) as exc:
        errors = [f"cannot read input: {exc}"]
    report = {
        "workstream_id": args.workstream,
        "status": "READY_FOR_FOUNDER_RUN_APPROVAL" if not errors else "BLOCKED",
        "training_started": False,
        "errors": errors,
        "notice": "Preflight only. No model is trained. A READY result is not a training command."
    }
    rendered = json.dumps(report, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x", encoding="utf-8") as stream:
            stream.write(rendered + "\\n")
    print(rendered)
    return 0 if not errors else 3

if __name__ == "__main__":
    raise SystemExit(main())
