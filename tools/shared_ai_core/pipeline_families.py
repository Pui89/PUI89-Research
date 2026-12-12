"""CPU-first validators/evaluators for the six Shared AI Core pipeline families.

These are deterministic data-contract adapters and metric utilities. They do not
decode arbitrary binaries, train neural networks, or approve data rights.
Optional decoders (FFmpeg/ROS tooling) must be invoked by a separately reviewed
adapter. All functions accept already-parsed metadata/records.
"""
from __future__ import annotations
import math
from collections import defaultdict
from typing import Any

FAMILY_IDS = ("PF-01", "PF-02", "PF-03", "PF-04", "PF-05", "PF-06")
FAMILY_NAMES = {
    "PF-01": "video", "PF-02": "segmentation", "PF-03": "temporal",
    "PF-04": "depth", "PF-05": "lidar", "PF-06": "ros_bag",
}

def _finite(value: Any, name: str) -> float:
    try: number = float(value)
    except (TypeError, ValueError): raise ValueError(f"{name} must be numeric") from None
    if not math.isfinite(number): raise ValueError(f"{name} must be finite")
    return number

def _require_list(value: Any, name: str) -> list:
    if not isinstance(value, list): raise ValueError(f"{name} must be a list")
    return value

def validate_video(payload: dict) -> dict:
    duration = _finite(payload.get("duration_s"), "duration_s")
    fps = _finite(payload.get("fps"), "fps")
    width, height = int(payload.get("width", 0)), int(payload.get("height", 0))
    if duration <= 0 or fps <= 0 or width <= 0 or height <= 0:
        raise ValueError("video duration, fps and dimensions must be positive")
    frames = _require_list(payload.get("frames", []), "frames")
    timestamps = []
    for i, frame in enumerate(frames):
        if not isinstance(frame, dict): raise ValueError(f"frames[{i}] must be an object")
        ts = _finite(frame.get("timestamp_s"), f"frames[{i}].timestamp_s")
        if ts < 0 or ts > duration + 1e-6: raise ValueError("frame timestamp outside video duration")
        timestamps.append(ts)
    if any(b <= a for a, b in zip(timestamps, timestamps[1:])):
        raise ValueError("frame timestamps must be strictly increasing")
    return {"status":"PASS", "duration_s":duration, "fps":fps, "width":width,
            "height":height, "indexed_frames":len(frames),
            "timestamp_coverage": (timestamps[-1]-timestamps[0]) if len(timestamps)>1 else 0.0,
            "decode_status":payload.get("decode_status","NOT_VERIFIED"),
            "notice":"Metadata/frame-index validation only; full codec decode is external."}

def evaluate_segmentation(payload: dict) -> dict:
    truth = _require_list(payload.get("ground_truth"), "ground_truth")
    pred = _require_list(payload.get("predictions"), "predictions")
    if len(truth) != len(pred) or not truth: raise ValueError("ground_truth and predictions need equal non-zero sample counts")
    classes = payload.get("class_ids")
    if not isinstance(classes, list) or not classes: raise ValueError("class_ids must be a non-empty list")
    allowed = set(classes); per_class = {}
    for cls in classes:
        tp=fp=fn=0
        for i,(g,p) in enumerate(zip(truth,pred)):
            if not isinstance(g,dict) or not isinstance(p,dict):
                raise ValueError(f"mask sample {i} must contain class_id and pixels objects")
            gs=set(g.get("pixels",[])); ps=set(p.get("pixels",[]))
            if any(not isinstance(x,int) or x < 0 for x in gs|ps):
                raise ValueError("mask pixel indices must be non-negative integers")
            # Compact binary-mask IoU for one class per sample.
            gmask = gs if g.get("class_id") == cls else set()
            pmask = ps if p.get("class_id") == cls else set()
            tp += len(gmask & pmask)
            fn += len(gmask - pmask)
            fp += len(pmask - gmask)
        denom=tp+fp+fn
        per_class[str(cls)]={"iou":tp/denom if denom else None,"tp":tp,"fp":fp,"fn":fn}
    values=[v["iou"] for v in per_class.values() if v["iou"] is not None]
    return {"status":"PASS","samples":len(truth),"per_class":per_class,
            "mean_iou":sum(values)/len(values) if values else None,
            "notice":"Requires pixel-index masks; production raster/instance adapters and boundary metrics remain task-specific."}

def evaluate_temporal(payload: dict) -> dict:
    gt = _require_list(payload.get("ground_truth_tracks"), "ground_truth_tracks")
    pr = _require_list(payload.get("predicted_tracks"), "predicted_tracks")
    def index(rows, name):
        out={}
        for i,row in enumerate(rows):
            if not isinstance(row,dict): raise ValueError(f"{name}[{i}] must be an object")
            tid=row.get("track_id"); ts=_finite(row.get("timestamp_s"),f"{name}[{i}].timestamp_s")
            if tid is None: raise ValueError("track_id is required")
            key=(ts,str(tid))
            if key in out: raise ValueError(f"duplicate track/time key in {name}")
            out[key]=row
        return out
    g,p=index(gt,"ground_truth_tracks"),index(pr,"predicted_tracks")
    matches=set(g)&set(p); tp=len(matches); fn=len(set(g)-matches); fp=len(set(p)-matches)
    idf1=(2*tp)/(2*tp+fp+fn) if 2*tp+fp+fn else None
    return {"status":"PASS","gt_observations":len(g),"predicted_observations":len(p),
            "matched_observations":tp,"false_positive_observations":fp,
            "missed_observations":fn,"observation_id_f1":idf1,
            "notice":"Exact timestamp+track-ID matching smoke metric; use benchmark-grade association metrics for publication."}

def evaluate_depth(payload: dict) -> dict:
    gt=_require_list(payload.get("ground_truth_m"),"ground_truth_m")
    pr=_require_list(payload.get("predictions_m"),"predictions_m")
    if len(gt)!=len(pr) or not gt: raise ValueError("depth arrays must have equal non-zero lengths")
    pairs=[(_finite(a,"ground_truth"),_finite(b,"prediction")) for a,b in zip(gt,pr)]
    valid=[(a,b) for a,b in pairs if a>0 and b>0]
    if not valid: raise ValueError("no positive valid depth pairs")
    errors=[b-a for a,b in valid]
    return {"status":"PASS","valid_pixels":len(valid),"mae_m":sum(abs(e) for e in errors)/len(errors),
            "rmse_m":math.sqrt(sum(e*e for e in errors)/len(errors)),
            "notice":"Input units must already be metres; mask invalid/saturated pixels before evaluation."}

def validate_lidar(payload: dict) -> dict:
    points=_require_list(payload.get("points"),"points")
    if not points: raise ValueError("point cloud is empty")
    for i,point in enumerate(points):
        if not isinstance(point,(list,tuple)) or len(point)<3: raise ValueError(f"points[{i}] needs x,y,z")
        for axis,value in zip("xyz",point[:3]): _finite(value,f"points[{i}].{axis}")
    frame=payload.get("coordinate_frame"); units=payload.get("units")
    if not frame or units not in ("m","mm"): raise ValueError("coordinate_frame and units m/mm are required")
    ts=payload.get("timestamp_s")
    if ts is not None: _finite(ts,"timestamp_s")
    return {"status":"PASS","point_count":len(points),"coordinate_frame":frame,"units":units,
            "calibration_ref":payload.get("calibration_ref"),
            "notice":"Point schema validated; calibration, registration and sensor accuracy require independent tests."}

def validate_ros_bag_inventory(payload: dict) -> dict:
    version=payload.get("ros_version")
    if version not in ("ros1","ros2"): raise ValueError("ros_version must be ros1 or ros2")
    topics=_require_list(payload.get("topics"),"topics")
    if not topics: raise ValueError("bag topic inventory is empty")
    names=set()
    for i,item in enumerate(topics):
        if not isinstance(item,dict) or not item.get("name") or not item.get("type"):
            raise ValueError(f"topics[{i}] requires name and type")
        if item["name"] in names: raise ValueError("duplicate ROS topic name")
        names.add(item["name"])
        if "message_count" in item and int(item["message_count"])<0: raise ValueError("negative message_count")
    start=_finite(payload.get("start_time_s"),"start_time_s")
    end=_finite(payload.get("end_time_s"),"end_time_s")
    if end<=start: raise ValueError("bag end time must follow start time")
    return {"status":"PASS","ros_version":version,"topic_count":len(topics),
            "message_count":sum(int(t.get("message_count",0)) for t in topics),
            "duration_s":end-start,"topics":topics,
            "notice":"Metadata inventory only; native bag decoding and clock-domain validation require ROS adapter."}

def fuse_events(payload: dict) -> dict:
    streams=payload.get("streams")
    if not isinstance(streams,dict) or len(streams)<2: raise ValueError("fusion requires at least two named sensor streams")
    tolerance=_finite(payload.get("tolerance_s",0.02),"tolerance_s")
    if tolerance<0: raise ValueError("tolerance_s cannot be negative")
    indexed={}
    for name,events in streams.items():
        rows=_require_list(events,f"streams.{name}")
        indexed[name]=sorted(((_finite(e.get("timestamp_s"),"timestamp_s"),e) for e in rows), key=lambda pair: pair[0])
    timeline=sorted({t for rows in indexed.values() for t,_ in rows})
    fused=[]
    for t in timeline:
        row={"reference_time_s":t,"sensors":{},"missing_sensors":[],"max_time_error_s":0.0}
        for name,events in indexed.items():
            nearest=min(events,key=lambda pair:abs(pair[0]-t)) if events else None
            if nearest and abs(nearest[0]-t)<=tolerance:
                row["sensors"][name]=nearest[1].get("value")
                row["max_time_error_s"]=max(row["max_time_error_s"],abs(nearest[0]-t))
            else: row["missing_sensors"].append(name)
        fused.append(row)
    return {"status":"PASS","fused_rows":len(fused),"sensor_names":list(indexed),
            "tolerance_s":tolerance,"rows":fused,
            "notice":"Timestamp association only. Apply reviewed clock offsets, extrinsics, frame transforms and uncertainty propagation before physical fusion."}

def run_family(family_id: str, payload: dict) -> dict:
    if not isinstance(payload,dict): raise ValueError("payload must be an object")
    funcs={"PF-01":validate_video,"PF-02":evaluate_segmentation,"PF-03":evaluate_temporal,
           "PF-04":evaluate_depth,"PF-05":validate_lidar,"PF-06":validate_ros_bag_inventory}
    if family_id not in funcs: raise ValueError(f"unknown family: {family_id}")
    return {"family_id":family_id,"family":FAMILY_NAMES[family_id],"result":funcs[family_id](payload)}
