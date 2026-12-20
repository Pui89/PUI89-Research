#!/usr/bin/env python3
"""Local CPU pipeline: generate -> audit -> optionally run synthetic baseline."""
from __future__ import annotations
import argparse, hashlib, json, os, platform, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "research_tools" / "generate_audit_12topic_dataset.py"
BASELINE = ROOT / "research_tools" / "integrated_synthetic_baseline.py"


def _run(name, command, timeout):
    start = time.perf_counter()
    try:
        p = subprocess.run(command, cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
        return {"stage": name, "status": "PASS" if p.returncode == 0 else "FAIL",
                "return_code": p.returncode, "command": command,
                "stdout": p.stdout, "stderr": p.stderr,
                "duration_seconds": round(time.perf_counter() - start, 6)}
    except subprocess.TimeoutExpired as exc:
        def clean(value):
            return value.decode(errors="replace") if isinstance(value, bytes) else (value or "")
        return {"stage": name, "status": "TIMEOUT", "return_code": None,
                "command": command, "stdout": clean(exc.stdout), "stderr": clean(exc.stderr),
                "duration_seconds": round(time.perf_counter() - start, 6)}


def _hash(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run_pipeline(output_dir, count, seed, authorize_baseline, timeout, workers=12):
    output_dir = Path(output_dir).resolve()
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(f"output directory is not empty: {output_dir}; choose a new run directory")
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "pipeline_execution_report.json"
    stages = []
    started = time.perf_counter()

    stages.append(_run("GENERATE", [sys.executable, str(GENERATOR), "generate",
        "--count", str(count), "--seed", str(seed), "--workers", str(workers), "--output-dir", str(output_dir)], timeout))
    if stages[-1]["status"] == "PASS":
        stages.append(_run("AUDIT", [sys.executable, str(GENERATOR), "audit",
                                    "--output-dir", str(output_dir), "--workers", str(workers)], timeout))
        try:
            audit = json.loads(stages[-1]["stdout"])
            (output_dir / "audit_report.json").write_text(
                json.dumps(audit, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            if audit.get("status") != "PASS":
                stages[-1]["status"] = "FAIL"
        except (json.JSONDecodeError, OSError):
            stages[-1]["status"] = "FAIL"

    if stages[-1]["status"] == "PASS" and authorize_baseline:
        baseline_path = output_dir / "integrated_baseline_report.json"
        stages.append(_run("CLASSICAL_BASELINE", [sys.executable, str(BASELINE),
            "--dataset-dir", str(output_dir), "--output", str(baseline_path),
            "--authorize-synthetic-baseline"], timeout))
    elif stages[-1]["status"] == "PASS":
        stages.append({"stage": "CLASSICAL_BASELINE", "status": "NOT_AUTHORIZED",
            "reason": "No explicit --authorize-synthetic-baseline acknowledgement; no model fitting attempted."})

    ok = all(s["status"] in ("PASS", "NOT_AUTHORIZED") for s in stages)
    if not ok:
        status = "HOLD"
    elif authorize_baseline:
        status = "PASS_SYNTHETIC_BASELINE_COMPLETED"
    else:
        status = "PASS_SYNTHETIC_DATA_AND_AUDIT_ONLY"

    artifacts = {}
    for path in sorted(output_dir.iterdir()):
        if path.is_file() and path.name != report_path.name:
            artifacts[path.name] = {"bytes": path.stat().st_size, "sha256": _hash(path)}
    report = {
        "schema_version": "1.0", "status": status, "evidence_class": "SYNTHETIC_ONLY",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(), "platform": platform.platform(),
        "records_per_topic": count, "expected_total_records": count * 12, "seed": seed,
        "parallel_workers": workers,
        "parallel_plan": {"products": 6, "topics": 12, "topics_per_product": 2, "scheduling_unit": "topic"},
        "classical_baseline_authorized": authorize_baseline,
        "physical_validation": "NOT_PERFORMED", "real_world_validation": "NOT_PERFORMED",
        "deep_learning_training": "NOT_PERFORMED", "stages": stages, "artifacts": artifacts,
        "duration_seconds": round(time.perf_counter() - started, 6),
        "limitations": [
            "Structured synthetic records only; no RGB/video/CAD/mesh or physical sensor captures.",
            "Audit PASS covers artifact integrity, deterministic GT consistency and scenario-group split isolation.",
            "Baseline scores measure agreement with generator labels, not real-world accuracy or simulator fidelity.",
            "No human annotation, manual correction or AI pseudo-labels.",
            "No physical validation, safety evidence, novelty clearance or Q1 readiness.",
        ],
    }
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/pui89_12topic_local"))
    parser.add_argument("--count", type=int, default=1200)
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--workers", type=int, default=12,
        help="parallel topic processes (1-12; default runs all 12 topics concurrently)")
    parser.add_argument("--authorize-synthetic-baseline", action="store_true",
        help="explicitly authorize a classical nearest-centroid fit on SYNTHETIC_ONLY data")
    args = parser.parse_args()
    if args.count < 120 or args.timeout < 1 or not 1 <= args.workers <= 12:
        parser.error("--count must be >=120, --timeout positive, and --workers between 1 and 12")
    try:
        report = run_pipeline(args.output_dir, args.count, args.seed,
                              args.authorize_synthetic_baseline, args.timeout, args.workers)
    except (OSError, ValueError) as exc:
        print(json.dumps({"status": "HOLD", "error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps({"status": report["status"],
        "expected_total_records": report["expected_total_records"],
        "workers": args.workers,
        "stages": [{"stage": s["stage"], "status": s["status"]} for s in report["stages"]],
        "report": str(args.output_dir / "pipeline_execution_report.json"),
        "evidence_class": report["evidence_class"]}, indent=2))
    return 0 if report["status"].startswith("PASS_") else 1


if __name__ == "__main__":
    raise SystemExit(main())
