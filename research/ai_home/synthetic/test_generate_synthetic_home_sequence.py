import json
import tempfile
import unittest
from pathlib import Path

from generate_synthetic_home_sequence import generate


class SyntheticGeneratorTests(unittest.TestCase):
    def test_generates_deterministic_frames_and_ground_truth(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run"
            result = generate(out, frames=4, width=64, height=48, seed=89)
            self.assertEqual(result["frames"], 4)
            self.assertEqual(result["video_status"], "NOT_REQUESTED")
            rows = [json.loads(line) for line in (out / "manifest.jsonl").read_text().splitlines()]
            self.assertEqual(len(rows), 4)
            self.assertEqual(rows[0]["provenance"]["source_type"], "SYNTHETIC")
            self.assertEqual(rows[0]["ground_truth"]["vibration"]["state"], "UNKNOWN")
            self.assertEqual(rows[-1]["ground_truth"]["mould_appearance"]["source"], "GEOMETRY")
            for row in rows:
                for artifact in row["artifacts"].values():
                    path = out / artifact["path"]
                    self.assertTrue(path.is_file())
                    self.assertEqual(len(artifact["sha256"]), 64)

    def test_rejects_invalid_dimensions(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                generate(Path(tmp) / "bad", frames=1, width=64, height=64)


if __name__ == "__main__":
    unittest.main()
