import hashlib
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pui89_core.multimodal_synthetic import TOPIC_PRODUCTS, audit_portfolio, generate_portfolio

def test_multimodal_portfolio_emits_all_modalities_and_owner_scoped_evidence(tmp_path):
    out = tmp_path / "multi"
    manifest = generate_portfolio(out, count=1, seed=19, workers=2, frames_per_scene=3)
    assert manifest["topic_count"] == 12
    assert manifest["product_count"] == 6
    assert manifest["workstream_count"] == 72
    assert set(manifest["topics"]) == set(TOPIC_PRODUCTS)
    mesh_hashes = set()
    for topic, data in manifest["topics"].items():
        assert data["scene_count"] == 1
        scene = data["scenes"][0]
        assert len(scene["frames"]) == 3
        assert len(scene["segmentation_masks"]) == 3
        assert len(scene["depth_maps"]) == 3
        assert len(scene["frame_ground_truth"]) == 3
        assert all((out / p).is_file() for p in scene["frames"])
        assert all((out / p).is_file() for p in scene["segmentation_masks"])
        assert all((out / p).is_file() for p in scene["depth_maps"])
        for mask_path, depth_path, gt in zip(scene["segmentation_masks"], scene["depth_maps"], scene["frame_ground_truth"]):
            mask = (out / mask_path).read_bytes()
            depth = (out / depth_path).read_bytes()
            assert mask.startswith(b"P5\n160 120\n255\n")
            assert depth.startswith(b"P5\n160 120\n255\n")
            assert len(mask.split(b"\n", 3)[3]) == 160 * 120
            assert len(depth.split(b"\n", 3)[3]) == 160 * 120
            assert gt["source"] == "procedural_silhouette_function_and_scene_geometry"
            assert gt["status"] == "KNOWN"
            assert gt["bbox_xyxy"]["visible_pixels"] > 0
        assert (out / scene["mesh"]).is_file()
        mesh_text = (out / scene["mesh"]).read_text()
        mesh_lines = mesh_text.splitlines()
        vertices = [tuple(float(v) for v in line.split()[1:]) for line in mesh_lines if line.startswith("v ")]
        faces = [[int(v) for v in line.split()[1:]] for line in mesh_lines if line.startswith("f ")]
        assert mesh_lines[1] == f"o {topic}_scene"
        mesh_hashes.add(hashlib.sha256(mesh_text.encode()).hexdigest())
        assert len(vertices) >= 8 and len(faces) > 0
        assert all(math.isfinite(v) for vertex in vertices for v in vertex)
        assert all(1 <= idx <= len(vertices) for face in faces for idx in face)
        assert scene["scene_state"]["geometry_profile"]["units"] == "metre"
        assert scene["scene_state"]["sensor_model"]["calibrated"] is False
        assert scene["sensor_model"]["equations"]
        assert (out / scene["sensor_trace"]).is_file()
        rows = [json.loads(line) for line in (out / scene["sensor_trace"]).read_text().splitlines()]
        assert len(rows) == 3
        assert all(row["topic_code"] == topic for row in rows)
        assert all(set(row["channels"]) == set(row["channel_units"]) for row in rows)
        assert all(row["timestamp_s"] == round(i / 10.0, 3) for i, row in enumerate(rows))
        assert all(row["sample_interval_s"] == 0.1 for row in rows)
        assert all(row["model_profile"] == scene["sensor_model"]["model"] for row in rows)
        for row in rows:
            for value in row["channels"].values():
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    assert math.isfinite(value)
        if topic == "C02":
            for row in rows:
                assert row["channels"]["disparity"] > 0
                assert row["channels"]["depth"] > 0
        if topic == "N02":
            for row in rows:
                assert row["channels"]["fan_rpm"] >= 0
                assert row["channels"]["fan_power"] >= 0
                assert 0 <= row["channels"]["battery_state"] <= 100
        if topic == "M02":
            for row in rows:
                assert 0.05 <= row["channels"]["friction_estimate"] <= 1.0
        assert scene["owner_product"] == TOPIC_PRODUCTS[topic]
    assert len(mesh_hashes) == 12, "each topic must emit a distinct geometry profile"
    for product, evidence in manifest["product_evidence"].items():
        assert len(evidence["owned_topics"]) == 2
        assert evidence["cross_product_transfer"] == "HOLD_PRODUCT_SPECIFIC_VALIDATION_REQUIRED"
    assert sum(x["lane"] == "OWNER_EVIDENCE" for x in manifest["workstreams"]) == 12
    assert sum(x["lane"] == "TRANSFER_REVIEW_HOLD" for x in manifest["workstreams"]) == 60
    assert manifest["training_authorized"] is False
    assert manifest["physical_validation"] == "NOT_PERFORMED"
    audit = audit_portfolio(out)
    assert audit["status"] == "PASS", audit["problems"]
    assert audit["topics_checked"] == 12
    assert audit["products_checked"] == 6
    assert audit["workstreams_checked"] == 72

def test_multimodal_generation_is_deterministic(tmp_path):
    a, b = tmp_path / "a", tmp_path / "b"
    ma = generate_portfolio(a, count=1, seed=23, workers=1, frames_per_scene=2)
    mb = generate_portfolio(b, count=1, seed=23, workers=1, frames_per_scene=2)
    # Byte-identical modality files; manifests include identical relative paths and hashes.
    assert ma["files"] == mb["files"]
    for item in ma["files"]:
        assert (a / item["path"]).read_bytes() == (b / item["path"]).read_bytes()

def test_multimodal_generation_refuses_nonempty_output(tmp_path):
    out = tmp_path / "existing"
    out.mkdir()
    (out / "keep.txt").write_text("do not overwrite")
    try:
        generate_portfolio(out, count=1, workers=1)
    except FileExistsError:
        pass
    else:
        raise AssertionError("non-empty output directory must be rejected")
    assert (out / "keep.txt").read_text() == "do not overwrite"


def test_full_12_topic_parallel_sensor_profiles_are_bounded_and_owned(tmp_path):
    out = tmp_path / "parallel12"
    manifest = generate_portfolio(out, count=1, seed=8901, workers=12, frames_per_scene=4)
    assert manifest["execution"]["workers"] == 12
    assert len(manifest["topics"]) == 12
    for topic, data in manifest["topics"].items():
        scene = data["scenes"][0]
        rows = [json.loads(line) for line in (out / scene["sensor_trace"]).read_text().splitlines()]
        assert len(rows) == 4
        assert all(row["topic_code"] == topic for row in rows)
        assert all(row["sample_interval_s"] == 0.1 for row in rows)
        assert all(row["model_profile"] == data["sensor_model"]["model"] for row in rows)
        assert all(set(row["channels"]) == set(data["sensor_channels"]) for row in rows)
    audit = audit_portfolio(out)
    assert audit["status"] == "PASS", audit["problems"]
    assert audit["workstreams_checked"] == 72


def test_mobile_assistant_topics_use_canonical_product_identity():
    assert TOPIC_PRODUCTS["N01"] == "AI-Mobile-Assistant-Robot"
    assert TOPIC_PRODUCTS["N02"] == "AI-Mobile-Assistant-Robot"
