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


def test_fast_track_evidence_screen_fails_closed_for_missing_evidence():
    import json
    from tools.shared_ai_core.screen_fast_track import screen_portfolio

    root = Path(__file__).resolve().parents[1]
    portfolio = json.loads(
        (root / "tools" / "shared_ai_core" / "portfolio_12x6.json").read_text(encoding="utf-8")
    )
    report = screen_portfolio(portfolio, {"workstreams": {}}, workers=12)
    assert report["workstreams_screened"] == 72
    assert report["status_counts"]["SCREENED_BLOCKED_MISSING_EVIDENCE"] == 12
    assert report["status_counts"]["ADAPTATION_REVIEW_REQUIRED"] == 60
    assert all(item["training_authorized"] is False for item in report["results"])
    assert all(item["dataset_download_authorized"] is False for item in report["results"])


def test_fast_track_evidence_references_do_not_bypass_adaptation_or_training_gates():
    import json
    from tools.shared_ai_core.fast_track_coordinator import REQUIRED_EXECUTION_GATES
    from tools.shared_ai_core.screen_fast_track import screen_portfolio

    root = Path(__file__).resolve().parents[1]
    portfolio = json.loads(
        (root / "tools" / "shared_ai_core" / "portfolio_12x6.json").read_text(encoding="utf-8")
    )
    manifest = {"workstreams": {}}
    for item in portfolio["workstreams"]:
        wid = f"WS-{portfolio['workstreams'].index(item)+1:02d}-{item['topic_id']}"
        manifest["workstreams"][wid] = {
            "approvals": {gate: True for gate in REQUIRED_EXECUTION_GATES},
            "evidence_refs": {gate: f"test-evidence:{gate}" for gate in REQUIRED_EXECUTION_GATES},
        }
    report = screen_portfolio(portfolio, manifest, workers=12)
    primary = [x for x in report["results"] if x["lane"] == "PRIMARY_FAST_TRACK"]
    adaptation = [x for x in report["results"] if x["lane"] == "ADAPTATION_GATE"]
    assert len(primary) == 12 and len(adaptation) == 60
    assert all(x["status"] == "MANIFEST_COMPLETE_REQUIRES_INDEPENDENT_VERIFICATION" for x in primary)
    assert all(x["status"] == "ADAPTATION_REVIEW_REQUIRED" for x in adaptation)
    assert all(x["training_authorized"] is False for x in report["results"])
    assert all(x["dataset_download_authorized"] is False for x in report["results"])


def test_mobile_assistant_product_identity_is_canonical_across_portfolio_manifests():
    assert "AI-Mobile-Assistant-Robot" in PRODUCTS
    assert "AI NOMAD" not in PRODUCTS
    assert TOPIC_PRODUCTS["N01"] == "AI-Mobile-Assistant-Robot"
    assert TOPIC_PRODUCTS["N02"] == "AI-Mobile-Assistant-Robot"

    root = Path(__file__).resolve().parents[1]
    portfolio = json.loads(
        (root / "tools" / "shared_ai_core" / "portfolio_12x6.json").read_text(encoding="utf-8")
    )
    assert "AI-Mobile-Assistant-Robot" in portfolio["products"]
    assert "AI NOMAD" not in portfolio["products"]
    owner_rows = [row for row in portfolio["workstreams"] if row["topic_id"] in {"N01", "N02"}]
    assert len(owner_rows) == 12
    assert all(row["topic_owner_product"] == "AI-Mobile-Assistant-Robot" for row in owner_rows)

    legacy_portfolio = json.loads(
        (root / "research" / "pui89_6_product_12_topic_portfolio.json").read_text(encoding="utf-8")
    )
    assert any(p["name"] == "AI-Mobile-Assistant-Robot" for p in legacy_portfolio["products"])
    assert not any(p["name"] == "AI NOMAD" for p in legacy_portfolio["products"])

def test_fast_track_coordinator_uses_canonical_mobile_assistant_name():
    from tools.shared_ai_core.fast_track_coordinator import CANONICAL_PRODUCTS
    assert "AI-Mobile-Assistant-Robot" in CANONICAL_PRODUCTS
    assert "AI NOMAD" not in CANONICAL_PRODUCTS
