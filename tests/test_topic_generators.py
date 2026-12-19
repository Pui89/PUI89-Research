import pytest

from pui89_core.topic_generators import TOPIC_PRODUCTS, generate_topic_records


EXPECTED_CODES = {
    "C01", "C02", "S01", "S02", "H01", "H02",
    "N01", "N02", "V01", "V02", "M01", "M02",
}


def test_generator_allowlist_matches_proposed_12_topic_portfolio():
    assert set(TOPIC_PRODUCTS) == EXPECTED_CODES
    assert len(TOPIC_PRODUCTS) == 12
    assert TOPIC_PRODUCTS["N02"] == "AI NOMAD"


def test_legacy_generator_fails_closed_for_all_portfolio_topics():
    for code in TOPIC_PRODUCTS:
        with pytest.raises(RuntimeError, match="disabled"):
            generate_topic_records(code, 1)


def test_unknown_topic_is_rejected():
    with pytest.raises(ValueError, match="Unknown"):
        generate_topic_records("X99", 1)
