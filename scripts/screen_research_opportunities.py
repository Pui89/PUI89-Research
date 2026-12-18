#!/usr/bin/env python3
"""CLI wrapper for the PUI89 opportunity screening engine."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from pui89_core.pui89_opportunity_screening import main

if __name__ == "__main__":
    raise SystemExit(main())
