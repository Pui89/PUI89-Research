import importlib.util, json, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(path,name):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module
validator=load("tools/data_intake/validate_annotations.py","annotation_validator")
SCHEMA=ROOT/"docs/ai-training/PUI89_P01_P12_ANNOTATION_SCHEMAS_V1.0.json"
TOPICS=("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")
class CanonicalTopicAnnotationSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema=validator.load_schema(SCHEMA)
    def test_schema_contains_exactly_twelve_canonical_topics(self):
        self.assertEqual(set(self.schema["tasks"]),set(TOPICS))
    def test_common_policy_prohibits_human_and_pseudo_labels(self):
        policy=json.loads(SCHEMA.read_text(encoding="utf-8"))["ground_truth_policy"]
        self.assertIn("human_annotation",policy["prohibited"])
        self.assertIn("manual_label_correction",policy["prohibited"])
        self.assertIn("AI_pseudo_labels",policy["prohibited"])
    def _valid_record(self,topic="N02"):
        definition=self.schema["tasks"][topic]
        return {"asset_id":"synthetic-asset-1","sample_id":"sample-1","task":topic,
          "canonical_topic_id":topic,"product_id":"ai-nomad","source_asset_id":"synthetic-asset-1",
          "capture_group_id":"thermal-sim-run-1","ground_truth_version":"1.0.0",
          "gt_source_type":"simulator_state","generation_config_hash":"a"*64,
          "simulator_version":"thermal-rc-0.1","split":"train",
          "label":definition["labels"][0]}
    def test_valid_canonical_n02_record_passes_structural_validation(self):
        row=self._valid_record("N02")
        self.assertEqual(validator.validate_record(row,self.schema,1),[])
    def test_old_p01_identifier_is_not_a_canonical_topic(self):
        row=self._valid_record(); row["task"]="P01"; row["canonical_topic_id"]="P01"
        self.assertIn("UNKNOWN_CANONICAL_TOPIC",{e["code"] for e in validator.validate_record(row,self.schema,1)})
    def test_human_annotation_fields_are_rejected(self):
        row=self._valid_record(); row["annotator_id"]="ann-1"
        self.assertIn("PROHIBITED_HUMAN_ANNOTATION_FIELD",{e["code"] for e in validator.validate_record(row,self.schema,1)})
    def test_manual_label_correction_is_rejected(self):
        row=self._valid_record(); row["manual_label_correction"]=True
        self.assertIn("PROHIBITED_HUMAN_ANNOTATION_FIELD",{e["code"] for e in validator.validate_record(row,self.schema,1)})
    def test_pseudo_labels_are_rejected(self):
        row=self._valid_record(); row["pseudo_label"]=True
        self.assertIn("PROHIBITED_PSEUDO_LABEL_OR_MODEL_GROUND_TRUTH",{e["code"] for e in validator.validate_record(row,self.schema,1)})
    def test_unknown_requires_reason(self):
        row=self._valid_record(); row["label"]="unknown"; row["unknown_reason"]="insufficient sensor evidence"
        self.assertEqual(validator.validate_record(row,self.schema,1),[])
if __name__=="__main__": unittest.main()
