#!/usr/bin/env python3
"""Fast-track local CPU pipeline for 12 topics and a 6x12 evidence matrix."""
from __future__ import annotations
import argparse, hashlib, json, os, platform, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pui89_core.topic_generators import TOPIC_PRODUCTS

GEN = ROOT / "research_tools" / "generate_audit_12topic_dataset_parallel.py"
AUDIT = ROOT / "research_tools" / "generate_audit_12topic_dataset.py"
BASE = ROOT / "research_tools" / "integrated_synthetic_baseline_parallel.py"
PRODUCTS = tuple(dict.fromkeys(TOPIC_PRODUCTS.values()))
TOPICS = tuple(TOPIC_PRODUCTS)


def _run(name, command, timeout):
    started = time.perf_counter()
    try:
        p = subprocess.run(command, cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout)
        return {"stage": name, "status": "PASS" if p.returncode == 0 else "FAIL",
            "return_code": p.returncode, "command": command, "stdout": p.stdout,
            "stderr": p.stderr, "duration_seconds": round(time.perf_counter()-started, 6)}
    except subprocess.TimeoutExpired as exc:
        def clean(value):
            return value.decode(errors="replace") if isinstance(value, bytes) else (value or "")
        return {"stage": name, "status": "TIMEOUT", "return_code": None,
            "command": command, "stdout": clean(exc.stdout), "stderr": clean(exc.stderr),
            "duration_seconds": round(time.perf_counter()-started, 6)}


def _sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024*1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_72_cell_matrix(manifest):
    """Map generated canonical topic artifacts to 12 primary + 60 transfer screens."""
    if len(PRODUCTS) != 6 or len(TOPICS) != 12:
        raise ValueError("canonical registry must contain exactly 6 products and 12 topics")
    if set(manifest.get("topics", {})) != set(TOPICS):
        raise ValueError("dataset manifest does not match the canonical 12-topic registry")
    cells = []
    for product in PRODUCTS:
        for topic in TOPICS:
            owner = TOPIC_PRODUCTS[topic]
            primary = product == owner
            metadata = manifest["topics"][topic]
            cells.append({
                "workstream_id": f"{product}::{topic}",
                "product": product,
                "topic_id": topic,
                "canonical_topic_owner_product": owner,
                "lane_type": "PRIMARY" if primary else "CROSS_PRODUCT_TRANSFER_SCREEN",
                "execution_status": "SYNTHETIC_TOPIC_ARTIFACT_GENERATED" if primary else "TRANSFER_SCREEN_NOT_RUN",
                "canonical_artifact_reference": {
                    "sha256": metadata["sha256_jsonl"],
                    "record_count": metadata["record_count"],
                    "evidence_class": "SYNTHETIC_ONLY",
                },
                "dataset_assignment": "CANONICAL_OWNER_ONLY" if primary else "NOT_ASSIGNED",
                "ground_truth_inheritance_allowed": False,
                "training_authorized": False,
                "transfer_review_required": not primary,
                "transfer_review_scope": (
                    None if primary else [
                        "task_and_feature_compatibility",
                        "product_domain_and_sensor_gap",
                        "new_deterministic_ground_truth_requirements",
                        "data_rights_privacy_and_provenance",
                    ]
                ),
                "physical_validation": "NOT_PERFORMED",
            })
    primary = [cell for cell in cells if cell["lane_type"] == "PRIMARY"]
    transfer = [cell for cell in cells if cell["lane_type"] == "CROSS_PRODUCT_TRANSFER_SCREEN"]
    primary_by_product = {product: sum(c["product"] == product for c in primary) for product in PRODUCTS}
    if len(cells) != 72 or len(primary) != 12 or len(transfer) != 60:
        raise ValueError("portfolio must contain exactly 72 cells (12 primary + 60 transfer screens)")
    if any(count != 2 for count in primary_by_product.values()):
        raise ValueError("canonical topic ownership must map exactly two primary topics to each product")
    return {
        "schema_version": "1.0.0",
        "portfolio_id": "PUI89-FASTTRACK-EVIDENCE-6X12-V1",
        "status": "SYNTHETIC_TOPIC_ARTIFACTS_AUDITED_TRANSFER_SCREENS_NOT_RUN",
        "product_count": 6,
        "topic_count": 12,
        "workstream_count": 72,
        "primary_topic_artifact_count": 12,
        "cross_product_transfer_screen_count": 60,
        "primary_topics_by_product": {
            product: [topic for topic in TOPICS if TOPIC_PRODUCTS[topic] == product]
            for product in PRODUCTS
        },
        "workstreams": cells,
        "guardrails": {
            "synthetic_only": True,
            "human_annotation": False,
            "manual_label_correction": False,
            "ai_pseudo_labels": False,
            "unsupported_ground_truth": "UNKNOWN",
            "cross_product_label_or_ground_truth_inheritance": False,
            "cross_product_training": False,
            "physical_validation": False,
            "training_authorized": False,
        },
    }


def write_portfolio_matrix(output_dir, manifest):
    matrix = build_72_cell_matrix(manifest)
    path = output_dir / "portfolio_6x12_evidence_matrix.json"
    temporary = output_dir / ".portfolio_6x12_evidence_matrix.json.tmp"
    temporary.write_text(json.dumps(matrix, sort_keys=True, indent=2, ensure_ascii=False) + "\n",
                         encoding="utf-8")
    os.replace(temporary, path)
    return matrix, path


def run(output_dir, count, seed, workers, timeout, authorize):
    output_dir = Path(output_dir).resolve()
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(f"output directory is not empty: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    stages = [_run("PARALLEL_GENERATE_12_TOPICS", [sys.executable, str(GEN),
        "--count", str(count), "--seed", str(seed), "--workers", str(workers),
        "--output-dir", str(output_dir)], timeout)]
    portfolio = None
    if stages[-1]["status"] == "PASS":
        stages.append(_run("STRUCTURAL_SEMANTIC_HASH_AND_SPLIT_AUDIT", [sys.executable,
            str(AUDIT), "audit", "--output-dir", str(output_dir), "--workers", str(workers)], timeout))
        try:
            audit = json.loads(stages[-1]["stdout"])
            (output_dir / "audit_report.json").write_text(
                json.dumps(audit, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
            if audit.get("status") != "PASS":
                stages[-1]["status"] = "FAIL"
        except (ValueError, OSError):
            stages[-1]["status"] = "FAIL"
    if stages[-1]["status"] == "PASS":
        try:
            manifest = json.loads((output_dir / "manifest.json").read_text(encoding="utf-8"))
            portfolio, matrix_path = write_portfolio_matrix(output_dir, manifest)
            stages.append({"stage": "BUILD_6X12_EVIDENCE_MATRIX", "status": "PASS",
                "workstreams": portfolio["workstream_count"],
                "primary_lanes": portfolio["primary_topic_artifact_count"],
                "transfer_screens": portfolio["cross_product_transfer_screen_count"],
                "artifact": matrix_path.name})
        except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
            stages.append({"stage": "BUILD_6X12_EVIDENCE_MATRIX", "status": "FAIL",
                "error": str(exc)})
    if stages[-1]["status"] == "PASS" and authorize:
        stages.append(_run("PARALLEL_CLASSICAL_BASELINE_12_TOPICS", [sys.executable, str(BASE),
            "--dataset-dir", str(output_dir), "--output", str(output_dir / "integrated_baseline_report.json"),
            "--workers", str(workers), "--authorize-synthetic-baseline"], timeout))
    elif stages[-1]["status"] == "PASS":
        stages.append({"stage": "PARALLEL_CLASSICAL_BASELINE_12_TOPICS", "status": "NOT_AUTHORIZED",
            "reason": "Add --authorize-synthetic-baseline to fit classical models on SYNTHETIC_ONLY data."})
    ok = all(stage["status"] in ("PASS", "NOT_AUTHORIZED") for stage in stages)
    status = ("HOLD" if not ok else
        "PASS_SYNTHETIC_6X12_PARALLEL_BASELINE" if authorize else "PASS_SYNTHETIC_6X12_PARALLEL_AUDIT")
    artifacts = {}
    for path in sorted(output_dir.iterdir()):
        if path.is_file() and path.name != "parallel_execution_report.json":
            artifacts[path.name] = {"bytes": path.stat().st_size, "sha256": _sha(path)}
    report = {
        "schema_version": "2.0", "status": status, "evidence_class": "SYNTHETIC_ONLY",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(), "platform": platform.platform(),
        "product_count": 6, "topic_count": 12, "workstream_count": 72,
        "primary_topic_lanes": 12, "cross_product_transfer_screens": 60,
        "records_per_topic": count, "expected_total_records": count*12, "seed": seed,
        "workers": workers, "parallel_topic_lanes": 12,
        "parallel_generation_workers": workers, "parallel_audit_workers": workers,
        "training_authorized": False,
        "classical_baseline_authorized": authorize, "stages": stages, "artifacts": artifacts,
        "physical_validation": "NOT_PERFORMED", "real_world_validation": "NOT_PERFORMED",
        "deep_learning_training": "NOT_PERFORMED",
        "duration_seconds": round(time.perf_counter()-started, 6),
        "limitations": [
            "Structured procedural synthetic records only; no RGB/video/CAD/mesh or physical sensor captures.",
            "The 72-cell matrix contains 12 canonical owner artifacts and 60 transfer-review records; it does not duplicate training datasets.",
            "Cross-product cells do not inherit labels, ground truth, or validation from canonical topic owners.",
            "Audit checks file integrity, deterministic GT consistency and scenario-group split isolation.",
            "Baseline metrics measure agreement with generator labels, not real-world accuracy or simulator fidelity.",
            "No human annotation, manual label correction or AI pseudo-labels.",
            "No physical validation, safety evidence, novelty clearance or Q1 readiness."]}
    (output_dir / "parallel_execution_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output-dir", type=Path, default=Path("runs/pui89_fasttrack_6x12"))
    p.add_argument("--count", type=int, default=1200)
    p.add_argument("--seed", type=int, default=8901)
    p.add_argument("--workers", type=int, default=min(12, os.cpu_count() or 1))
    p.add_argument("--timeout", type=int, default=3600)
    p.add_argument("--authorize-synthetic-baseline", action="store_true")
    a = p.parse_args()
    if a.count < 120 or a.workers < 1 or a.workers > 12 or a.timeout < 1:
        p.error("count >=120, workers 1-12 and timeout >=1 required")
    try:
        r = run(a.output_dir, a.count, a.seed, a.workers, a.timeout,
                a.authorize_synthetic_baseline)
    except (OSError, ValueError, KeyError) as exc:
        print(json.dumps({"status": "HOLD", "error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps({"status": r["status"], "total_records": r["expected_total_records"],
        "products": r["product_count"], "topics": r["topic_count"],
        "workstreams": r["workstream_count"], "primary_lanes": r["primary_topic_lanes"],
        "transfer_screens": r["cross_product_transfer_screens"], "workers": r["workers"],
        "stages": [{"stage": s["stage"], "status": s["status"]} for s in r["stages"]],
        "report": str(a.output_dir / "parallel_execution_report.json")}, indent=2))
    return 0 if r["status"].startswith("PASS_") else 1


if __name__ == "__main__":
    raise SystemExit(main())
