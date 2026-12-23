#!/usr/bin/env python3
"""Fail-closed January 2027 PUI89 12-topic local CPU research programme.

Runs policy/config/documentation gates, optional installed pytest regression
checks, then the existing parallel generate -> audit -> 6x12 matrix ->
SYNTHETIC_ONLY classical baseline runner. No network, paid services, or Actions.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENV = ROOT / "research_tools" / "check_local_execution_environment.py"
CONFIG = ROOT / "tools" / "validate_q1_experiment_configs.py"
GOVERNANCE = ROOT / "research_tools" / "pui89_governance_guard.py"
MANUSCRIPT_GATE = ROOT / "research_tools" / "check_12topic_manuscript_readiness.py"
PARALLEL_RUNNER = ROOT / "research_tools" / "run_q1_fasttrack_parallel.py"
TESTS = [
    "tests/test_fasttrack_parallel_pipeline.py",
    "tests/test_integrated_12topic_pipeline.py",
    "tests/test_topic_generators.py",
    "tests/test_synthetic_semantics.py",
    "tests/test_integrated_synthetic_baseline.py",
    "tests/test_12topic_manuscript_readiness.py",
]


def execute(stage: str, command: list[str], timeout: int) -> dict:
    started = time.perf_counter()
    try:
        result = subprocess.run(
            command, cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout, check=False,
        )
        return {
            "stage": stage,
            "status": "PASS" if result.returncode == 0 else "FAIL",
            "return_code": result.returncode,
            "command": command,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "duration_seconds": round(time.perf_counter() - started, 6),
        }
    except subprocess.TimeoutExpired as exc:
        def clean(value):
            return value.decode(errors="replace") if isinstance(value, bytes) else (value or "")
        return {
            "stage": stage, "status": "TIMEOUT", "return_code": None,
            "command": command, "stdout": clean(exc.stdout), "stderr": clean(exc.stderr),
            "duration_seconds": round(time.perf_counter() - started, 6),
        }



TOPICS = ("C01", "C02", "S01", "S02", "H01", "H02",
          "N01", "N02", "V01", "V02", "M01", "M02")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_pipeline_artifacts(output_dir: Path, count: int) -> dict:
    """Independently verify persisted files after the pipeline process exits."""
    errors: list[str] = []
    required = ("manifest.json", "audit_report.json",
                "portfolio_6x12_evidence_matrix.json", "parallel_execution_report.json")
    for name in required:
        if not (output_dir / name).is_file():
            errors.append(f"required_artifact_missing:{name}")
    if errors:
        return {"status": "FAIL", "errors": errors, "verified_file_count": 0}

    try:
        manifest = json.loads((output_dir / "manifest.json").read_text(encoding="utf-8"))
        audit = json.loads((output_dir / "audit_report.json").read_text(encoding="utf-8"))
        matrix = json.loads((output_dir / "portfolio_6x12_evidence_matrix.json").read_text(encoding="utf-8"))
        run_report = json.loads((output_dir / "parallel_execution_report.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return {"status": "FAIL", "errors": [f"artifact_json_unreadable:{exc}"],
                "verified_file_count": 0}

    topics = manifest.get("topics", {})
    if set(topics) != set(TOPICS):
        errors.append("manifest_topic_registry_mismatch")
    if manifest.get("topic_count") != 12 or manifest.get("records_per_topic") != count:
        errors.append("manifest_topic_or_record_count_mismatch")
    if manifest.get("total_records") != count * 12:
        errors.append("manifest_total_record_count_mismatch")
    for topic in TOPICS:
        meta = topics.get(topic, {})
        rel = meta.get("path")
        if not isinstance(rel, str) or Path(rel).name != rel:
            errors.append(f"{topic}:invalid_or_missing_artifact_path")
            continue
        artifact = output_dir / rel
        if not artifact.is_file():
            errors.append(f"{topic}:dataset_file_missing")
            continue
        if meta.get("record_count") != count:
            errors.append(f"{topic}:record_count_mismatch")
        if meta.get("sha256_jsonl") != sha256_file(artifact):
            errors.append(f"{topic}:manifest_sha256_mismatch")

    if audit.get("status") != "PASS":
        errors.append("audit_report_not_PASS")
    if audit.get("records_audited") != count * 12:
        errors.append("audit_record_count_mismatch")
    if matrix.get("product_count") != 6 or matrix.get("topic_count") != 12:
        errors.append("portfolio_matrix_scope_mismatch")
    if matrix.get("workstream_count") != 72 or len(matrix.get("workstreams", [])) != 72:
        errors.append("portfolio_matrix_not_72_cells")

    artifacts = run_report.get("artifacts", {})
    if not artifacts:
        errors.append("execution_report_has_no_artifact_hash_inventory")
    verified = 0
    for name, metadata in artifacts.items():
        candidate = output_dir / name
        if Path(name).name != name or not candidate.is_file():
            errors.append(f"execution_report_artifact_missing_or_unsafe_path:{name}")
            continue
        if candidate.stat().st_size != metadata.get("bytes"):
            errors.append(f"execution_report_artifact_size_mismatch:{name}")
            continue
        if sha256_file(candidate) != metadata.get("sha256"):
            errors.append(f"execution_report_artifact_sha256_mismatch:{name}")
            continue
        verified += 1

    return {
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "verified_file_count": verified,
        "topic_count": len(topics),
        "records_per_topic": count,
        "total_records": manifest.get("total_records"),
        "workstream_count": matrix.get("workstream_count"),
        "audit_status": audit.get("status"),
        "training_authorized": manifest.get("training_authorized"),
        "physical_validation": manifest.get("physical_validation"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/pui89_jan2027_12topic"))
    parser.add_argument("--count", type=int, default=1200)
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--workers", type=int, default=min(12, os.cpu_count() or 1))
    parser.add_argument("--timeout", type=int, default=3600,
                        help="per-stage timeout in seconds")
    parser.add_argument("--skip-tests", action="store_true",
                        help="skip focused pytest tests; never installs pytest")
    args = parser.parse_args()
    if args.count < 120 or not 1 <= args.workers <= 12 or args.timeout < 1:
        parser.error("count must be >=120, workers 1-12, and timeout positive")

    output_dir = args.output_dir.expanduser().resolve()
    stages: list[dict] = []
    started = time.perf_counter()

    def run_gate(name: str, command: list[str], validate=None) -> bool:
        stage = execute(name, command, args.timeout)
        if stage["status"] == "PASS" and validate is not None:
            try:
                payload = json.loads(stage["stdout"])
                if not validate(payload):
                    stage["status"] = "FAIL"
                    stage["validation_error"] = "gate output did not satisfy its required status"
            except (ValueError, TypeError) as exc:
                stage["status"] = "FAIL"
                stage["validation_error"] = str(exc)
        stages.append(stage)
        return stage["status"] == "PASS"

    py = sys.executable
    preflight = run_gate(
        "LOCAL_ENVIRONMENT_PREFLIGHT",
        [py, str(ENV), "--output-dir", str(output_dir),
         "--count", str(args.count), "--workers", str(args.workers)],
        lambda data: str(data.get("status", "")).startswith("READY_"),
    )
    if preflight:
        config = run_gate(
            "12_TOPIC_EXPERIMENT_CONFIG_VALIDATION",
            [py, str(CONFIG)],
            lambda data: data.get("status") == "STRUCTURE_PASS"
            and data.get("topic_count") == 12 and not data.get("errors"),
        )
    else:
        config = False
        stages.append({"stage": "12_TOPIC_EXPERIMENT_CONFIG_VALIDATION",
                       "status": "BLOCKED_BY_PREFLIGHT"})

    if config:
        governance = run_gate(
            "PUI89_GOVERNANCE_GUARD",
            [py, str(GOVERNANCE), "--root", str(ROOT)],
        )
    else:
        governance = False
        stages.append({"stage": "PUI89_GOVERNANCE_GUARD", "status": "BLOCKED_BY_PRIOR_GATE"})

    if governance:
        manuscripts = run_gate(
            "12_TOPIC_MANUSCRIPT_FOUNDATION_GATE",
            [py, str(MANUSCRIPT_GATE), "--root", str(ROOT)],
            lambda data: data.get("status") == "DRAFT_FOUNDATION_PASS_NOT_SUBMISSION_READY"
            and data.get("topic_count") == 12
            and data.get("draft_foundation_count") == 12
            and data.get("q1_submission_ready") is False,
        )
    else:
        manuscripts = False
        stages.append({"stage": "12_TOPIC_MANUSCRIPT_FOUNDATION_GATE",
                       "status": "BLOCKED_BY_PRIOR_GATE"})

    tests_ok = True
    if manuscripts and not args.skip_tests and importlib.util.find_spec("pytest") is not None:
        tests = execute(
            "FOCUSED_REGRESSION_TESTS",
            [py, "-m", "pytest", *TESTS, "-q"],
            args.timeout,
        )
        stages.append(tests)
        tests_ok = tests["status"] == "PASS"
    elif manuscripts and not args.skip_tests:
        stages.append({"stage": "FOCUSED_REGRESSION_TESTS", "status": "SKIPPED",
                       "reason": "pytest is not installed; no dependency was downloaded"})
    elif args.skip_tests:
        stages.append({"stage": "FOCUSED_REGRESSION_TESTS", "status": "SKIPPED_BY_FLAG"})
    else:
        tests_ok = False
        stages.append({"stage": "FOCUSED_REGRESSION_TESTS", "status": "BLOCKED_BY_PRIOR_GATE"})

    if preflight and config and governance and manuscripts and tests_ok:
        pipeline = execute(
            "PARALLEL_12_TOPIC_GENERATE_AUDIT_MATRIX_AND_SYNTHETIC_BASELINE",
            [py, str(PARALLEL_RUNNER), "--output-dir", str(output_dir),
             "--count", str(args.count), "--seed", str(args.seed),
             "--workers", str(args.workers), "--timeout", str(args.timeout),
             "--authorize-synthetic-baseline"],
            args.timeout * 4,
        )
        stages.append(pipeline)
        if pipeline["status"] == "PASS":
            verification = verify_pipeline_artifacts(output_dir, args.count)
            verification["stage"] = "PERSISTED_ARTIFACT_AND_SHA256_VERIFICATION"
            stages.append(verification)
    else:
        stages.append({"stage": "PARALLEL_12_TOPIC_GENERATE_AUDIT_MATRIX_AND_SYNTHETIC_BASELINE",
                       "status": "BLOCKED_BY_PRIOR_GATE"})

    pipeline_stage = next((s for s in stages if s["stage"].startswith("PARALLEL_12_TOPIC")), None)
    verification_stage = next((s for s in stages if s.get("stage") == "PERSISTED_ARTIFACT_AND_SHA256_VERIFICATION"), None)
    overall = ("PASS_SYNTHETIC_ONLY_PIPELINE"
               if pipeline_stage and pipeline_stage["status"] == "PASS"
               and verification_stage and verification_stage["status"] == "PASS"
               else "HOLD")
    report = {
        "schema_version": "1.0",
        "programme": "PUI89_JANUARY_2027_12_TOPIC_FULL_PAPER",
        "status": overall,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "count_per_topic": args.count,
        "expected_total_records": args.count * 12,
        "workers": args.workers,
        "output_dir": str(output_dir),
        "stages": stages,
        "training_authorized": False,
        "synthetic_classical_baseline_authorized": True,
        "deep_learning_training": "NOT_PERFORMED",
        "physical_validation": "NOT_PERFORMED",
        "real_world_validation": "NOT_PERFORMED",
        "novelty_clearance": "NOT_ESTABLISHED",
        "q1_submission_ready": False,
        "duration_seconds": round(time.perf_counter() - started, 6),
        "limitations": [
            "The optional classical baseline is a synthetic-label agreement check only.",
            "Current generators emit structured procedural records, not rendered RGB/video, CAD/mesh or physical sensor captures.",
            "No external downloads, paid APIs, paid compute, GitHub Actions or model-weight downloads are performed.",
            "No human annotation, manual label correction or AI pseudo-labels are used.",
            "Passing code and data gates does not establish simulator fidelity, real-world accuracy, novelty or Q1 readiness.",
        ],
    }
    report_path = output_dir / "program_execution_report.json"
    if output_dir.is_dir():
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                                encoding="utf-8")
    else:
        report_path = output_dir.parent / (output_dir.name + "_program_execution_report.json")
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                                encoding="utf-8")
    print(json.dumps({"status": overall, "report": str(report_path),
                      "stages": [{"stage": s["stage"], "status": s["status"]} for s in stages]},
                     indent=2, ensure_ascii=False))
    return 0 if overall.startswith("PASS_") else 1


if __name__ == "__main__":
    raise SystemExit(main())
