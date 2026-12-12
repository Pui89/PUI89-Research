"""Fail-closed, dependency-light shared pipeline runtime and synthetic fixtures."""
from collections import defaultdict
from .pipeline_contracts import AssetRef, PipelineBlocked, PipelineResult
from .pipeline_registry import PIPELINES
PROHIBITED = {"china", "prc", "mainland china", "people's republic of china"}
def validate_asset(asset: AssetRef, *, allow_synthetic=False):
    errors=[]
    if asset.rights_status != "TRAIN-READY" and asset.real_or_synthetic == "REAL_CAPTURE": errors.append("asset_not_train_ready")
    if asset.real_or_synthetic == "SYNTHETIC_GENERATED" and not allow_synthetic: errors.append("synthetic_not_allowed_for_real_run")
    if asset.real_or_synthetic not in {"REAL_CAPTURE","SYNTHETIC_GENERATED","SIMULATED_RENDER"}: errors.append("unknown_data_origin_type")
    for field in (asset.source_country, asset.beneficial_owner_country, asset.processing_country):
        if (field or "").strip().lower() in PROHIBITED: errors.append("prohibited_china_origin_or_control_or_processing")
    if not asset.asset_id or not asset.subset_id or not asset.uri: errors.append("asset_identity_or_uri_missing")
    if asset.real_or_synthetic == "REAL_CAPTURE" and not asset.sha256: errors.append("real_asset_sha256_missing")
    if errors: raise PipelineBlocked(",".join(sorted(set(errors))))
    return True
def run_metadata_pipeline(family: str, records: list[dict], *, synthetic_smoke=False) -> PipelineResult:
    if family not in PIPELINES: raise PipelineBlocked(f"unknown_pipeline_family:{family}")
    outputs=[]; warnings=[]
    for i,row in enumerate(records):
        if not isinstance(row,dict): raise PipelineBlocked(f"{family}:record_{i}_not_object")
        if family == "video":
            if not row.get("uri") or not isinstance(row.get("timestamp_ms"),(int,float)): raise PipelineBlocked("video_requires_uri_and_timestamp_ms")
            outputs.append({"frame_ref":row["uri"],"timestamp_ms":float(row["timestamp_ms"]),"video_id":row.get("video_id","unknown")})
        elif family == "segmentation":
            if not row.get("image_ref") or not row.get("mask_ref") or not row.get("label_map"): raise PipelineBlocked("segmentation_requires_image_mask_and_label_map")
            if row.get("review_status") not in {"single_review","adjudicated"}: warnings.append("annotation_not_adjudicated")
            outputs.append({"image_ref":row["image_ref"],"label_map_ref":row["mask_ref"],"label_map":row["label_map"],"review_status":row.get("review_status","unreviewed")})
        elif family == "temporal":
            if not row.get("sequence_id") or not isinstance(row.get("timestamp_ms"),(int,float)): raise PipelineBlocked("temporal_requires_sequence_id_and_timestamp")
            outputs.append(dict(row))
        elif family == "depth":
            if not row.get("depth_ref") or row.get("unit") not in {"m","mm","cm"} or not row.get("calibration_ref"): raise PipelineBlocked("depth_requires_ref_metric_unit_and_calibration")
            outputs.append(dict(row))
        elif family == "lidar":
            if not row.get("pointcloud_ref") or not row.get("frame_id") or row.get("unit") not in {"m","mm"} or not row.get("calibration_ref"): raise PipelineBlocked("lidar_requires_pointcloud_frame_metric_unit_and_calibration")
            outputs.append(dict(row))
        elif family == "rosbag":
            if row.get("format") not in {"ros2_bag","mcap","db3"} or not row.get("uri"): raise PipelineBlocked("rosbag_requires_supported_format_and_uri")
            if not row.get("topic_allowlist"): raise PipelineBlocked("rosbag_requires_explicit_topic_allowlist")
            outputs.append({"uri":row["uri"],"format":row["format"],"topic_allowlist":tuple(row["topic_allowlist"]),"extractor":"rosbag2_py_or_mcap_optional_adapter"})
    if family == "temporal":
        by_seq=defaultdict(list)
        for r in outputs: by_seq[r["sequence_id"]].append(r)
        for seq,rows in by_seq.items():
            rows.sort(key=lambda x:x["timestamp_ms"])
            if any(rows[j]["timestamp_ms"]<=rows[j-1]["timestamp_ms"] for j in range(1,len(rows))): raise PipelineBlocked(f"temporal_non_monotonic_or_duplicate_timestamps:{seq}")
    return PipelineResult(family,"SYNTHETIC_SMOKE_ONLY" if synthetic_smoke else "METADATA_VALIDATED_NOT_MODEL_TRAINED",len(records),len(outputs),tuple(outputs),tuple(sorted(set(warnings))))
