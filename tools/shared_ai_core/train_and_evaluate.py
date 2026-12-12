"""Fail-closed adapter dispatch using the authoritative training manifest gate."""
from .pipeline_registry import get_route
from .backend_registry import validate_family_training_records
from .pipeline_contracts import PipelineBlocked
from tools.training.training_gate import validate_training_manifest_data
from .media_preprocessing import audit_grouped_splits

def train_and_evaluate(workstream_id, family_records, backend_registry, backend_ids, *,
                       training_manifest, real_data=True, config=None):
    gate_errors=validate_training_manifest_data(training_manifest,allow_synthetic=not real_data)
    if gate_errors: raise PipelineBlocked("training_manifest_gate_failed:"+",".join(gate_errors))
    if not real_data and training_manifest.get("synthetic_only") is not True:
        raise PipelineBlocked("synthetic_only_manifest_required_for_smoke_training")
    if real_data and training_manifest.get("synthetic_only") is True:
        raise PipelineBlocked("synthetic_manifest_cannot_authorize_real_training")
    route=get_route(workstream_id); reports={}
    approved_ids={x.get("asset_id") for x in training_manifest.get("files",[]) if isinstance(x,dict)}
    for family in route.pipeline_families:
        if family not in family_records: raise PipelineBlocked(f"missing_family_records:{family}")
        records=family_records[family]
        validate_family_training_records(family,records)
        if real_data:
            group_key={"video":"video_id","segmentation":"scene_id","temporal":"sequence_id","depth":"sequence_id","lidar":"sequence_id","rosbag":"bag_id","sensor_fusion":"sequence_id"}.get(family)
            if family=="segmentation" and any(not r.get("scene_id") for r in records):
                group_key="image_sha256"
            if family in ("depth","lidar","sensor_fusion") and any(not r.get("sequence_id") for r in records):
                group_key="asset_id"
            audit_grouped_splits(records,group_key=group_key)
        backend=backend_registry.get(family,backend_ids[family])
        if real_data and any(r.get("real_or_synthetic")!="REAL_CAPTURE" for r in records):
            raise PipelineBlocked("real_experiment_contains_non_real_capture_record")
        if not real_data and any(r.get("real_or_synthetic")=="REAL_CAPTURE" for r in records):
            raise PipelineBlocked("synthetic_experiment_contains_real_capture_record")
        if real_data and any(r.get("asset_id") not in approved_ids for r in records):
            raise PipelineBlocked("record_asset_not_in_founder_approved_manifest")
        train=[x for x in records if x.get("split")=="train"]
        validation=[x for x in records if x.get("split")=="validation"]
        test=[x for x in records if x.get("split")=="test"]
        if not train or not validation or not test: raise PipelineBlocked(f"{family}:train_validation_test_splits_required")
        model=backend.train(train,validation,config or {})
        metrics=backend.evaluate(model,test,route.metrics)
        reports[family]={"backend_id":backend.descriptor.backend_id,"model":model,"test_metrics":metrics}
    return {"workstream_id":workstream_id,"product_id":route.product_id,"status":"TRAINED_AND_EVALUATED_BY_REGISTERED_BACKENDS","family_reports":reports}
