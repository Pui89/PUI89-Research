import json
from pathlib import Path

import pytest

from pui89_core.section1_portfolio import build_section1_synthetic_portfolio
from pui89_core.section1_experiment_plan import (
    audit_synthetic_portfolio,
    compile_section1_experiment_plan,
)


def test_integrity_audit_and_plan_cover_all_topics_and_products(tmp_path):
    portfolio_dir = tmp_path / "portfolio"
    build_section1_synthetic_portfolio(portfolio_dir, records_per_topic=9, seed=89)
    audit = audit_synthetic_portfolio(portfolio_dir)
    assert audit["status"] == "PASS"
    assert audit["topics_verified"] == 12

    output = tmp_path / "plan.json"
    result = compile_section1_experiment_plan(portfolio_dir, output)
    plan = json.loads(output.read_text())
    assert result["status"] == "PASS"
    assert result["topic_count"] == 12
    assert result["product_count"] == 6
    assert result["planned_baseline_runs"] == sum(len(x["baselines"]) for x in __import__(
        "pui89_core.section1_protocol_registry", fromlist=["PROTOCOLS"]
    ).PROTOCOLS.values())
    assert result["experiments_executed"] is False
    assert plan["execution_status"] == "PLAN_COMPILED_NOT_RUN"
    assert plan["results_available"] is False
    assert all(item["results"] is None for item in plan["topics"].values())


def test_integrity_audit_detects_record_tampering(tmp_path):
    portfolio_dir = tmp_path / "portfolio"
    build_section1_synthetic_portfolio(portfolio_dir, records_per_topic=6, seed=89)
    path = portfolio_dir / "C01" / "synthetic_records.jsonl"
    path.write_text(path.read_text() + "{}\n")
    audit = audit_synthetic_portfolio(portfolio_dir)
    assert audit["status"] == "FAIL"
    assert any("records_sha256_mismatch" in error for error in audit["errors"])


def test_plan_refuses_incomplete_or_tampered_portfolio(tmp_path):
    portfolio_dir = tmp_path / "portfolio"
    build_section1_synthetic_portfolio(portfolio_dir, records_per_topic=6, seed=89)
    (portfolio_dir / "N02" / "manifest.json").unlink()
    with pytest.raises(ValueError, match="integrity audit failed"):
        compile_section1_experiment_plan(portfolio_dir, tmp_path / "plan.json")
