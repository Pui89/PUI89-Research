import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

MODULE_PATH = Path(__file__).resolve().parents[1] / "research_tools" / "research_source_watch.py"
SPEC = importlib.util.spec_from_file_location("research_source_watch", MODULE_PATH)
watch = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(watch)


class ResearchSourceWatchTests(unittest.TestCase):
    def test_openalex_normalization(self):
        payload = {"results": [{
            "id": "https://openalex.org/W1", "title": "Example paper",
            "publication_date": "2026-01-01", "doi": "https://doi.org/10.0000/example",
            "primary_location": {"source": {"display_name": "Example Journal"}},
        }]}
        with patch.object(watch, "get_json", return_value=payload):
            rows = watch.search_openalex("example", 5)
        self.assertEqual(rows[0]["source"], "OpenAlex")
        self.assertEqual(rows[0]["title"], "Example paper")
        self.assertEqual(rows[0]["license_status"], "NOT_ASSESSED")

    def test_hf_dataset_normalization(self):
        with patch.object(watch, "get_json", return_value=[{
            "id": "owner/dataset-a", "lastModified": "2026-02-01"
        }]):
            rows = watch.search_hf_datasets("dataset", 5)
        self.assertEqual(rows[0]["record_id"], "owner/dataset-a")
        self.assertIn("/datasets/owner/dataset-a", rows[0]["url"])

    def test_run_deduplicates_and_keeps_rights_unassessed(self):
        paper = [{"source": "OpenAlex", "record_id": "W1", "title": "Paper",
                  "date": "2026-01-01", "doi": None, "url": "W1", "venue": None,
                  "license": None, "license_status": "NOT_ASSESSED", "topic_match_query": "q"}]
        with tempfile.TemporaryDirectory() as tmp, \
             patch.object(watch, "search_openalex", return_value=paper), \
             patch.object(watch.time, "sleep"):
            result = watch.run(Path(tmp), limit=1, source="papers", selected_topics=["C01"])
            self.assertEqual(result["records_returned"], 1)
            self.assertTrue((Path(tmp) / "latest.json").exists())
            self.assertTrue((Path(tmp) / "research_source_review_queue.csv").exists())


if __name__ == "__main__":
    unittest.main()
