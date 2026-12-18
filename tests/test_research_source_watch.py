import importlib.util
import tempfile
import unittest
from contextlib import ExitStack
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

    def test_crossref_normalization(self):
        payload = {"message": {"items": [{
            "DOI": "10.1234/demo", "title": ["Crossref paper"],
            "published": {"date-parts": [[2026, 2, 1]]},
            "container-title": ["Example Journal"],
        }]}}
        with patch.object(watch, "get_json", return_value=payload):
            rows = watch.search_crossref("robotics", 5)
        self.assertEqual(rows[0]["source"], "Crossref")
        self.assertEqual(rows[0]["doi"], "https://doi.org/10.1234/demo")

    def test_datacite_normalization(self):
        payload = {"data": [{"id": "10.5281/demo", "attributes": {
            "doi": "10.5281/demo", "titles": [{"title": "Dataset record"}],
            "publicationYear": 2026, "types": {"resourceTypeGeneral": "Dataset"},
        }}]}
        with patch.object(watch, "get_json", return_value=payload):
            rows = watch.search_datacite("terrain", 5)
        self.assertEqual(rows[0]["source"], "DataCite")
        self.assertEqual(rows[0]["venue"], "Dataset")

    def test_zenodo_normalization(self):
        payload = {"hits": {"hits": [{
            "id": 123, "metadata": {"title": "Zenodo dataset", "publication_date": "2026-01-01",
            "doi": "10.5281/zenodo.123", "license": {"id": "cc-by-4.0"}},
            "links": {"html": "https://zenodo.org/records/123"},
        }]}}
        with patch.object(watch, "get_json", return_value=payload):
            rows = watch.search_zenodo("terrain", 5)
        self.assertEqual(rows[0]["source"], "Zenodo")
        self.assertEqual(rows[0]["record_id"], "123")

    def test_run_deduplicates_and_keeps_rights_unassessed(self):
        paper = [{"source": "OpenAlex", "record_id": "W1", "title": "Paper",
                  "date": "2026-01-01", "doi": None, "url": "W1", "venue": None,
                  "license": None, "license_status": "NOT_ASSESSED", "topic_match_query": "q"}]
        with tempfile.TemporaryDirectory() as tmp, ExitStack() as stack:
            stack.enter_context(patch.object(watch, "search_openalex", return_value=paper))
            stack.enter_context(patch.object(watch, "search_crossref", return_value=[]))
            result = watch.run(Path(tmp), limit=1, source="papers", selected_topics=["C01"], workers=2)
            self.assertEqual(result["records_returned"], 1)
            self.assertEqual(result["requests_attempted"], 4)
            self.assertEqual(result["workers"], 2)
            self.assertEqual(result["successful_searches"], 4)
            import json
            report = json.loads((Path(tmp) / "latest.json").read_text(encoding="utf-8"))
            latest_text = (Path(tmp) / "latest.json").read_text(encoding="utf-8")
            self.assertTrue(latest_text.endswith("\n"))
            self.assertFalse(latest_text.endswith("\\n"))
            self.assertEqual(len(report["search_log"]), 4)
            self.assertTrue(all(item["query"] for item in report["search_log"]))
            self.assertTrue(all(item["endpoint"] for item in report["search_log"]))
            self.assertTrue(all(item["status"] == "SUCCESS" for item in report["search_log"]))
            self.assertTrue((Path(tmp) / "latest.json").exists())
            self.assertTrue((Path(tmp) / "research_source_review_queue.csv").exists())

    def test_all_topic_job_plan_is_bounded_and_complete(self):
        with tempfile.TemporaryDirectory() as tmp, ExitStack() as stack:
            for name in ("search_openalex", "search_crossref", "search_hf_datasets",
                         "search_datacite", "search_zenodo"):
                stack.enter_context(patch.object(watch, name, return_value=[]))
            result = watch.run(Path(tmp), limit=1, source="all", workers=3)
        self.assertEqual(result["requests_attempted"], 110)
        self.assertEqual(result["workers"], 3)
        self.assertEqual(result["errors"], 0)
        self.assertEqual(result["successful_searches"], 110)
        self.assertEqual(len(watch.TOPICS), 11)

    def test_rejects_excessive_worker_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                watch.run(Path(tmp), workers=9)


if __name__ == "__main__":
    unittest.main()
