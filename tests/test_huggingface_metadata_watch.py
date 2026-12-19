import unittest
from unittest.mock import patch

from scripts.huggingface_metadata_watch import scan, screen_metadata


class HuggingFaceMetadataWatchTests(unittest.TestCase):
    def test_metadata_screen_never_authorizes_weights_or_training(self):
        row = screen_metadata({
            "id": "facebook/example-model", "sha": "abc123",
            "tags": ["license:apache-2.0"], "gated": False
        }, "vision")
        self.assertEqual(row["revision"], "abc123")
        self.assertFalse(row["weight_download_authorized"])
        self.assertFalse(row["training_authorized"])
        self.assertEqual(row["country_control_review"], "NOT_VERIFIED")

    def test_china_restricted_name_match_is_excluded(self):
        row = screen_metadata({"id": "Qwen/example"}, "vision")
        self.assertEqual(row["metadata_screen"], "EXCLUDE_NAME_MATCH")

    @patch("scripts.huggingface_metadata_watch.time.sleep", return_value=None)
    @patch("scripts.huggingface_metadata_watch.search_models")
    def test_scan_deduplicates_and_records_metadata_only(self, search, _sleep):
        search.return_value = [
            {"id": "facebook/vision-a", "sha": "abc"},
            {"id": "facebook/vision-a", "sha": "abc"},
        ]
        report = scan({"vision": ["test", "test2"]}, limit=2, pause=0)
        self.assertEqual(len(report["results"]["vision"]), 1)
        self.assertFalse(report["weights_downloaded"])
        self.assertFalse(report["inference_run"])
        self.assertFalse(report["training_authorized"])


if __name__ == "__main__":
    unittest.main()
