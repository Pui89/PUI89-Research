"""Regression tests for canonical evidence-stage governance."""
from research_tools.pui89_governance_guard import STAGES, normalize_stage


def test_evidence_stages_match_canonical_lifecycle():
    assert STAGES == [
        "PROPOSED", "DISCOVERED", "SCREENED", "RIGHTS_APPROVED",
        "IMPLEMENTED", "TRAINED", "TESTED", "VALIDATED",
    ]


def test_legacy_approved_stage_normalizes_to_rights_approved():
    assert normalize_stage("APPROVED") == "RIGHTS_APPROVED"
    assert normalize_stage("RIGHTS_APPROVED") == "RIGHTS_APPROVED"


def test_unknown_evidence_stage_is_not_normalized():
    assert normalize_stage("CLEARED") == "CLEARED"
