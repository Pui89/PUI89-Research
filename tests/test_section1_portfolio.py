import json
from pathlib import Path

import pytest

from pui89_core.section1_portfolio import build_section1_synthetic_portfolio


def test_portfolio_builds_all_twelve_topics_with_frozen_splits(tmp_path):
    result = build_section1_synthetic_portfolio(tmp_path, records_per_topic=9, seed=89)
    assert result["status"] == "PASS"
    assert result["topics_completed"] == 12
    assert result["training_authorized"] is False
    assert result["experiments_executed"] is False

    portfolio = json.loads((Path(tmp_path) / "portfolio_manifest.json").read_text())
    assert portfolio["expected_topic_count"] == 12
    assert portfolio["expected_product_count"] == 6
    assert portfolio["novelty_cleared"] is False

    for code in ("C01", "C02", "S01", "S02", "H01", "H02",
                 "N01", "N02", "V01", "V02", "M01", "M02"):
        folder = Path(tmp_path) / code
        manifest = json.loads((folder / "manifest.json").read_text())
        assert (folder / "synthetic_records.jsonl").exists()
        assert manifest["structural_validation"]["status"] == "PASS"
        assert manifest["semantic_validation"]["status"] == "PASS"
        assert manifest["frozen_split"]["split_leakage_check"] == "PASS"
        assert manifest["training_authorized"] is False
        assert manifest["experiments_executed"] is False


@pytest.mark.parametrize("kwargs", [
    {"records_per_topic": 2},
    {"records_per_topic": True},
    {"seed": True},
])
def test_portfolio_rejects_invalid_parameters(tmp_path, kwargs):
    with pytest.raises(ValueError):
        build_section1_synthetic_portfolio(tmp_path, **kwargs)


def test_portfolio_reproducible_for_same_seed_and_configuration(tmp_path):
    first = build_section1_synthetic_portfolio(tmp_path / "a", records_per_topic=6, seed=123)
    second = build_section1_synthetic_portfolio(tmp_path / "b", records_per_topic=6, seed=123)
    assert first["portfolio_manifest_sha256"] == second["portfolio_manifest_sha256"]
