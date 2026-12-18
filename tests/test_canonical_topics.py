from pui89_core.topics import TOPICS, get_topic

def test_canonical_portfolio_has_eleven_active_topics():
    assert len(TOPICS) == 11

def test_h01_uses_household_activity_and_appliance_state_scope():
    h01 = get_topic("H01")
    assert h01.product == "AI HOME"
    assert h01.title == "Adaptive Household Activity and Appliance-State Estimation"
    assert h01.target == "activity_and_appliance_state"
    assert "appliance state-machine transitions" in h01.label_source
