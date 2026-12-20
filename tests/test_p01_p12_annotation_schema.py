import importlib.util, json, pathlib, tempfile, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(path,name):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module
validator=load("tools/data_intake/validate_annotations.py","synthetic_gt_validator")
SCHEMA=ROOT/"docs/ai-training/PUI89_CANONICAL_C01_M02_SYNTHETIC_GROUND_TRUTH_SCHEMA_V1.0.json"
class CanonicalSyntheticGroundTruthTests(unittest.TestCase):
    def test_schema_has_exactly_twelve_canonical_topics(self):
        schema=validator.load_schema(SCHEMA)
        self.assertEqual(tuple(x["topic_id"] for x in schema["topics"]),validator.ACTIVE_TOPICS)
    def test_human_and_pseudo_label_fields_are_rejected(self):
        schema=validator.load_schema(SCHEMA)
        row={"topic_id":"C01","annotator_id":"human-1","pseudo_label":"green"}
        codes={e["code"] for e in validator.validate_record(row,schema,1)}
        self.assertIn("FORBIDDEN_LABEL_PROVENANCE_FIELD",codes)
    def test_valid_synthetic_record_passes_structure(self):
        schema=validator.load_schema(SCHEMA)
        row={"sample_id":"s-001","topic_id":"C01","product_id":"coconut-harvest-ai",
             "source_asset_sha256":"a"*64,"generator_or_simulator_version":"1.0.0","seed":7,
             "capture_or_simulation_timestamp":"2026-12-20T00:00:00Z","coordinate_frame":"camera",
             "units":"m","ground_truth_source":"deterministic_synthetic_scene_geometry",
             "ground_truth_rule_version":"1.0.0","split":"train","label":"appearance_group_1"}
        self.assertEqual(validator.validate_record(row,schema,1),[])
    def test_unknown_requires_reason(self):
        schema=validator.load_schema(SCHEMA)
        row={"topic_id":"N02","label":"UNKNOWN"}
        codes={e["code"] for e in validator.validate_record(row,schema,1)}
        self.assertIn("UNKNOWN_REASON_REQUIRED",codes)
if __name__=="__main__": unittest.main()
