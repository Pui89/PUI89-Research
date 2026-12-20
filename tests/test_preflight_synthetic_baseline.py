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
                                 "human_annotation": False, "manual_label_correction": False,\n                                 "pseudo_label": False,\n                                 "ai_prediction_used_as_ground_truth": False},
            })
        payload = "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows).encode()
        filename = f"{code}.jsonl"
        (root / filename).write_bytes(payload)
        topics[code] = {"path": filename, "record_count": len(rows),
                        "sha256_jsonl": hashlib.sha256(payload).hexdigest()}
    (root / "manifest.json").write_text(json.dumps({
        "topics": topics,
        "training_authorized": False,
        "label_policy": {
            "human_annotation": False,
            "manual_label_correction": False,
            "ai_pseudo_labels": False,
            "unsupported_ground_truth": "UNKNOWN",
        },
    }), encoding="utf-8")


def rewrite_topic(root, code, mutate):
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    path = root / f"{code}.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    mutate(rows)
    encoded = "".join(json.dumps(item, sort_keys=True) + "\\n" for item in rows).encode()
    path.write_bytes(encoded)
    manifest["topics"][code]["sha256_jsonl"] = hashlib.sha256(encoded).hexdigest()
    (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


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



def test_preflight_rejects_ai_pseudo_label_flag(tmp_path):
    data = tmp_path / "data"
    make_dataset(data)
    manifest = json.loads((data / "manifest.json").read_text(encoding="utf-8"))
    payload = (data / "C01.jsonl").read_text(encoding="utf-8")
    row = json.loads(payload.splitlines()[0])
    row["ground_truth"]["ai_prediction_used_as_ground_truth"] = True
    rows = [row] + [json.loads(line) for line in payload.splitlines()[1:]]
    encoded = "".join(json.dumps(item, sort_keys=True) + "\n" for item in rows).encode()
    (data / "C01.jsonl").write_bytes(encoded)
    manifest["topics"]["C01"]["sha256_jsonl"] = hashlib.sha256(encoded).hexdigest()
    (data / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    report = preflight(data)
    assert report["status"] == "FAIL"
    assert "C01:row_0_forbidden_label_source" in report["problems"]


def test_preflight_rejects_unknown_ground_truth_with_value(tmp_path):
    data = tmp_path / "data"
    make_dataset(data)
    manifest = json.loads((data / "manifest.json").read_text(encoding="utf-8"))
    payload = (data / "C01.jsonl").read_text(encoding="utf-8")
    rows = [json.loads(line) for line in payload.splitlines()]
    rows[0]["ground_truth"]["status"] = "UNKNOWN"
    encoded = "".join(json.dumps(item, sort_keys=True) + "\n" for item in rows).encode()
    (data / "C01.jsonl").write_bytes(encoded)
    manifest["topics"]["C01"]["sha256_jsonl"] = hashlib.sha256(encoded).hexdigest()
    (data / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    report = preflight(data)
    assert report["status"] == "FAIL"
    assert "C01:row_0_unknown_value_not_null" in report["problems"]


def test_preflight_rejects_split_group_leakage(tmp_path):
    data = tmp_path / "data"
    make_dataset(data)
    manifest = json.loads((data / "manifest.json").read_text(encoding="utf-8"))
    payload = (data / "C01.jsonl").read_text(encoding="utf-8")
    rows = [json.loads(line) for line in payload.splitlines()]
    rows[1]["sequence_id"] = rows[0]["sequence_id"]
    encoded = "".join(json.dumps(item, sort_keys=True) + "\n" for item in rows).encode()
    (data / "C01.jsonl").write_bytes(encoded)
    manifest["topics"]["C01"]["sha256_jsonl"] = hashlib.sha256(encoded).hexdigest()
    (data / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    report = preflight(data)
    assert report["status"] == "FAIL"
    assert "C01:scenario_group_split_leakage" in report["problems"]


def test_preflight_rejects_manifest_path_escape(tmp_path):
    data = tmp_path / "data"
    make_dataset(data)
    manifest = json.loads((data / "manifest.json").read_text(encoding="utf-8"))
    manifest["topics"]["C01"]["path"] = "../C01.jsonl"
    (data / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    report = preflight(data)
    assert report["status"] == "FAIL"
    assert "C01:unsafe_or_unexpected_path" in report["problems"]


def test_preflight_rejects_missing_manual_correction_flag(tmp_path):
    data = tmp_path / "data"
    make_dataset(data)
    rewrite_topic(data, "C01", lambda rows: rows[0]["ground_truth"].pop(
        "manual_label_correction"
    ))
    report = preflight(data)
    assert report["status"] == "FAIL"
    assert "C01:row_0_forbidden_label_source" in report["problems"]


def test_preflight_rejects_ai_prediction_used_as_ground_truth(tmp_path):
    data = tmp_path / "data"
    make_dataset(data)
    rewrite_topic(data, "C01", lambda rows: rows[0]["ground_truth"].update(
        ai_prediction_used_as_ground_truth=True
    ))
    report = preflight(data)
    assert report["status"] == "FAIL"
    assert "C01:row_0_forbidden_label_source" in report["problems"]


def test_preflight_rejects_symlink_escape(tmp_path):
    data = tmp_path / "data"
    make_dataset(data)
    outside = tmp_path / "outside.jsonl"
    outside.write_text((data / "C01.jsonl").read_text(encoding="utf-8"), encoding="utf-8")
    (data / "C01.jsonl").unlink()
    try:
        (data / "C01.jsonl").symlink_to(outside)
    except (OSError, NotImplementedError):
        return
    report = preflight(data)
    assert report["status"] == "FAIL"
    assert "C01:path_escapes_dataset_directory" in report["problems"]
