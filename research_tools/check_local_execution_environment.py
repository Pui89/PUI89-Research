#!/usr/bin/env python3
"""Read-only local environment check for the PUI89 12-topic synthetic pipeline.

This command does not create files, download data, generate datasets, or train models.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import sys
from pathlib import Path


def inspect_environment(output_dir: Path, count: int, workers: int) -> dict:
    output_dir = output_dir.expanduser().resolve()
    problems = []
    warnings = []

    python_ok = sys.version_info >= (3, 10)
    if not python_ok:
        problems.append("python_3_10_or_newer_required")

    cpu_count = os.cpu_count() or 1
    recommended_workers = max(1, min(workers, cpu_count))
    if cpu_count < workers:
        warnings.append("requested_workers_exceed_detected_logical_cpus")

    if output_dir.exists() and (not output_dir.is_dir() or any(output_dir.iterdir())):
        problems.append("output_directory_must_be_absent_or_empty")

    ancestor = output_dir
    while not ancestor.exists() and ancestor != ancestor.parent:
        ancestor = ancestor.parent
    if not ancestor.is_dir() or not os.access(ancestor, os.W_OK):
        problems.append("output_parent_not_writable")

    try:
        disk = shutil.disk_usage(ancestor)
        free_bytes = disk.free
    except OSError:
        free_bytes = None
        warnings.append("free_disk_space_unavailable")

    if free_bytes is not None and free_bytes < 512 * 1024 * 1024:
        problems.append("less_than_512_mib_free_disk_space")
    elif free_bytes is not None and free_bytes < 2 * 1024 * 1024 * 1024:
        warnings.append("less_than_2_gib_free_disk_space")

    if count < 120:
        problems.append("count_must_be_at_least_120")
    if not 1 <= workers <= 12:
        problems.append("workers_must_be_between_1_and_12")

    return {
        "status": "HOLD" if problems else "READY_FOR_LOCAL_SYNTHETIC_GENERATION",
        "check_type": "READ_ONLY_ENVIRONMENT_PREFLIGHT",
        "python_version": platform.python_version(),
        "python_minimum": "3.10",
        "platform": platform.platform(),
        "logical_cpu_count": cpu_count,
        "requested_workers": workers,
        "recommended_workers": recommended_workers,
        "records_per_topic": count,
        "expected_total_records": count * 12,
        "output_directory": str(output_dir),
        "output_directory_state": (
            "ABSENT" if not output_dir.exists()
            else "EMPTY" if output_dir.is_dir() and not any(output_dir.iterdir())
            else "NOT_EMPTY_OR_NOT_DIRECTORY"
        ),
        "free_disk_bytes": free_bytes,
        "warnings": warnings,
        "problems": problems,
        "dataset_generated": False,
        "model_training_performed": False,
        "training_authorized": False,
        "note": "READY means only that basic local prerequisites passed; it is not evidence of generation, audit, training, physical validation, or Q1 readiness.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/pui89_12topic_local"))
    parser.add_argument("--count", type=int, default=1200)
    parser.add_argument("--workers", type=int, default=12)
    args = parser.parse_args()
    report = inspect_environment(args.output_dir, args.count, args.workers)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["status"].startswith("READY_") else 1


if __name__ == "__main__":
    raise SystemExit(main())
