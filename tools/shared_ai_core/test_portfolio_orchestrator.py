import unittest
import json
from tools.shared_ai_core.portfolio_orchestrator import build_plan, evaluate_scalar_records, asset_ready, d7_ready, CANONICAL_TOPIC_CONTRACTS, TOPIC_CONTRACTS

class PortfolioOrchestratorTests(unittest.TestCase):
    def test_fail_closed_without_assets_or_approval(self):
        registry={"workstreams":[{"workstream_id":"PR01-P01","product_id":"PR01","topic_id":"P01",
          "model_adapter_status":"REGISTERED","trainer_status":"IMPLEMENTED","model_candidate_status":"APPROVED"}]}
        plan=build_plan(registry)
        self.assertEqual(plan["workstreams"],1)
        self.assertEqual(plan["trainable_workstreams"],0)
        self.assertEqual(plan["rows"][0]["training_status"],"BLOCKED")

    def test_all_canonical_topics_have_topic_specific_contracts(self):
        self.assertEqual(set(CANONICAL_TOPIC_CONTRACTS),set(("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")))
        self.assertEqual(CANONICAL_TOPIC_CONTRACTS["N02"]["family"],"thermal_residual_diagnosis_control")
        self.assertEqual(CANONICAL_TOPIC_CONTRACTS["N01"]["family"],"luggage_handling_events")

    def test_legacy_pipeline_ids_remain_generic_not_canonical_topics(self):
        self.assertIn("P01",TOPIC_CONTRACTS)
        self.assertNotIn("P01",CANONICAL_TOPIC_CONTRACTS)

    def test_plan_uses_canonical_topic_contract(self):
        registry={"workstreams":[{"workstream_id":"PR04-N02","product_id":"PR04","topic_id":"N02",
          "model_adapter_status":"NONE","trainer_status":"NONE","weights_status":"NONE","model_candidate_status":"NONE"}]}
        row=build_plan(registry)["rows"][0]
        self.assertEqual(row["pipeline_family"],"thermal_residual_diagnosis_control")
        self.assertEqual(row["topic_contract_kind"],"CANONICAL_RESEARCH_TOPIC")

    def test_d7_is_scoped_to_workstream(self):
        approval={"approval_id":"D7-1","approver":"Founder","approved_at_utc":"2026-12-13T00:00:00Z",
                  "approved_workstreams":["PR01-P01"]}
        self.assertTrue(d7_ready(approval,"PR01-P01")[0])
        self.assertFalse(d7_ready(approval,"PR01-P02")[0])

    def test_scalar_regression_metrics(self):
        result=evaluate_scalar_records([{"y_true":1,"y_pred":2},{"y_true":3,"y_pred":3}],"regression")
        self.assertEqual(result["mae"],0.5)
        self.assertAlmostEqual(result["rmse"],2**-0.5)

    def test_scalar_classification_metrics(self):
        result=evaluate_scalar_records([{"y_true":"a","y_pred":"a"},{"y_true":"b","y_pred":"a"}],"classification")
        self.assertEqual(result["accuracy"],0.5)
        self.assertEqual(result["per_class"]["a"]["precision"],0.5)

    def test_asset_requires_every_gate(self):
        ok,reason=asset_ready({"decision":"PASS"})
        self.assertFalse(ok)
        self.assertIn("d2_rights",reason)


    def test_asset_cannot_pass_without_quarantine_root(self):
        asset={"decision":"PASS","d2_rights":True,"d3_privacy":True,"d4_integrity":True,
          "d5_annotation":True,"d6_split":True,"asset_id":"a","sha256":"a"*64,
          "rights_evidence_ref":"r","privacy_evidence_ref":"p","provenance_evidence_ref":"v",
          "annotation_version":"v1","split":"TRAIN","reviewer":"human"}
        ok,reason=asset_ready(asset)
        self.assertFalse(ok)
        self.assertIn("quarantine_root_missing",reason)

    def test_plan_records_no_execution_when_no_approved_assets_or_weights(self):
        registry={"workstreams":[{"workstream_id":"PR01-P01","product_id":"PR01","topic_id":"P01",
          "model_adapter_status":"IMPLEMENTED_SOURCE_NOT_RUNTIME_VERIFIED",
          "trainer_status":"IMPLEMENTED_SOURCE_NOT_RUNTIME_VERIFIED","weights_status":"NONE_APPROVED",
          "model_candidate_status":"CONDITIONAL_NOT_APPROVED"}]}
        plan=build_plan(registry,assets=[],approvals={})
        self.assertEqual(plan["trainable_workstreams"],0)
        self.assertFalse(plan["real_training_started"])
        self.assertFalse(plan["real_evaluation_started"])

    def test_weights_must_be_approved_before_training(self):
        registry={"workstreams":[{"workstream_id":"PR01-P01","product_id":"PR01","topic_id":"P01",
          "model_adapter_status":"REGISTERED","weights_status":"NONE_APPROVED","trainer_status":"IMPLEMENTED",
          "model_candidate_status":"APPROVED"}]}
        plan=build_plan(registry)
        self.assertEqual(plan["trainable_workstreams"],0)

    def test_write_json_produces_parseable_json(self):
        import tempfile
        from pathlib import Path
        from tools.shared_ai_core.portfolio_orchestrator import write_json
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)/"plan.json"
            write_json(target,{"ok":True})
            self.assertEqual(json.loads(target.read_text(encoding="utf-8")),{"ok":True})


    def test_actual_founder_d7_record_schema_is_supported(self):
        approval={"approval_id":"D7-FOUNDER-2026-12-13-ALL-72","approver_role":"PUI89 Founder",
          "approved_at_utc":"2026-12-13","workstreams":[
            {"workstream_id":"PR01-P01","approval":"D7_APPROVED_CONDITIONAL_ON_D2_D6_AND_MODEL_READINESS"}]}
        self.assertTrue(d7_ready(approval,"PR01-P01")[0])
        self.assertFalse(d7_ready(approval,"PR01-P02")[0])

if __name__=="__main__": unittest.main()

