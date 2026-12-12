import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/"tools"/"intake"))
from validate_p01_p12_capture_matrix import validate
MATRIX=ROOT/"datasets"/"intake-manifests"/"PUI89_P01_P12_REAL_DATA_CAPTURE_CHECKLIST_2026-12-13.csv"
class P01P12CaptureMatrixTests(unittest.TestCase):
 def test_all_topics_and_products_are_covered(self):self.assertEqual(validate(MATRIX),[])
if __name__=="__main__":unittest.main()
