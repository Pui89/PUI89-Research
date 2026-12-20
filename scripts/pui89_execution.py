#!/usr/bin/env python3
"""PUI89 zero-cost parallel Q1 execution control plane (stdlib only).

This tool creates auditable workstream/run scaffolds and fails closed on
unverified model/data rights. It does not download, train, label or benchmark.
"""
from __future__ import annotations
import argparse, hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "research" / "pui89_topic_registry.json"
OUT = ROOT / "reports" / "parallel_execution"

def load_registry():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    ids = [t["id"] for t in data["topics"]]
    if len(ids) != 12 or len(set(ids)) != 12:
        raise ValueError("Canonical registry must contain exactly 12 unique topic IDs")
    return data

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def plan(args):
    data = load_registry()
    OUT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    payload = {
        "schema_version": "1.0", "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "PLANNED_NOT_EXECUTED", "registry_date": data["registry_date"],
        "zero_cost_only": True, "parallel_workstreams": [
            {"lane":"MODEL_GOVERNANCE","scope":"Exact checkpoint identity, provenance, licence, commercial-use and AI-training rights; no automatic download."},
            {"lane":"SYNTHETIC_GROUND_TRUTH","scope":"Topic-specific deterministic generators, physical plausibility, label consistency and leakage audits."},
            {"lane":"BASELINES_BENCHMARKS","scope":"Deterministic non-learned baselines, metrics, ablations, uncertainty and robustness."},
            {"lane":"PAPER_PIPELINE","scope":"Claim-evidence matrix, journal fit, reproducibility package and zero-fee route verification."}
        ],
        "topics": [{"id":t["id"],"project":t["project"],"title":t["title"],
                    "synthetic_strategy":t["synthetic"],"automatic_ground_truth":t["ground_truth"],
                    "status":"PROPOSED_NOT_IMPLEMENTED"} for t in data["topics"]],
        "global_gates": ["rights_and_provenance","deterministic_ground_truth","data_leakage_audit",
                         "baseline_reproduction","ablation_and_robustness","independent_validation",
                         "manuscript_claim_evidence_alignment","journal_scope_and_zero_fee_verification"]
    }
    path = OUT / f"parallel_q1_plan_{stamp}.json"
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status":payload["status"],"topics":len(payload["topics"]),"lanes":4,"artifact":str(path.relative_to(ROOT))},indent=2))
    return 0

def validate_manifest(args):
    p = Path(args.manifest)
    if not p.is_absolute(): p = ROOT / p
    if not p.exists():
        print(json.dumps({"status":"HOLD","reason":"manifest_not_found","path":str(p)}))
        return 2
    m = json.loads(p.read_text(encoding="utf-8"))
    required = ["name","version_or_revision","developer","origin_country","controlling_entity",
                "license","commercial_use","ai_training_or_adaptation","sha256","source_url",
                "reviewer","reviewed_utc"]
    missing = [k for k in required if m.get(k) in (None,"")]
    blockers = []
    if missing: blockers.append("missing_fields:" + ",".join(missing))
    if m.get("commercial_use") is not True: blockers.append("commercial_use_not_approved")
    if m.get("ai_training_or_adaptation") is not True: blockers.append("ai_training_rights_not_approved")
    if m.get("sha256_verified") is not True: blockers.append("sha256_not_verified")
    if m.get("provenance_verified") is not True: blockers.append("provenance_not_verified")
    if m.get("privacy_review") not in ("PASS","NOT_APPLICABLE"): blockers.append("privacy_review_not_passed")
    if args.cmd == "validate-model" and (m.get("origin_country") == "China" or m.get("controlling_entity_country") == "China"):
        blockers.append("china_origin_or_control_excluded_for_models_by_policy")
    # Dataset origin is not categorically excluded: file-level commercial-use,
    # AI-training, provenance and privacy checks apply worldwide.
    status = "PASS" if not blockers else "HOLD"
    print(json.dumps({"status":status,"asset_type":m.get("asset_type","UNSPECIFIED"),"blockers":blockers,
                      "note":"PASS means manifest fields satisfy this local gate; it is not legal advice or independent rights verification."},indent=2))
    return 0 if status == "PASS" else 2

def new_run(args):
    data = load_registry()
    topic = next((t for t in data["topics"] if t["id"] == args.topic), None)
    if topic is None:
        print("Unknown topic ID", file=sys.stderr); return 2
    OUT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run = {"schema_version":"1.0","run_id":f"{args.topic}-{stamp}","topic_id":topic["id"],
           "topic_title":topic["title"],"status":"NOT_RUN","created_utc":datetime.now(timezone.utc).isoformat(),
           "git_commit":None,"dataset_manifest":None,"model_manifest":None,"seed":None,
           "command":None,"environment":{},"metrics":{},"artifacts":[],
           "evidence":{"synthetic_ground_truth":"NOT_YET_GENERATED","training":"NOT_RUN",
                       "benchmark":"NOT_RUN","physical_validation":"NOT_YET_AVAILABLE"},
           "claims_must_not_exceed_evidence":True}
    path = OUT / f"{run['run_id']}.json"
    path.write_text(json.dumps(run,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({"status":"SCAFFOLD_CREATED_NOT_RUN","artifact":str(path.relative_to(ROOT))},indent=2))
    return 0

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="cmd",required=True)
    sub.add_parser("plan",help="Create a 12-topic, four-lane execution plan")
    v=sub.add_parser("validate-model",help="Fail-closed model/checkpoint rights gate")
    v.add_argument("manifest")
    d=sub.add_parser("validate-dataset",help="Fail-closed dataset rights gate")
    d.add_argument("manifest")
    r=sub.add_parser("new-run",help="Create a NOT_RUN evidence record for one topic")
    r.add_argument("topic",choices=[t["id"] for t in load_registry()["topics"]])
    args=ap.parse_args()
    if args.cmd=="plan": return plan(args)
    if args.cmd in ("validate-model","validate-dataset"): return validate_manifest(args)
    if args.cmd=="new-run": return new_run(args)
    return 2

if __name__=="__main__": raise SystemExit(main())
