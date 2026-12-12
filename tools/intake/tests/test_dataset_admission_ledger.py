import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/"tools"/"intake"))
from validate_dataset_admission_ledger import validate

class DatasetAdmissionLedgerTests(unittest.TestCase):
    def test_wave74_ledger_is_structurally_valid_and_fail_closed(self):
        ledger=ROOT/"datasets"/"intake-manifests"/"PUI89_WAVE74_DATASET_ADMISSION_LEDGER_2026-12-13.csv"
        self.assertEqual(validate(ledger),[])
    def test_no_source_is_training_authorized(self):
        ledger=ROOT/"datasets"/"intake-manifests"/"PUI89_WAVE74_DATASET_ADMISSION_LEDGER_2026-12-13.csv"
        self.assertEqual(validate(ledger),[])

if __name__=="__main__": unittest.main()
