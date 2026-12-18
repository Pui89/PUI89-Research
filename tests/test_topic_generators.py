import pytest
from pui89_core.topic_generators import TOPIC_PRODUCTS, generate_topic_records

def test_generator_allowlist_matches_canonical_11_topics():
    assert len(TOPIC_PRODUCTS) == 11
    assert "N02" not in TOPIC_PRODUCTS

def test_legacy_generator_fails_closed_for_active_topics():
    for code in TOPIC_PRODUCTS:
        with pytest.raises(RuntimeError, match="disabled"):
            generate_topic_records(code, 1)

def test_retired_n02_is_rejected_explicitly():
    with pytest.raises(ValueError, match="retired"):
        generate_topic_records("N02", 1)
