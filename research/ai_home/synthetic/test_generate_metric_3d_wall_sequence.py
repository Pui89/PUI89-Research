import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from generate_metric_3d_wall_sequence import generate


def digest(path):
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


class Metric3DRendererTests(unittest.TestCase):
    def test_depth_is_nonconstant_metric_uint16_and_hashes_recompute(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "scene"
            result = generate(out, frames=4, width=64, height=48)
            self.assertEqual(result["frames"], 4)
            manifest = json.loads((out / "sha256_manifest.json").read_text())
            for rel, expected in manifest.items():
                self.assertEqual(digest(out / rel), expected)
            depth = out / "ground_truth/frame_00000_depth_mm.pgm"
            raw = depth.read_bytes().split(b"\n", 3)
            self.assertEqual(raw[0], b"P5")
            self.assertEqual(raw[1], b"64 48")
            self.assertEqual(raw[2], b"65535")
            values = [int.from_bytes(raw[3][i:i+2], "big")
                      for i in range(0, len(raw[3]), 2)]
            valid = [v for v in values if v > 0]
            self.assertTrue(valid)
            self.assertGreater(len(set(valid)), 1)
            self.assertTrue(all(v < 10000 for v in valid))

    def test_camera_moves_and_ground_truth_is_geometry_derived(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "scene"
            generate(out, frames=4, width=64, height=48)
            rows = [json.loads(x) for x in (out / "manifest.jsonl").read_text().splitlines()]
            self.assertNotEqual(rows[0]["camera"]["camera_to_world"],
                                rows[-1]["camera"]["camera_to_world"])
            self.assertEqual(rows[-1]["ground_truth"]["depth"]["source"],
                             "RAY_PLANE_INTERSECTION")
            self.assertEqual(rows[-1]["ground_truth"]["biological_mould"]["state"],
                             "UNKNOWN")

    def test_invalid_dimensions_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                generate(Path(tmp) / "bad", frames=1, width=64, height=64)


if __name__ == "__main__":
    unittest.main()
