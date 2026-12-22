import tempfile,unittest
from pathlib import Path
import pui89_q1_harness as h
class Tests(unittest.TestCase):
 def test_registry(self): self.assertEqual(set(h.TOPICS),set("C01 C02 S01 S02 H01 H02 N01 N02 V01 V02 M01 M02".split()))
 def test_deterministic_generation(self): self.assertEqual(h.generate("N02",120,2),h.generate("N02",120,2))
 def test_group_split_stable(self): self.assertEqual(h.split("group-x"),h.split("group-x"))
 def test_repeats_stay_in_group(self):
  rows=h.generate("C01",120,4);self.assertEqual(len(rows),480)
  self.assertTrue(all(len({h.split(r["group_id"]) for r in rows if r["group_id"]==g})==1 for g in {r["group_id"] for r in rows}))
 def test_provenance_is_explicit(self):
  for t in h.TOPICS:
   for r in h.generate(t,100,1):
    self.assertEqual(r["gt_method"],"DETERMINISTIC_PROXY_RULE_V1")
    self.assertEqual(r["evidence_type"],"SYNTHETIC_PROXY_NOT_PHYSICS_GROUND_TRUTH")
 def test_all_topics_have_multiple_classes(self):
  for t,(_,_,classes) in h.TOPICS.items():
   labels={r["label"] for r in h.generate(t,600,3)}
   self.assertTrue(labels.issubset(set(classes)));self.assertGreaterEqual(len(labels),2,t)
 def test_export_hashes_and_warning(self):
  with tempfile.TemporaryDirectory() as d:
   m=h.build("N02",Path(d),120,2)
   self.assertEqual(len(m["data_sha256"]),64);self.assertEqual(len(m["split_manifest_sha256"]),64)
   self.assertIn("NOT_PAPER_RESULT",m["status"])
if __name__=="__main__":unittest.main(verbosity=2)
