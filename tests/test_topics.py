from pathlib import Path

from pui89_core.topics import TOPICS, TOPIC_BY_CODE, get_topic


EXPECTED_CODES = {
    "C01", "C02", "S01", "S02", "H01", "H02",
    "N01", "N02", "V01", "V02", "M01", "M02",
}


def test_runtime_registry_contains_all_12_proposed_topics():
    assert len(TOPICS) == 12
    assert set(TOPIC_BY_CODE) == EXPECTED_CODES


def test_n02_is_the_proposed_thermal_nomad_topic():
    topic = get_topic("n02")
    assert topic.product == "AI NOMAD"
    assert "Thermal-Model Residual-Based Detection" in topic.title
    assert topic.target == "thermal_cooling_diagnosis"


def test_unknown_topic_is_rejected():
    import pytest
    with pytest.raises(ValueError):
        get_topic("X99")
