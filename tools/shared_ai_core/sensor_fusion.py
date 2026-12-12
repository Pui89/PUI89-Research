"""Timestamp and frame-aware synchronization for multi-sensor observations."""
from collections import defaultdict
from .pipeline_contracts import PipelineBlocked
def synchronize(observations: list[dict], *, max_skew_ms: float, required_modalities: tuple[str,...]):
    if max_skew_ms<0: raise PipelineBlocked("max_skew_ms_must_be_nonnegative")
    buckets=defaultdict(list)
    for row in observations:
        if not isinstance(row.get("timestamp_ms"),(int,float)) or not row.get("modality") or not row.get("frame_id"): raise PipelineBlocked("fusion_observation_requires_timestamp_modality_and_frame_id")
        buckets[row.get("sync_group","default")].append(row)
    fused=[]; dropped=[]
    for group,rows in buckets.items():
        chosen={}
        for modality in required_modalities:
            candidates=[r for r in rows if r["modality"]==modality]
            if candidates: chosen[modality]=min(candidates,key=lambda r:r["timestamp_ms"])
        if len(chosen)!=len(required_modalities): dropped.append({"sync_group":group,"reason":"missing_required_modality"}); continue
        times=[r["timestamp_ms"] for r in chosen.values()]
        if max(times)-min(times)>max_skew_ms: dropped.append({"sync_group":group,"reason":"timestamp_skew_exceeded"}); continue
        frames={r["frame_id"] for r in chosen.values()}
        if len(frames)>1 and not all(r.get("transform_to_common_frame") for r in chosen.values()): dropped.append({"sync_group":group,"reason":"coordinate_transform_missing"}); continue
        fused.append({"sync_group":group,"timestamp_ms":sum(times)/len(times),"modalities":{k:v.get("data_ref") for k,v in chosen.items()},"common_frame_id":next(iter(frames)) if len(frames)==1 else "transformed_common_frame"})
    return {"fused":fused,"dropped":dropped,"status":"SYNCHRONIZED_METADATA_ONLY_NOT_PHYSICAL_VALIDATION"}
