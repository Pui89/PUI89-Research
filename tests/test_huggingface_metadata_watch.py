import unittest
from unittest.mock import patch
from scripts.huggingface_metadata_watch import scan, screen

class MetadataWatchTests(unittest.TestCase):
 def test_never_authorizes_weights_or_training(self):
  row=screen({"id":"facebook/example","sha":"abc","tags":["license:apache-2.0"]},"vision")
  self.assertEqual(row["revision"],"abc")
  self.assertFalse(row["weights_downloaded"])
  self.assertFalse(row["training_authorized"])
  self.assertEqual(row["country_control"],"NOT_VERIFIED")
 def test_restricted_name_filter(self):
  self.assertEqual(screen({"id":"Qwen/example"},"vision")["name_filter"],"EXCLUDE_NAME_MATCH")
 @patch("scripts.huggingface_metadata_watch.time.sleep",return_value=None)
 @patch("scripts.huggingface_metadata_watch.search_models")
 def test_scan_deduplicates_metadata_only(self,search,_sleep):
  search.return_value=[{"id":"facebook/a","sha":"x"},{"id":"facebook/a","sha":"x"}]
  result=scan({"vision":["a","b"]},limit=2,pause=0)
  self.assertEqual(len(result["results"]["vision"]),1)
  self.assertFalse(result["weights_downloaded"])
  self.assertFalse(result["inference_run"])
if __name__=="__main__": unittest.main()
