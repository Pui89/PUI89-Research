from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "tools" / "data_intake" / "run_mddrobots_quarantine_pipeline.py"
SPEC = importlib.util.spec_from_file_location("mddrobots_pipeline", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class TestMDDRobotsPipeline(unittest.TestCase):
    def test_allowlist_has_four_sequence_splits(self):
        rows = MODULE.load_allowlist()
        self.assertEqual(len(rows), 4)
        self.assertEqual({row["role"] for row in rows}, {"TRAIN_CANDIDATE", "TEST_1", "TEST_2", "TEST_3"})

    def test_allowlist_is_pinned_to_one_record(self):
        rows = MODULE.load_allowlist()
        self.assertEqual({row["record_id"] for row in rows}, {"15340287"})
        self.assertEqual({row["doi"] for row in rows}, {"10.5281/zenodo.15340287"})

    def test_output_inside_repository_is_rejected(self):
        with self.assertRaises(MODULE.PipelineError):
            MODULE.ensure_outside_repo(MODULE.REPO_ROOT / "datasets")

    def test_external_output_path_is_accepted(self):
        with tempfile.TemporaryDirectory() as directory:
            path = MODULE.ensure_outside_repo(Path(directory) / "quarantine")
            self.assertEqual(path.name, "quarantine")

    def test_archive_keys_are_unique_and_flat(self):
        rows = MODULE.load_allowlist()
        keys = [row["file_key"] for row in rows]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertTrue(all(Path(key).name == key for key in keys))


if __name__ == "__main__":
    unittest.main()
