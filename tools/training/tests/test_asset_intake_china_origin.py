"""Regression tests for Founder-approved China-origin real-media exception."""
from tools.training.asset_intake_gate import screen_asset_candidate

BASE = {
    "asset_id":"asset-001",
    "source_country":"China",
    "control_country":"United States",
    "beneficial_owner_country":"United States",
    "processing_country":"Germany",
    "access_method":"public_direct_download",
    "access_evidence_ref":"url-proof",
    "provenance_evidence_ref":"origin-proof",
    "source_url":"https://example.org/media.zip",
    "public_access_verified":True,
}

def test_china_origin_media_can_enter_quarantine_screening():
    result=screen_asset_candidate(BASE)
    assert result["status"]=="CONDITIONAL"
    assert result["quarantine_eligible"] is True
    assert result["training_eligible"] is False

def test_china_control_is_rejected():
    item={**BASE,"control_country":"China"}
    result=screen_asset_candidate(item)
    assert result["status"]=="REJECT"
    assert result["quarantine_eligible"] is False

def test_china_beneficial_owner_is_rejected():
    item={**BASE,"beneficial_owner_country":"PRC"}
    assert screen_asset_candidate(item)["status"]=="REJECT"

def test_china_processing_is_rejected():
    item={**BASE,"processing_country":"CN"}
    assert screen_asset_candidate(item)["status"]=="REJECT"
