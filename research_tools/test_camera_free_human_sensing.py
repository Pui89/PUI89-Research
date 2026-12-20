import json
import tempfile
import unittest
from pathlib import Path

from camera_free_human_sensing import (
    SCHEMA, audit_dataset, generate_dataset, generate_record
)


class CameraFreeHumanSensingTests(unittest.TestCase):
    def test_deterministic_record(self):
        a = generate_record(89, 1, 2, 3)
        b = generate_record(89, 1, 2, 3)
        self.assertEqual(a, b)
        self.assertEqual(a["schema"], SCHEMA)

    def test_ground_truth_is_geometry_derived_and_image_free(self):
        rec = generate_record(89, 1, 2, 3)
        gt = rec["ground_truth"]
        self.assertGreater(gt["height_m"], 1.4)
        self.assertLess(gt["height_m"], 2.1)
        self.assertFalse(rec["privacy"]["image_or_video_present"])
        self.assertFalse(rec["privacy"]["sex_or_gender_target_present"])
        self.assertEqual(gt["source"], "procedural_geometry_and_declared_simulator_state")

    def test_sensor_streams_present_or_explicitly_dropped(self):
        rec = generate_record(89, 1, 2, 3)
        sensors = rec["sensors"]
        self.assertIn("wifi_csi", sensors)
        self.assertIn("mmwave_proxy", sensors)
        self.assertIn("uwb_proxy", sensors)
        self.assertIsInstance(sensors["wifi_csi"]["subcarrier_iq"], list)

    def test_subject_disjoint_split_across_scenes_and_frames(self):
        a = generate_record(89, 1, 2, 3)
        b = generate_record(89, 1, 7, 4)
        self.assertEqual(a["split"], b["split"])
        c = generate_record(89, 2, 2, 3)
        self.assertNotEqual(a["subject_group"], c["subject_group"])

    def test_generate_and_audit_dataset(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = generate_dataset(Path(tmp), subjects=3, scenes=4, frames=2, seed=89)
            data_path = Path(tmp) / manifest["data_file"]
            audit = audit_dataset(data_path)
            self.assertEqual(audit["records"], 24)
            self.assertEqual(sum(audit["split_counts"].values()), 24)
            self.assertTrue(audit["image_free"])
            self.assertTrue(audit["subject_disjoint"])
            self.assertTrue(audit["ground_truth_provenance_valid"])
            saved = json.loads((Path(tmp) / "manifest.json").read_text())
            self.assertEqual(saved["sha256"], manifest["sha256"])

    def test_invalid_dimensions_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                generate_dataset(Path(tmp), subjects=0, scenes=1, frames=1, seed=89)


if __name__ == "__main__":
    unittest.main()
