import hashlib
import json

from research_tools.preflight_synthetic_baseline import preflight


def make_dataset(root):
    root.mkdir()
    topics = {}
    codes = {
        "C01": "external_appearance_group", "C02": "3d_harvest_target_localization",
        "S01": "robot_specific_traversability", "S02": "terrain_vibration_vs_robot_anomaly_attribution",
        "H01": "identity_free_occupancy_state", "H02": "multimodal_home_hazard_evidence_state",
        "N01": "luggage_handling_event_reconstruction", "N02": "cooling_degradation_and_energy_aware_control",
        "V01": "temporal_road_hazard_state", "V02": "asynchronous_multimodal_vehicle_risk_evidence",
        "M01": "rider_view_flood_hazard_assessment", "M02": "two_wheel_stability_anomaly_under_sensor_faults",
    }
    for code, target in codes.items():
        rows = []
        for i, split in enumerate(("train", "validation", "test")):
            rows.append({
                "topic_code": code, "data_class": "SYNTHETIC",
                "sequence_id": f"{code}-group-{i}", "split": split,
                "ground_truth": {"target": target, "status": "KNOWN",
                                 "value": "synthetic-value", "source": "deterministic-test",
                                 "human_annotation": False, "pseudo_label": False},
            })
        payload = "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows).encode()
        filename = f"{code}.jsonl"
        (root / filename).write_bytes(payload)
        topics[code] = {"path": filename, "record_count": len(rows),
                        "sha256_jsonl": hashlib.sha256(payload).hexdigest()}
    (root / "manifest.json").write_text(json.dumps({
        "topics": topics, "training_authorized": False
    }), encoding="utf-8")


def test_preflight_holds_training_without_approval(tmp_path):
    data = tmp_path / "data"
    make_dataset(data)
    report = preflight(data)
    assert report["status"] == "HOLD_TRAINING_NOT_AUTHORIZED"
    assert report["records_audited"] == 36
    assert report["training_performed"] is False


def test_preflight_fails_on_hash_tampering(tmp_path):
    data = tmp_path / "data"
    make_dataset(data)
    with (data / "C01.jsonl").open("a", encoding="utf-8") as stream:
        stream.write("{}\n")
    report = preflight(data)
    assert report["status"] == "FAIL"
    assert "C01:sha256_mismatch" in report["problems"]
