import json
import tempfile
import unittest
from pathlib import Path

from pui89_core.nomad_synthetic_scenes import (
    build_scene_records,
    generate_synthetic_dataset,
    render_scene_svg,
)

class NomadSyntheticScenesTests(unittest.TestCase):
    def test_ground_truth_is_geometry_derived_and_unknown_for_detection(self):
        records = build_scene_records()
        self.assertEqual(len(records), 6)
        for record in records:
            self.assertEqual(record["ground_truth_source"], "DECLARED_SYNTHETIC_SCENE_GEOMETRY")
            self.assertEqual(record["detection_output"], "UNKNOWN")
            self.assertEqual(record["hazard_output"], "UNKNOWN")
            self.assertFalse(record["human_annotation_used"])
            self.assertFalse(record["pseudo_labels_used"])
            for obj in record["objects_gt"]:
                self.assertIn(obj["sector_gt"], {"FRONT", "REAR", "LEFT", "RIGHT"})

    def test_camera_off_is_not_misrepresented_as_no_obstacle(self):
        record = next(r for r in build_scene_records() if r["scene_id"] == "camera_off_front")
        self.assertEqual(record["camera_state"], "PHYSICALLY_OFF_SIMULATED")
        self.assertEqual(len(record["objects_gt"]), 1)
        self.assertEqual(record["detection_output"], "UNKNOWN")

    def test_svg_is_deterministic_and_contains_scene_identity(self):
        record = build_scene_records()[0]
        self.assertEqual(render_scene_svg(record), render_scene_svg(record))
        self.assertIn("camera_on_clear", render_scene_svg(record))

    def test_dataset_manifest_hashes_and_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = generate_synthetic_dataset(tmp)
            manifest = result["manifest"]
            self.assertEqual(manifest["scene_count"], 6)
            for entry in manifest["files"]:
                self.assertTrue((Path(tmp) / entry["image_file"]).is_file())
                self.assertTrue((Path(tmp) / entry["label_file"]).is_file())
                self.assertEqual(len(entry["image_sha256"]), 64)
                self.assertEqual(len(entry["label_sha256"]), 64)
            parsed = json.loads((Path(tmp) / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(parsed["dataset_id"], "PUI89_N02_SYNTHETIC_SCENES_V0_1")

if __name__ == "__main__":
    unittest.main()
