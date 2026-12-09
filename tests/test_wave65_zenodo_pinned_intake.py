from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "tools" / "data_intake" / "download_zenodo_pinned_files.py"
SPEC = importlib.util.spec_from_file_location("zenodo_pinned", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


def fixture_record():
    return {
        "id": 15340287,
        "doi": "10.5281/zenodo.15340287",
        "metadata": {
            "title": "Multi-Domain Dataset for Robots (MDDRobots)",
            "license": {"id": "cc-by-4.0"},
        },
        "files": [{
            "key": "DataSet_RobotPiCamera_RGB_train.zip",
            "size": 100,
            "checksum": "md5:b72462cbac63b97264b3d0eefef177da",
            "links": {"self": "https://zenodo.org/api/records/15340287/files/DataSet_RobotPiCamera_RGB_train.zip"},
        }],
    }


def fixture_row():
    return [{
        "record_id": "15340287",
        "doi": "10.5281/zenodo.15340287",
        "license_id": "cc-by-4.0",
        "file_key": "DataSet_RobotPiCamera_RGB_train.zip",
        "expected_md5": "b72462cbac63b97264b3d0eefef177da",
    }]


class TestPinnedZenodoIntake(unittest.TestCase):
    def test_exact_record_and_license_pass_metadata_preflight(self):
        selected = MODULE.preflight(fixture_record(), fixture_row(), 1)
        self.assertEqual(selected[0]["key"], "DataSet_RobotPiCamera_RGB_train.zip")
        self.assertEqual(selected[0]["size"], 100)

    def test_wrong_record_is_rejected(self):
        record = fixture_record()
        record["doi"] = "10.5281/zenodo.999"
        with self.assertRaises(MODULE.IntakeError):
            MODULE.preflight(record, fixture_row(), 1)

    def test_noncommercial_or_changed_license_is_rejected(self):
        record = fixture_record()
        record["metadata"]["license"]["id"] = "cc-by-nc-4.0"
        with self.assertRaises(MODULE.IntakeError):
            MODULE.preflight(record, fixture_row(), 1)

    def test_publisher_checksum_mismatch_is_rejected(self):
        record = fixture_record()
        record["files"][0]["checksum"] = "md5:00000000000000000000000000000000"
        with self.assertRaises(MODULE.IntakeError):
            MODULE.preflight(record, fixture_row(), 1)

    def test_archive_size_cap_is_enforced(self):
        with self.assertRaises(MODULE.IntakeError):
            MODULE.preflight(fixture_record(), fixture_row(), 0.00000001)

    def test_allowlist_path_traversal_is_rejected(self):
        row = fixture_row()
        row[0]["file_key"] = "../payload.zip"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "allowlist.csv"
            path.write_text(
                "record_id,doi,license_id,file_key,expected_md5\n"
                f'{row[0]["record_id"]},{row[0]["doi"]},{row[0]["license_id"]},{row[0]["file_key"]},{row[0]["expected_md5"]}\n',
                encoding="utf-8",
            )
            with self.assertRaises(MODULE.IntakeError):
                MODULE.load_allowlist(path)


if __name__ == "__main__":
    unittest.main()
