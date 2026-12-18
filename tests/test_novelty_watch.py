import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from research_tools.novelty_watch import load_seen, normalize, run


class NoveltyWatcherTests(unittest.TestCase):
    def test_normalize_records_model_metadata_without_approving_it(self):
        row = normalize({
            "modelId": "example/model", "lastModified": "2026-12-19T00:00:00Z",
            "sha": "abc123", "pipeline_tag": "image-classification",
            "tags": ["pytorch"],
        }, "agriculture vision")
        self.assertEqual(row["model_id"], "example/model")
        self.assertEqual(row["revision"], "abc123")
        self.assertEqual(row["review_status"], "REVIEW_REQUIRED")
        self.assertEqual(row["discovery_status"], "DISCOVERED")

    def test_run_tracks_first_seen_and_writes_report(self):
        fake = [{"modelId": "example/model", "lastModified": "2026-12-19T00:00:00Z",
                 "sha": "abc123", "tags": []}]
        with tempfile.TemporaryDirectory() as tmp:
            with patch("research_tools.novelty_watch.fetch_models", return_value=fake):
                result = run(Path(tmp), ["robot navigation"], 5)
            report = json.loads(Path(result["latest_path"]).read_text(encoding="utf-8"))
            self.assertEqual(report["models_returned"], 1)
            self.assertEqual(report["models"][0]["discovery_status"], "NEW_TO_PUI89_WATCH")
            self.assertTrue((Path(tmp) / "model_first_seen.json").exists())

    def test_load_seen_handles_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(load_seen(Path(tmp) / "missing.json"), {})


if __name__ == "__main__":
    unittest.main()
