import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools/data_intake/acquire_wave60_mendeley_candidate.py"
spec = importlib.util.spec_from_file_location("acquire_wave60", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def test_default_candidate_is_known_mendeley_id():
    assert module.DEFAULT_DATASET_ID == "ydxdfm547d"

def test_pipeline_paths_are_inside_pui89_repo():
    assert module.DOWNLOADER.name == "download_mendeley_public_zip.py"
    assert module.INTAKE.name == "intake_rgbd_zip.py"

def test_receipt_is_fail_closed_by_design():
    source = SCRIPT.read_text(encoding="utf-8")
    for key in ("rights_reviewed", "commercial_ml_cleared", "asset_provenance_reviewed",
                "privacy_reviewed", "training_approved", "training_started"):
        assert f'"{key}": False' in source
