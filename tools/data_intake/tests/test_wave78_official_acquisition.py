import hashlib
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import urlparse

SCRIPT = Path(__file__).resolve().parents[1] / "run_wave78_official_acquisition.py"
SPEC = importlib.util.spec_from_file_location("wave78", SCRIPT)
wave78 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(wave78)


class FakeResponse:
    def __init__(self, payload, url="https://zenodo.org/api/records/7457983/files/WE3DS.zip/content"):
        self.payload = payload
        self.offset = 0
        self.url = url
        self.status = 200

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def geturl(self):
        return self.url

    def read(self, size=-1):
        if self.offset >= len(self.payload):
            return b""
        if size < 0:
            size = len(self.payload)
        chunk = self.payload[self.offset:self.offset + size]
        self.offset += len(chunk)
        return chunk


class Wave78Tests(unittest.TestCase):
    def test_zenodo_probe_requires_cc_by_and_exact_file(self):
        record = {
            "metadata": {"license": {"id": "CC-BY-4.0"}},
            "files": [{
                "key": "WE3DS.zip", "size": 12,
                "checksum": "md5:" + hashlib.md5(b"archive-bytes").hexdigest(),
                "links": {"content": "https://zenodo.org/api/records/7457983/files/WE3DS.zip/content"},
            }],
        }
        with patch.object(wave78, "request_json", return_value=record):
            item = wave78.probe_we3ds()
        self.assertEqual(item["candidate_id"], "W78-002")
        self.assertEqual(item["license"], "CC-BY-4.0")
        self.assertFalse(item["training_authorized"])

    def test_download_quarantines_and_writes_hash_receipt(self):
        payload = b"PK\x03\x04sample-archive"
        item = {
            "candidate_id": "W78-002",
            "name": "WE3DS",
            "source_url": "https://zenodo.org/records/7457983",
            "api_url": "https://zenodo.org/api/records/7457983",
            "version": "v1",
            "license": "CC-BY-4.0",
            "capture_country": "Austria",
            "size_bytes": len(payload),
            "expected_md5": hashlib.md5(payload).hexdigest(),
            "download_url": "https://zenodo.org/api/records/7457983/files/WE3DS.zip/content",
            "file_name": "WE3DS.zip",
            "download_authorized_by_wave74": True,
            "training_authorized": False,
        }
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(wave78.urllib.request, "urlopen", return_value=FakeResponse(payload)):
                receipt = wave78.download_one(item, Path(tmp), 1024)
            self.assertEqual(receipt["sha256"], hashlib.sha256(payload).hexdigest())
            self.assertEqual(receipt["downloaded_status"], "QUARANTINED_NOT_CLEARED")
            self.assertFalse(receipt["training_authorized"])
            self.assertTrue((Path(tmp) / "WE3DS.zip").is_file())
            self.assertTrue((Path(tmp) / "WE3DS.zip.pui89-receipt.json").is_file())

    def test_download_rejects_noncommercial_license(self):
        item = {
            "candidate_id": "W78-002", "license": "CC-BY-NC-4.0",
            "download_authorized_by_wave74": True, "capture_country": "Austria",
            "size_bytes": 1, "file_name": "x.zip",
            "download_url": "https://zenodo.org/api/records/7457983/files/x.zip/content",
        }
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(wave78.IntakeBlocked):
                wave78.download_one(item, Path(tmp), 100)


if __name__ == "__main__":
    unittest.main()
