from __future__ import annotations
import importlib.util, unittest
from pathlib import Path
MODULE_PATH=Path(__file__).parents[1]/"tools"/"data_intake"/"run_mddrobots_quarantine_pipeline.py"
SPEC=importlib.util.spec_from_file_location("mddrobots_pipeline_wave67",MODULE_PATH)
MODULE=importlib.util.module_from_spec(SPEC); assert SPEC and SPEC.loader; SPEC.loader.exec_module(MODULE)
class TestMDDRobotsWave67(unittest.TestCase):
    def test_inspect_only_is_offline_capable(self): self.assertFalse(MODULE.needs_network_preflight(False,True))
    def test_default_mode_runs_metadata_preflight(self): self.assertTrue(MODULE.needs_network_preflight(False,False))
    def test_acquisition_runs_metadata_preflight(self): self.assertTrue(MODULE.needs_network_preflight(True,False))
    def test_combined_mode_runs_metadata_preflight(self): self.assertTrue(MODULE.needs_network_preflight(True,True))
if __name__=="__main__": unittest.main()
