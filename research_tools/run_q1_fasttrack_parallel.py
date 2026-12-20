#!/usr/bin/env python3
"""Fast-track local CPU pipeline with process-level parallelism across 12 topics."""
from __future__ import annotations
import argparse, hashlib, json, os, platform, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
GEN = ROOT / "research_tools" / "generate_audit_12topic_dataset_parallel.py"
AUDIT = ROOT / "research_tools" / "generate_audit_12topic_dataset.py"
BASE = ROOT / "research_tools" / "integrated_synthetic_baseline_parallel.py"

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

def run(output_dir, count, seed, workers, timeout, authorize):
    output_dir = Path(output_dir).resolve()
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(f"output directory is not empty: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    stages = [_run("PARALLEL_GENERATE", [sys.executable, str(GEN),
        "--count", str(count), "--seed", str(seed), "--workers", str(workers),
        "--output-dir", str(output_dir)], timeout)]
    if stages[-1]["status"] == "PASS":
        stages.append(_run("STRUCTURAL_SEMANTIC_HASH_AUDIT", [sys.executable,
            str(AUDIT), "audit", "--output-dir", str(output_dir)], timeout))
        try:
            audit = json.loads(stages[-1]["stdout"])
            (output_dir / "audit_report.json").write_text(
                json.dumps(audit, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
            if audit.get("status") != "PASS":
                stages[-1]["status"] = "FAIL"
        except (ValueError, OSError):
            stages[-1]["status"] = "FAIL"
    if stages[-1]["status"] == "PASS" and authorize:
        stages.append(_run("PARALLEL_CLASSICAL_BASELINE", [sys.executable, str(BASE),
            "--dataset-dir", str(output_dir), "--output", str(output_dir / "integrated_baseline_report.json"),
            "--workers", str(workers), "--authorize-synthetic-baseline"], timeout))
    elif stages[-1]["status"] == "PASS":
        stages.append({"stage": "PARALLEL_CLASSICAL_BASELINE", "status": "NOT_AUTHORIZED",
            "reason": "Add --authorize-synthetic-baseline to fit classical models on SYNTHETIC_ONLY data."})
    ok = all(stage["status"] in ("PASS", "NOT_AUTHORIZED") for stage in stages)
    status = ("HOLD" if not ok else
        "PASS_SYNTHETIC_PARALLEL_BASELINE" if authorize else "PASS_SYNTHETIC_PARALLEL_DATA_AUDIT")
    artifacts = {}
    for path in sorted(output_dir.iterdir()):
        if path.is_file() and path.name != "parallel_execution_report.json":
            artifacts[path.name] = {"bytes": path.stat().st_size, "sha256": _sha(path)}
    report = {
        "schema_version": "1.0", "status": status, "evidence_class": "SYNTHETIC_ONLY",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(), "platform": platform.platform(),
        "records_per_topic": count, "expected_total_records": count*12, "seed": seed,
        "workers": workers, "parallel_topic_lanes": 12,
        "classical_baseline_authorized": authorize, "stages": stages, "artifacts": artifacts,
        "physical_validation": "NOT_PERFORMED", "real_world_validation": "NOT_PERFORMED",
        "deep_learning_training": "NOT_PERFORMED",
        "duration_seconds": round(time.perf_counter()-started, 6),
        "limitations": [
            "Structured procedural synthetic records only; no RGB/video/CAD/mesh or physical sensor captures.",
            "Audit checks file integrity, deterministic GT consistency and scenario-group split isolation.",
            "Baseline metrics measure agreement with generator labels, not real-world accuracy or simulator fidelity.",
            "No human annotation, manual label correction or AI pseudo-labels.",
            "No physical validation, safety evidence, novelty clearance or Q1 readiness."]}
    (output_dir / "parallel_execution_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    return report

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output-dir", type=Path, default=Path("runs/pui89_fasttrack_parallel"))
    p.add_argument("--count", type=int, default=1200)
    p.add_argument("--seed", type=int, default=8901)
    p.add_argument("--workers", type=int, default=min(12, os.cpu_count() or 1))
    p.add_argument("--timeout", type=int, default=3600)
    p.add_argument("--authorize-synthetic-baseline", action="store_true")
    a = p.parse_args()
    if a.count < 120 or a.workers < 1 or a.timeout < 1:
        p.error("count >=120, workers >=1 and timeout >=1 required")
    try:
        r = run(a.output_dir, a.count, a.seed, a.workers, a.timeout,
                a.authorize_synthetic_baseline)
    except (OSError, ValueError) as exc:
        print(json.dumps({"status": "HOLD", "error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps({"status": r["status"], "total_records": r["expected_total_records"],
        "topic_lanes": r["parallel_topic_lanes"], "workers": r["workers"],
        "stages": [{"stage": s["stage"], "status": s["status"]} for s in r["stages"]],
        "report": str(a.output_dir / "parallel_execution_report.json")}, indent=2))
    return 0 if r["status"].startswith("PASS_") else 1

if __name__ == "__main__":
    raise SystemExit(main())
