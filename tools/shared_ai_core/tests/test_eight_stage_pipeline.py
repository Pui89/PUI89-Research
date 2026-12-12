import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "eight_stage_pipeline.py"

class EightStagePipelineTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str,args)],capture_output=True,text=True)

    def test_plan_contains_72_workstreams_and_8_stages(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/"matrix.csv"
            r=self.run_cli("plan","--out",out)
            self.assertEqual(r.returncode,0,r.stderr)
            lines=out.read_text().splitlines()
            self.assertEqual(len(lines),73)
            self.assertEqual(len(lines[0].split(",")),12)

    def test_cannot_skip_discover(self):
        with tempfile.TemporaryDirectory() as d:
            state=Path(d)/"state.json"
            self.assertEqual(self.run_cli("init","--workstream","PR01-P01","--state",state).returncode,0)
            ev=Path(d)/"evidence.json"; ev.write_text(json.dumps({"preview_ref":"p","metadata_ref":"m","sample_review":"PASS"}))
            r=self.run_cli("advance","--state",state,"--stage","Preview","--evidence",ev)
            self.assertEqual(r.returncode,3)
            self.assertIn("stage order violation",r.stdout)

    def test_rights_gate_requires_commercial_and_ai_training(self):
        with tempfile.TemporaryDirectory() as d:
            state=Path(d)/"state.json"; self.run_cli("init","--workstream","PR01-P01","--state",state)
            ev=Path(d)/"evidence.json"
            discover={"source_url":"https://example.org/dataset","source_title":"Dataset","source_owner":"Institution","capture_country":"Germany"}
            ev.write_text(json.dumps(discover)); self.assertEqual(self.run_cli("advance","--state",state,"--stage","Discover","--evidence",ev).returncode,0)
            preview={"preview_ref":"sample","metadata_ref":"metadata","sample_review":"PASS"}
            ev.write_text(json.dumps(preview)); self.assertEqual(self.run_cli("advance","--state",state,"--stage","Preview","--evidence",ev).returncode,0)
            rights={"license_id":"CC-BY-4.0","commercial_rights_ref":"rights","ai_training_rights_ref":"ai-rights","rights_reviewer":"reviewer","rights_decision":"PASS","commercial_use":True,"ai_training_use":False,"adaptation_allowed":True}
            ev.write_text(json.dumps(rights)); r=self.run_cli("advance","--state",state,"--stage","Rights Gate","--evidence",ev)
            self.assertEqual(r.returncode,3); self.assertIn("ai_training_use",r.stdout)

if __name__=="__main__": unittest.main()
