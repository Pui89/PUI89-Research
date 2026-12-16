import json
import tempfile
import unittest
from pathlib import Path

from tools.shared_ai_core.synthetic_vertical_slice import generate, validate


class SyntheticVerticalSliceTests(unittest.TestCase):
    def test_generate_and_validate_multimodal_sequence(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dataset"
            generated = generate(out, frames=4, seed=89, width=64, height=48)
            self.assertEqual(generated["status"], "GENERATED")
            report = validate(out)
            self.assertEqual(report["status"], "PASS", report["errors"])
            self.assertEqual(report["frame_count"], 4)
            self.assertFalse(report["training_authorized"])
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual({r["modality"] for r in manifest["files"]},
                             {"scene_geometry", "rgb_frame", "depth_map", "lidar_points",
                              "deterministic_ground_truth", "imu_signals"})

    def test_generation_is_reproducible_except_creation_timestamp(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a", Path(tmp) / "b"
            generate(a, frames=3, seed=7, width=48, height=48)
            generate(b, frames=3, seed=7, width=48, height=48)
            for rel in ("labels/ground_truth.jsonl", "imu/signals.jsonl",
                        "scenes/scene_0000.json", "rgb/frame_0000.ppm",
                        "depth/depth_0000.pgm", "lidar/points_0000.csv"):
                self.assertEqual((a / rel).read_bytes(), (b / rel).read_bytes())

    def test_tampered_label_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dataset"
            generate(out, frames=2)
            label_path = out / "labels" / "ground_truth.jsonl"
            rows = [json.loads(line) for line in label_path.read_text().splitlines()]
            rows[0]["bbox_xyxy_px"] = [0, 0, 1, 1]
            label_path.write_text("".join(json.dumps(row) + "\n" for row in rows))
            report = validate(out)
            self.assertEqual(report["status"], "BLOCKED")
            self.assertTrue(any("sha256_mismatch" in e for e in report["errors"]))

    def test_unknown_external_or_pseudo_label_claim_is_not_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dataset"
            generate(out, frames=1)
            manifest_path = out / "manifest.json"
            manifest = json.loads(manifest_path.read_text())
            manifest["ground_truth"]["pseudo_labels"] = True
            manifest_path.write_text(json.dumps(manifest))
            report = validate(out)
            self.assertEqual(report["status"], "BLOCKED")
            self.assertIn("ground_truth_policy_mismatch", report["errors"])

    def test_refuses_to_overwrite_nonempty_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "dataset"
            out.mkdir()
            (out / "keep.txt").write_text("keep")
            with self.assertRaises(FileExistsError):
                generate(out)


if __name__ == "__main__":
    unittest.main()
