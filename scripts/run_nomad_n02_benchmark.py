#!/usr/bin/env python3
"""Run and independently validate the synthetic AI NOMAD N02 benchmark.

This command is offline and standard-library-only. It does not train a model,
download data, invoke hardware, or make a safety claim.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
from pathlib import Path
from typing import Any

# Support direct execution from a source checkout without requiring installation.
_REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
_SOURCE_ROOT = _REPOSITORY_ROOT / "src"
if _SOURCE_ROOT.is_dir() and str(_SOURCE_ROOT) not in sys.path:
    sys.path.insert(0, str(_SOURCE_ROOT))

from pui89_core.nomad_benchmark_integrity import validate_n02_fault_injection_benchmark
from pui89_core.nomad_fault_injection import run_n02_fault_injection_benchmark


def _sha256_file(path: Path) -> str:
    """Return the SHA-256 of one source file used by this runner."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _reproducibility_manifest() -> dict[str, Any]:
    """Capture runtime identity and exact source-file digests for replay."""
    repository_root = Path(__file__).resolve().parents[1]
    source_paths = {
        "benchmark": repository_root / "src/pui89_core/nomad_fault_injection.py",
        "integrity_validator": repository_root / "src/pui89_core/nomad_benchmark_integrity.py",
        "runner": Path(__file__).resolve(),
    }
    return {
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "source_sha256": {
            name: _sha256_file(path) for name, path in source_paths.items()
        },
    }


def build_report(
    duration_s: float = 1.5,
    time_step_s: float = 0.5,
    max_latency_s: float = 0.25,
    recovery_min_healthy_samples: int = 3,
) -> dict[str, Any]:
    """Run benchmark and attach independent integrity validation."""
    benchmark = run_n02_fault_injection_benchmark(
        duration_s=duration_s,
        time_step_s=time_step_s,
        max_latency_s=max_latency_s,
        recovery_min_healthy_samples=recovery_min_healthy_samples,
    )
    integrity = validate_n02_fault_injection_benchmark(benchmark)
    return {
        "report_schema_version": 1,
        "report_type": "AI_NOMAD_N02_BENCHMARK_WITH_INTEGRITY_VALIDATION",
        "benchmark": benchmark,
        "integrity_validation": integrity,
        "reproducibility": _reproducibility_manifest(),
        "execution_boundary": {
            "network_used": False,
            "gpu_used": False,
            "hardware_used": False,
            "training_started": False,
            "physical_validation_performed": False,
        },
        "overall_result": (
            "PASS"
            if benchmark.get("overall_status") == "PASS" and integrity.get("valid") is True
            else "FAIL"
        ),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="artifacts/ai_nomad_n02_benchmark_report.json")
    parser.add_argument("--duration-s", type=float, default=1.5)
    parser.add_argument("--time-step-s", type=float, default=0.5)
    parser.add_argument("--max-latency-s", type=float, default=0.25)
    parser.add_argument("--recovery-min-healthy-samples", type=int, default=3)
    args = parser.parse_args(argv)

    report = build_report(
        duration_s=args.duration_s,
        time_step_s=args.time_step_s,
        max_latency_s=args.max_latency_s,
        recovery_min_healthy_samples=args.recovery_min_healthy_samples,
    )
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "output": str(output),
        "overall_result": report["overall_result"],
        "benchmark_status": report["benchmark"]["overall_status"],
        "integrity_valid": report["integrity_validation"]["valid"],
        "scenario_count": report["benchmark"]["scenario_count"],
        "passed_scenarios": report["benchmark"]["passed_scenarios"],
        "failed_scenarios": report["benchmark"]["failed_scenarios"],
        "benchmark_sha256": report["benchmark"]["benchmark_sha256"],
    }, indent=2))
    return 0 if report["overall_result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
