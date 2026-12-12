import importlib.util,json,pathlib,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(path,name):
 s=importlib.util.spec_from_file_location(name,ROOT/path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
validator=load("tools/data_intake/validate_annotations.py","annotation_validator")
SCHEMA=ROOT/"docs/ai-training/PUI89_P01_P12_ANNOTATION_SCHEMAS_V1.0.json"
class P01P12SchemaTests(unittest.TestCase):
 def test_schema_loads_as_twelve_workstream_tasks(self):
  schema=validator.load_schema(SCHEMA)
  self.assertIn("P01",schema["tasks"]);self.assertIn("P12",schema["tasks"])
  self.assertIn("coconut_four_stage_maturity",schema["tasks"])
 def test_common_provenance_is_required(self):
  schema=validator.load_schema(SCHEMA)
  row={"asset_id":"asset-1","task":"P01","label":"yellow"}
  errors=validator.validate_record(row,schema,1)
  self.assertIn("MISSING_PROVENANCE_FIELD",{e["code"] for e in errors})
 def test_p01_valid_with_provenance(self):
  schema=validator.load_schema(SCHEMA)
  row={"asset_id":"asset-1","task":"P01","label":"yellow","sample_id":"s1",
       "product_id":"coconut-harvest-ai","workstream_id":"P01","source_asset_id":"asset-1",
       "capture_group_id":"orchard-1-session-1","capture_timestamp":None,
       "source_country":"Thailand","rights_record_id":"rights-1","annotation_version":"1.0.0",
       "annotator_id":"ann-01","review_status":"single_review","uncertainty":0.1,"split":"train"}
  self.assertEqual(validator.validate_record(row,schema,1),[])
 def test_p02_requires_calibration_reference(self):
  schema=validator.load_schema(SCHEMA)
  row={"asset_id":"asset-2","task":"P02","label":"bunch","sample_id":"s2",
       "product_id":"coconut-harvest-ai","workstream_id":"P02","source_asset_id":"asset-2",
       "capture_group_id":"orchard-1-session-2","capture_timestamp":"2026-12-12T00:00:00Z",
       "source_country":"Thailand","rights_record_id":"rights-2","annotation_version":"1.0.0",
       "annotator_id":"ann-01","review_status":"single_review","split":"train"}
  self.assertIn("CALIBRATION_REFERENCE_REQUIRED",{e["code"] for e in validator.validate_record(row,schema,1)})
if __name__=="__main__":unittest.main()
