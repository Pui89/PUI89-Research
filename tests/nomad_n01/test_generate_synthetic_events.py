import csv
import json
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "nomad_n01"))
from generate_synthetic_events import generate, sha256_file

class GeneratorTests(unittest.TestCase):
    def test_seed_reproducibility(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            ma = generate(Path(a), episodes=6, seed=123, sample_rate_hz=20)
            mb = generate(Path(b), episodes=6, seed=123, sample_rate_hz=20)
            self.assertEqual(ma["split_by_episode"], mb["split_by_episode"])
            hashes_a = {Path(x["path"]).name: x["sha256"] for x in ma["files"]}
            hashes_b = {Path(x["path"]).name: x["sha256"] for x in mb["files"]}
            self.assertEqual(hashes_a, hashes_b)

    def test_split_has_no_episode_leakage(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = generate(Path(tmp), episodes=10, seed=7, sample_rate_hz=20)
            seen = {}
            for episode, split in manifest["split_by_episode"].items():
                self.assertNotIn(episode, seen)
                seen[episode] = split
            self.assertEqual(set(seen), {f"n01-{i:05d}" for i in range(10)})
            self.assertEqual(set(seen.values()), {"train", "validation", "test"})

    def test_labels_and_row_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = generate(Path(tmp), episodes=3, seed=9, sample_rate_hz=20)
            path = Path(tmp) / "episodes" / "n01-00000.csv"
            with path.open(encoding="utf-8", newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 280)
            labels = {row["event_label"] for row in rows}
            self.assertTrue({"IDLE", "LIFT", "TILT", "PULL_OR_ROLL", "SET_DOWN", "IMPACT"} <= labels)
            self.assertTrue(labels <= set(manifest["labels"]))

    def test_manifest_hashes_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = generate(Path(tmp), episodes=3, sample_rate_hz=20)
            for item in manifest["files"]:
                self.assertEqual(sha256_file(Path(tmp) / item["path"]), item["sha256"])

    def test_invalid_episode_count_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                generate(Path(tmp), episodes=2)

if __name__ == "__main__":
    unittest.main()
