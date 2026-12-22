import csv
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools/data_intake/validate_visual_data_shortlist.py"
MANIFEST = ROOT / "datasets/intake-manifests/PUI89_WAVE64_VISUAL_DATA_SHORTLIST.csv"

def test_manifest_has_six_product_coverage():
    with MANIFEST.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    products = " ".join(r["product"] for r in rows)
    for name in ("Coconut Harvest AI", "PUI89 Sentinel", "AI HOME", "AI NOMAD",
                 "PUI89 AI Global SUV", "PUI89 AI Step-Through Scooter"):
        assert name in products

def test_noncommercial_scooter_video_is_rejected():
    with MANIFEST.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    zipf = next(r for r in rows if r["candidate_id"] == "W64-004")
    assert zipf["reported_license"] == "CC BY-NC 4.0"
    assert zipf["disposition"] == "REJECT-FOR-COMMERCIAL-TRAINING"

def test_no_candidate_is_marked_training_ready():
    with MANIFEST.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert all("READY" not in r["disposition"] for r in rows)
