from copy import deepcopy

from pui89_core.section1_protocol_registry import PROTOCOLS, validate_protocol_registry


def test_registry_covers_exactly_twelve_topics_and_six_products():
    result = validate_protocol_registry()
    assert result["status"] == "PASS"
    assert result["topic_count_expected"] == 12
    assert result["topic_count_found"] == 12
    assert result["product_count"] == 6
    assert result["training_authorized"] is False
    assert result["experiments_executed"] is False
    assert result["novelty_cleared"] is False


def test_each_topic_has_independent_estimand_and_evidence_contract():
    for code, protocol in PROTOCOLS.items():
        assert protocol["unit"]
        assert protocol["estimand"]
        assert protocol["ground_truth"]
        assert protocol["baselines"]
        assert protocol["ablations"]
        assert protocol["metrics"]
        assert protocol["prohibited_claims"]


def test_registry_fails_closed_on_missing_topic_and_missing_baseline():
    altered = deepcopy(PROTOCOLS)
    del altered["M02"]
    assert validate_protocol_registry(altered)["status"] == "FAIL"

    altered = deepcopy(PROTOCOLS)
    altered["N02"]["baselines"] = []
    result = validate_protocol_registry(altered)
    assert result["status"] == "FAIL"
    assert any("N02" in error and "baselines" in error for error in result["errors"])


def test_registry_rejects_duplicate_metrics_and_wrong_field_types():
    altered = deepcopy(PROTOCOLS)
    altered["C01"]["metrics"].append(altered["C01"]["metrics"][0])
    assert validate_protocol_registry(altered)["status"] == "FAIL"

    altered = deepcopy(PROTOCOLS)
    altered["H01"]["ablations"] = "dropout"
    assert validate_protocol_registry(altered)["status"] == "FAIL"


def test_registry_rejects_empty_scientific_contract_fields():
    altered = deepcopy(PROTOCOLS)
    altered["S01"]["estimand"] = " "
    assert validate_protocol_registry(altered)["status"] == "FAIL"
