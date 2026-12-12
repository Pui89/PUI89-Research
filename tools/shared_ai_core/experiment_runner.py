"""P01-P12 experiment routing through the shared six-family pipeline registry."""
from .pipeline_registry import get_route, validate_registry
from .pipeline_runtime import run_metadata_pipeline
def prepare_experiment(workstream_id: str, family_records: dict[str,list[dict]], *, synthetic_smoke=False):
    summary=validate_registry(); route=get_route(workstream_id); results={}
    for family in route.pipeline_families:
        records=family_records.get(family,[])
        if not records: raise ValueError(f"{workstream_id}:missing_required_pipeline_records:{family}")
        results[family]=run_metadata_pipeline(family,records,synthetic_smoke=synthetic_smoke)
    return {"workstream_id":workstream_id,"product_id":route.product_id,"task_type":route.task_type,"pipeline_families":list(route.pipeline_families),"annotation_schema":route.annotation_schema,"metrics":list(route.metrics),"registry":summary,"pipeline_results":{k:{"status":v.status,"input_count":v.input_count,"output_count":v.output_count,"warnings":list(v.warnings)} for k,v in results.items()},"model_training":"AVAILABLE_VIA_run_cpu_experiment","model_execution":"NOT_RUN_BY_PREPARATION_ONLY_FUNCTION","real_data_authorization":"NOT_CHECKED_BY_ROUTER_USE_INTAKE_TRAINING_GATE"}


def run_cpu_experiment(workstream_id, family_records, backend_registry, backend_ids, *,
                       training_manifest, real_data=True, config=None):
    """Train/evaluate via the existing route registry and registered CPU/model adapters.

    Synthetic smoke runs require an explicitly synthetic-only manifest. Real runs
    continue through the full Founder/legal/provenance training manifest gate.
    """
    from .train_and_evaluate import train_and_evaluate
    return train_and_evaluate(
        workstream_id, family_records, backend_registry, backend_ids,
        training_manifest=training_manifest, real_data=real_data, config=config)
