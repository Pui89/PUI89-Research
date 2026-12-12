import csv,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/"tools"/"intake"))
from validate_dataset_admission_ledger import validate
LEDGER=ROOT/"datasets"/"intake-manifests"/"PUI89_WAVE74_DATASET_ADMISSION_LEDGER_2026-12-13.csv"
class DatasetAdmissionLedgerTests(unittest.TestCase):
 def setUp(self):
  with LEDGER.open(encoding="utf-8-sig",newline="") as f:
   rd=csv.DictReader(f);self.fields=rd.fieldnames;self.rows=list(rd)
 def check_mutation(self,mutate,fragment):
  rows=[dict(r) for r in self.rows];mutate(rows)
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"ledger.csv"
   with p.open("w",encoding="utf-8",newline="") as f:
    w=csv.DictWriter(f,fieldnames=self.fields);w.writeheader();w.writerows(rows)
   errors=validate(p)
  self.assertTrue(any(fragment in e for e in errors),errors)
 def test_current_wave74_ledger_passes(self):self.assertEqual(validate(LEDGER),[])
 def test_every_source_remains_training_closed(self):self.assertTrue(all(r["training_authorized"]=="NO" for r in self.rows))
 def test_rejected_source_cannot_be_downloaded(self):self.check_mutation(lambda r:r[4].update(download_authorized="YES"),"rejected source cannot authorize download")
 def test_conditional_source_cannot_be_downloaded(self):self.check_mutation(lambda r:r[2].update(download_authorized="YES"),"conditional source cannot authorize download")
 def test_china_linked_source_cannot_be_admitted(self):self.check_mutation(lambda r:r[0].update(origin_capture_country="China"),"China-linked")
 def test_unknown_country_fails_closed_for_pass(self):self.check_mutation(lambda r:r[0].update(origin_capture_country="Unknown"),"unresolved; PASS admission is prohibited")
 def test_sequence_level_country_confirmation_blocks_pass(self):
  def mutate(rows):
   rows[2]["decision"]="PASS_FOR_NO_COST_ACQUISITION";rows[2]["download_authorized"]="YES"
  self.check_mutation(mutate,"unresolved; PASS admission is prohibited")
 def test_country_list_without_sequence_provenance_blocks_pass(self):
  def mutate(rows):
   rows[3]["decision"]="PASS_FOR_NO_COST_ACQUISITION";rows[3]["download_authorized"]="YES"
  self.check_mutation(mutate,"unresolved; PASS admission is prohibited")
 def test_duplicate_source_id_is_rejected(self):self.check_mutation(lambda r:r[1].update(source_id=r[0]["source_id"]),"source_id blank or duplicated")
 def test_source_level_training_yes_is_always_rejected(self):self.check_mutation(lambda r:r[0].update(training_authorized="YES"),"must never authorize training")
 def test_pass_source_without_download_permission_is_rejected(self):self.check_mutation(lambda r:r[0].update(download_authorized="NO"),"PASS source must explicitly authorize acquisition")
if __name__=="__main__":unittest.main()
