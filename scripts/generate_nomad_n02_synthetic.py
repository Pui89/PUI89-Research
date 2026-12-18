#!/usr/bin/env python3
"""Generate deterministic AI NOMAD N02 SVG scenes and geometry labels."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if SRC.is_dir() and str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from pui89_core.nomad_synthetic_scenes import generate_synthetic_dataset

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="artifacts/nomad_n02_synthetic_v0_1", help="Output directory")
    args = parser.parse_args()
    result = generate_synthetic_dataset(args.out)
    print(json.dumps({
        "manifest_path": result["manifest_path"],
        "manifest_sha256": result["manifest_sha256"],
        "scene_count": result["manifest"]["scene_count"],
        "limitations": result["manifest"]["limitations"],
    }, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
