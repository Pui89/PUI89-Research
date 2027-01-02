"""Make package modules importable in clean local pytest runs."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
for entry in (ROOT, ROOT / "src"):
    if str(entry) not in sys.path:
        sys.path.insert(0, str(entry))
