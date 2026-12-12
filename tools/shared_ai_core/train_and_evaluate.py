"""Fail-closed adapter dispatch. This does not bypass the existing intake gate."""
from .pipeline_registry import get_route
from .backend_registry import validate_family_training_records
from .pipeline_contracts import PipelineBlocked

def train_and_evaluate(workstream_id, family_records, backend_registry, backend_ids, *,
                       rights_manifest_passed=False, founder_approval=False, real_data=False, config=None):
    if not rights_manifest_passed: raise PipelineBlocked("intake_rights_manifest_gate_not_passed")
    if not founder_approval: raise PipelineBlocked("founder_approval_required")
    route=get_route(workstream_id); reports={}
    for family in route.pipeline_families:
        if family not in family_records: raise PipelineBlocked(f"missing_family_records:{family}")
        records=family_records[family]
        validate_family_training_records(family,records)
        backend=backend_registry.get(family,backend_ids[family])
        if real_data and any(r.get("real_or_synthetic")!="REAL_CAPTURE" for r in records):
            raise PipelineBlocked("real_experiment_contains_non_real_capture_record")
        if not real_data and any(r.get("real_or_synthetic")=="REAL_CAPTURE" for r in records):
            raise PipelineBlocked("synthetic_experiment_contains_real_capture_record")
        train=[r for r in records if r.get("split")=="train"]
        validation=[r for r in records if r.get("split")=="validation"]
        test=[r for r in records if r.get("split")=="test"]
        if not train or not validation or not test: raise PipelineBlocked(f"{family}:train_validation_test_splits_required")
        model=backend.train(train,validation,config or {})
        metrics=backend.evaluate(model,test,route.metrics)
        reports[family]={"backend_id":backend.descriptor.backend_id,"model":model,"test_metrics":metrics}
    return {"workstream_id":workstream_id,"product_id":route.product_id,"status":"TRAINED_AND_EVALUATED_BY_REGISTERED_BACKENDS","family_reports":reports}
