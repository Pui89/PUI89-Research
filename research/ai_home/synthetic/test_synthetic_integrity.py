"""Integrity checks for the AI HOME toy synthetic generator.

These tests validate file-level reproducibility only. They do not establish
physical realism, metric depth, 3D reconstruction, or H02 novelty.
"""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from generate_synthetic_home_sequence import generate


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


class SyntheticIntegrityTests(unittest.TestCase):
    def test_all_manifest_hashes_recompute(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run"
            generate(out, frames=4, width=64, height=48)
            manifest = json.loads((out / "sha256_manifest.json").read_text())
            self.assertTrue(manifest)
            for relative_path, expected in manifest.items():
                artifact = out / relative_path
                self.assertTrue(artifact.is_file(), relative_path)
                self.assertEqual(sha256(artifact), expected, relative_path)

    def test_image_headers_match_declared_dimensions(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run"
            generate(out, frames=3, width=64, height=48)
            for path in sorted((out / "frames").glob("*.ppm")):
                header = path.read_bytes().split(b"\n", 3)
                self.assertEqual(header[0], b"P6")
                self.assertEqual(header[1], b"64 48")
                self.assertEqual(header[2], b"255")
            for path in sorted((out / "ground_truth").glob("*.pgm")):
                header = path.read_bytes().split(b"\n", 3)
                self.assertEqual(header[0], b"P5")
                self.assertEqual(header[1], b"64 48")
                self.assertEqual(header[2], b"255")

    def test_identical_parameters_produce_identical_artifact_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "first"
            second = Path(tmp) / "second"
            generate(first, frames=4, width=64, height=48, seed=89)
            generate(second, frames=4, width=64, height=48, seed=89)
            first_files = sorted(p.relative_to(first) for p in first.rglob("*") if p.is_file())
            second_files = sorted(p.relative_to(second) for p in second.rglob("*") if p.is_file())
            self.assertEqual(first_files, second_files)
            for relative in first_files:
                self.assertEqual((first / relative).read_bytes(),
                                 (second / relative).read_bytes(), str(relative))


if __name__ == "__main__":
    unittest.main()
