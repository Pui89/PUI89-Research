import json
import tempfile
from pathlib import Path

from research_tools.run_portfolio_72_workstreams import (
    PRODUCTS,
    TOPIC_PRODUCTS,
    build_workstream_registry,
    run,
    validate_registry,
)


def test_registry_is_exactly_six_products_by_twelve_topics():
    rows = build_workstream_registry()
    validate_registry(rows)
    assert len(PRODUCTS) == 6
    assert len(TOPIC_PRODUCTS) == 12
    assert len(rows) == 72
    assert len({row["workstream_id"] for row in rows}) == 72
    assert sum(row["lane"] == "PRIMARY_FAST_TRACK" for row in rows) == 12
    assert sum(row["lane"] == "ADAPTATION_REVIEW" for row in rows) == 60


def test_primary_lanes_follow_canonical_topic_owner():
    for row in build_workstream_registry():
        if row["lane"] == "PRIMARY_FAST_TRACK":
            assert row["product"] == TOPIC_PRODUCTS[row["topic_id"]]
            assert row["status"] == "READY_FOR_TOPIC_PIPELINE"
        else:
            assert row["status"] == "HOLD_ADAPTATION_APPROVAL"


def test_plan_only_writes_machine_readable_report_without_claiming_execution():
    with tempfile.TemporaryDirectory() as directory:
        report = run(Path(directory) / "portfolio", 120, 8901, 12, 60, False)
        path = Path(directory) / "portfolio" / "portfolio_72_workstreams.json"
        loaded = json.loads(path.read_text(encoding="utf-8"))
        assert loaded["workstream_count"] == 72
        assert loaded["execution_mode"] == "PLAN_ONLY"
        assert loaded["evidence_status"] == "PORTFOLIO_PLAN_ONLY_NOT_EXECUTED"
        assert all(row["dataset_path"] is None for row in loaded["workstreams"])
        assert loaded["policy"]["training_authorized"] is False
        assert report["lane_counts"] == {"PRIMARY_FAST_TRACK": 12, "ADAPTATION_REVIEW": 60}


def test_duplicate_or_missing_workstream_is_rejected():
    rows = build_workstream_registry()
    with __import__("pytest").raises(ValueError):
        validate_registry(rows[:-1])


def test_fast_track_blueprint_accepts_canonical_portfolio_product_names():
    from tools.shared_ai_core.fast_track_coordinator import build_execution_blueprint

    root = Path(__file__).resolve().parents[1]
    portfolio = json.loads(
        (root / "tools" / "shared_ai_core" / "portfolio_12x6.json").read_text(encoding="utf-8")
    )
    plan = build_execution_blueprint(portfolio, max_workers=12)
    assert plan["products"] == 6
    assert plan["topics"] == 12
    assert plan["workstreams"] == 72
    assert plan["lanes"]["PRIMARY_FAST_TRACK"] == 12
    assert plan["lanes"]["ADAPTATION_GATE"] == 60
