from scripts.run_all_topics import (
    encode, fit_encoder, label_for, split_name, train_centroid, predict,
)


def test_scalar_and_nested_ground_truth_labels_are_extracted():
    assert label_for("H01", {"ground_truth": {"status": "KNOWN", "value": "occupied"}}) == "occupied"
    assert label_for("N01", {"ground_truth": {"status": "KNOWN", "value": {"event_type": "impact"}}}) == "impact"
    assert label_for("N01", {"ground_truth": {"status": "UNKNOWN", "value": None}}) is None


def test_record_split_is_deterministic():
    assert split_name("C01-topic-v1-89-000001", 89) == split_name("C01-topic-v1-89-000001", 89)


def test_nearest_centroid_baseline_learns_separable_toy_input():
    rows = []
    for i in range(20):
        label = "low" if i < 10 else "high"
        rows.append({
            "inputs": {"signal": float(i < 10), "mode": label},
            "ground_truth": {"status": "KNOWN", "value": label},
        })
    model = train_centroid(rows, "H01", 7)
    assert model["status"] == "TRAINED_BASELINE"
    assert predict(model, rows[0]) == "low"
    assert predict(model, rows[-1]) == "high"
