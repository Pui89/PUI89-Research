"""CPU-only adapters for depth, LiDAR, ROS Bag-derived features and sensor fusion.

These adapters train on calibrated numeric feature records. They do not invent
calibration, decode arbitrary vendor formats, or claim physical validation.
"""
from __future__ import annotations
from math import sqrt
from .backend_registry import BackendDescriptor, BackendRegistry
from .pipeline_contracts import PipelineBlocked

def _vec(v, name):
    if not isinstance(v, (list, tuple)) or not v:
        raise PipelineBlocked(f"{name}:nonempty_numeric_vector_required")
    try: out=[float(x) for x in v]
    except (TypeError, ValueError) as exc: raise PipelineBlocked(f"{name}:numeric_vector_required") from exc
    if any(x != x or abs(x)==float("inf") for x in out): raise PipelineBlocked(f"{name}:finite_values_required")
    return out

def _flatten_fusion(record):
    modalities=record.get("modality_features")
    if not isinstance(modalities,dict) or len(modalities)<2:
        raise PipelineBlocked("sensor_fusion:at_least_two_modalities_required")
    if not record.get("calibration_id") or not record.get("common_frame_id"):
        raise PipelineBlocked("sensor_fusion:calibration_and_common_frame_required")
    if record.get("max_skew_ms") is None or record.get("observed_skew_ms") is None or record["observed_skew_ms"]>record["max_skew_ms"]:
        raise PipelineBlocked("sensor_fusion:timestamp_skew_invalid")
    out=[]
    for key in sorted(modalities):
        item=modalities[key]
        if not isinstance(item,dict) or item.get("frame_id")!=record["common_frame_id"]:
            raise PipelineBlocked("sensor_fusion:all_modalities_must_be_transformed_to_common_frame")
        out.extend(_vec(item.get("features"),f"sensor_fusion:{key}"))
    return out

def _features(family, row):
    if family=="depth":
        if row.get("unit") not in ("m","cm","mm") or not row.get("calibration_id") or row.get("validity_mask_ref") is None:
            raise PipelineBlocked("depth:metric_unit_calibration_and_validity_mask_required")
        return _vec(row.get("depth_features"),"depth_features")
    if family=="lidar":
        if not row.get("point_format") or not row.get("frame_id") or not row.get("extrinsics_id"):
            raise PipelineBlocked("lidar:point_format_frame_and_extrinsics_required")
        values=row.get("point_features")
        if values is None and isinstance(row.get("points"),list):
            pts=[_vec(p,"lidar_point") for p in row["points"]]
            if any(len(p)<3 for p in pts): raise PipelineBlocked("lidar:xyz_points_required")
            xyz=[[p[j] for p in pts] for j in range(3)]
            values=[len(pts),*[sum(a)/len(a) for a in xyz],*[min(a) for a in xyz],*[max(a) for a in xyz],
                    *[sqrt(sum(x*x for x in a)/len(a)) for a in xyz]]
        return _vec(values,"lidar_point_features")
    if family=="rosbag":
        if not row.get("topic_allowlist") or row.get("topic") not in row["topic_allowlist"] or not row.get("message_schema") or not row.get("clock_policy"):
            raise PipelineBlocked("rosbag:allowlisted_topic_schema_and_clock_policy_required")
        return _vec(row.get("message_features"),"rosbag_message_features")
    if family=="sensor_fusion": return _flatten_fusion(row)
    raise PipelineBlocked(f"unsupported_extended_family:{family}")

class CpuKnnAdapter:
    """Deterministic CPU k-nearest-neighbour classifier or scalar regressor."""
    def __init__(self, family, task):
        self.family,self.task=family,task
        self.descriptor=BackendDescriptor(
            backend_id=f"pui89.cpu.{family}.knn.{task}.v1",family=family,
            task_types=(task,),framework="Python standard library",
            model_revision="cpu-knn-v1",model_license="PUI89-INTERNAL-BASELINE",
            commercial_use_verified=True,origin_control_verified=True,
            runtime_profile="CPU_ONLY_NO_NETWORK_NO_EXTERNAL_WEIGHTS")
    def _rows(self, records):
        out=[]
        for i,r in enumerate(records):
            x=_features(self.family,r)
            y=r.get("target" if self.task=="regression" else "label")
            if y is None: raise PipelineBlocked(f"{self.family}:{i}:target_required")
            out.append((x,float(y) if self.task=="regression" else y))
        return out
    def train(self, train_records, validation_records, config):
        rows=self._rows(train_records); val=self._rows(validation_records)
        dims={len(x) for x,_ in rows}
        if len(dims)!=1: raise PipelineBlocked(f"{self.family}:inconsistent_feature_dimensions")
        if self.task=="classification" and len({y for _,y in rows})<2:
            raise PipelineBlocked(f"{self.family}:two_training_classes_required")
        model={"backend_id":self.descriptor.backend_id,"family":self.family,"task":self.task,
               "k":max(1,min(int((config or {}).get("k",3)),len(rows))),
               "records":[{"x":x,"y":y} for x,y in rows],"feature_dimension":len(rows[0][0])}
        if val:
            pred=[self._predict(model,x) for x,_ in val]
            if self.task=="regression":
                model["validation"]={"mae":sum(abs(a-y) for a,(_,y) in zip(pred,val))/len(val)}
            else: model["validation"]={"accuracy":sum(a==y for a,(_,y) in zip(pred,val))/len(val)}
        return model
    def _predict(self, model, x):
        if len(x)!=model["feature_dimension"]: raise PipelineBlocked("feature_dimension_mismatch")
        near=sorted(model["records"],key=lambda r:sum((a-b)**2 for a,b in zip(x,r["x"])))[:model["k"]]
        if self.task=="regression": return sum(r["y"] for r in near)/len(near)
        votes={}
        nearest_distance={}
        for r in near:
            distance=sum((a-b)**2 for a,b in zip(x,r["x"]))
            votes[r["y"]]=votes.get(r["y"],0)+1
            nearest_distance[r["y"]]=min(distance,nearest_distance.get(r["y"],float("inf")))
        # Resolve equal vote counts by the closest supporting neighbour, then label.
        return sorted(votes,key=lambda y:(-votes[y],nearest_distance[y],str(y)))[0]
    def evaluate(self, model_artifact, test_records, metrics):
        rows=self._rows(test_records)
        if not rows: raise PipelineBlocked(f"{self.family}:nonempty_test_split_required")
        preds=[self._predict(model_artifact,x) for x,_ in rows]
        if self.task=="regression":
            errors=[p-y for p,(_,y) in zip(preds,rows)]
            return {"sample_count":len(rows),"mae":sum(abs(e) for e in errors)/len(errors),
                    "rmse":sqrt(sum(e*e for e in errors)/len(errors)),"bias":sum(errors)/len(errors)}
        accuracy=sum(p==y for p,(_,y) in zip(preds,rows))/len(rows)
        return {"sample_count":len(rows),"accuracy":accuracy}

class DepthCpuAdapter(CpuKnnAdapter):
    def __init__(self): super().__init__("depth","regression")
class LidarCpuAdapter(CpuKnnAdapter):
    def __init__(self): super().__init__("lidar","classification")
class RosbagCpuAdapter(CpuKnnAdapter):
    def __init__(self): super().__init__("rosbag","classification")
class SensorFusionCpuAdapter(CpuKnnAdapter):
    def __init__(self): super().__init__("sensor_fusion","classification")

def build_full_cpu_registry():
    from .cpu_baseline_adapters import VideoCpuAdapter,SegmentationCpuAdapter,TemporalCpuAdapter
    registry=BackendRegistry()
    adapters=(VideoCpuAdapter(),SegmentationCpuAdapter(),TemporalCpuAdapter(),
              DepthCpuAdapter(),LidarCpuAdapter(),RosbagCpuAdapter(),SensorFusionCpuAdapter())
    for adapter in adapters: registry.register(adapter)
    from .deep_cpu_adapter import register_mlp_backends
    register_mlp_backends(registry)
    return registry

def describe_all_cpu_backends():
    return [{"backend_id":d.backend_id,"family":d.family,"task_types":list(d.task_types),
             "framework":d.framework,"revision":d.model_revision,"license":d.model_license,
             "runtime_profile":d.runtime_profile} for d in build_full_cpu_registry().list()]
