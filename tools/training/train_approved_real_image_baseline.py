#!/usr/bin/env python3
"""Deprecated real-image trainer: blocked by PUI89 synthetic-only/no-human-label policy.

This compatibility entry point is retained so older workflows fail closed with a
clear policy reason. It does not load images, annotations, models or training data.
"""
from __future__ import annotations

import argparse
from pathlib import Path


POLICY_ERROR = (
    "PUI89 research policy prohibits human annotation, manual label correction, "
    "and human-annotation-supervised training; use deterministic synthetic GT only."
)


def run(
    annotation_csv: Path,
    rights_jsonl: Path,
    approval_path: Path,
    model_path: Path,
    metrics_path: Path,
):
    """Reject legacy human-annotation training before reading or fitting anything."""
    raise PermissionError(POLICY_ERROR)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--annotations", type=Path, required=True)
    parser.add_argument("--rights", type=Path, required=True)
    parser.add_argument("--approval", type=Path, required=True)
    parser.add_argument("--model-out", type=Path, required=True)
    parser.add_argument("--metrics-out", type=Path, required=True)
    args = parser.parse_args()
    try:
        run(args.annotations, args.rights, args.approval, args.model_out, args.metrics_out)
    except PermissionError as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
