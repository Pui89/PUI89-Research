"""Dependency-light, CPU-only trainable baselines for the first three pipeline families.

These are real train/evaluate algorithms over numeric feature records, not
pretrained neural networks and not raw-media decoders. Feature extraction from
raw video/images is a separate preprocessing stage. No external model weights
or network downloads are used.
"""
from __future__ import annotations
from collections import defaultdict
from math import exp
from .backend_registry import BackendDescriptor, BackendRegistry
from .pipeline_contracts import PipelineBlocked

MODEL_LICENSE = "PUI89-INTERNAL-BASELINE"
MODEL_REVISION = "cpu-centroid-v1"

def _vector(value, where):
    if not isinstance(value, (list, tuple)) or not value:
        raise PipelineBlocked(f"{where}:nonempty_numeric_vector_required")
    try:
        result = [float(x) for x in value]
    except (TypeError, ValueError) as exc:
        raise PipelineBlocked(f"{where}:numeric_vector_required") from exc
    if any(x != x or abs(x) == float("inf") for x in result):
        raise PipelineBlocked(f"{where}:finite_values_required")
    return result

def _distance(a, b):
    if len(a) != len(b):
        raise PipelineBlocked("feature_dimension_mismatch")
    return sum((x-y)**2 for x, y in zip(a, b))

def _macro_f1(y_true, y_pred):
    labels = sorted(set(y_true) | set(y_pred), key=str)
    scores=[]
    for label in labels:
        tp=sum(a==label and b==label for a,b in zip(y_true,y_pred))
        fp=sum(a!=label and b==label for a,b in zip(y_true,y_pred))
        fn=sum(a==label and b!=label for a,b in zip(y_true,y_pred))
        denom=2*tp+fp+fn
        scores.append((2*tp/denom) if denom else 0.0)
    return sum(scores)/len(scores) if scores else 0.0

def _confidence(model, feature):
    keys=list(model["centroids"])
    distances=[_distance(feature,model["centroids"][key]) for key in keys]
    base=min(distances)
    weights=[exp(-(d-base)) for d in distances]
    total=sum(weights)
    return max(weights)/total if total else 0.0

def _expected_calibration_error(confidences, correct, bins=10):
    total=len(confidences)
    if not total: return 0.0
    error=0.0
    for index in range(bins):
        low=index/bins; high=(index+1)/bins
        selected=[i for i,c in enumerate(confidences) if (c>=low and (c<high or index==bins-1 and c<=high))]
        if selected:
            avg_conf=sum(confidences[i] for i in selected)/len(selected)
            avg_acc=sum(1.0 if correct[i] else 0.0 for i in selected)/len(selected)
            error += len(selected)/total*abs(avg_conf-avg_acc)
    return error

def _examples(family, records):
    rows=[]
    for i, record in enumerate(records):
        if family == "video":
            rows.append((_vector(record.get("clip_features"), f"video:{i}:clip_features"), record.get("label")))
        elif family == "segmentation":
            features=record.get("pixel_features"); labels=record.get("mask_labels")
            if not isinstance(features,list) or not isinstance(labels,list) or len(features)!=len(labels) or not features:
                raise PipelineBlocked(f"segmentation:{i}:pixel_features_mask_labels_length_mismatch")
            rows.extend((_vector(f, f"segmentation:{i}:pixel:{j}"), label) for j,(f,label) in enumerate(zip(features,labels)))
        elif family == "temporal":
            rows.append((_vector(record.get("window_features"), f"temporal:{i}:window_features"), record.get("future_label")))
        else:
            raise PipelineBlocked(f"cpu_baseline_not_implemented_for_family:{family}")
    if any(label is None or label == "" for _,label in rows):
        raise PipelineBlocked(f"{family}:target_label_required")
    return rows

class CpuCentroidClassifier:
    """Trainable nearest-class-centroid classifier with deterministic inference."""
    def __init__(self, family):
        self.family=family
        self.descriptor=BackendDescriptor(
            backend_id=f"pui89.cpu.{family}.centroid.v1", family=family,
            task_types=("classification",), framework="Python standard library",
            model_revision=MODEL_REVISION, model_license=MODEL_LICENSE,
            commercial_use_verified=True, origin_control_verified=True,
            runtime_profile="CPU_ONLY_NO_NETWORK_NO_EXTERNAL_WEIGHTS")
    def train(self, train_records, validation_records, config):
        train_rows=_examples(self.family,train_records)
        validation_rows=_examples(self.family,validation_records)
        grouped=defaultdict(list)
        dimension=None
        for feature,label in train_rows:
            dimension=dimension or len(feature)
            if len(feature)!=dimension: raise PipelineBlocked("inconsistent_feature_dimensions")
            grouped[label].append(feature)
        if len(grouped)<2: raise PipelineBlocked(f"{self.family}:at_least_two_training_classes_required")
        centroids={str(label):[sum(row[j] for row in vectors)/len(vectors) for j in range(dimension)] for label,vectors in grouped.items()}
        # Preserve original scalar labels separately; string keys make JSON artifacts stable.
        labels={str(label):label for label in grouped}
        model={"backend_id":self.descriptor.backend_id,"family":self.family,"revision":MODEL_REVISION,
               "feature_dimension":dimension,"centroids":centroids,"labels":labels}
        val_y=[y for _,y in validation_rows]
        val_pred=[self._predict(model,x) for x,_ in validation_rows]
        model["validation"]={"sample_count":len(val_y),"accuracy":sum(a==b for a,b in zip(val_y,val_pred))/len(val_y) if val_y else 0.0,
                             "macro_f1":_macro_f1(val_y,val_pred)}
        return model
    @staticmethod
    def _predict(model, feature):
        if len(feature)!=model["feature_dimension"]: raise PipelineBlocked("inference_feature_dimension_mismatch")
        key=min(model["centroids"],key=lambda k:_distance(feature,model["centroids"][k]))
        return model["labels"][key]
    def evaluate(self, model_artifact, test_records, metrics):
        rows=_examples(self.family,test_records)
        if not rows: raise PipelineBlocked(f"{self.family}:nonempty_test_split_required")
        y=[label for _,label in rows]
        pred=[self._predict(model_artifact,x) for x,_ in rows]
        labels=sorted(set(y)|set(pred),key=str)
        per_class={}
        for label in labels:
            support=sum(v==label for v in y)
            per_class[str(label)]={"recall":sum(a==label and b==label for a,b in zip(y,pred))/support if support else 0.0,"support":support}
        correct=[a==b for a,b in zip(y,pred)]
        confidences=[_confidence(model_artifact,x) for x,_ in rows]
        result={"sample_count":len(y),"accuracy":sum(correct)/len(y),
                "macro_f1":_macro_f1(y,pred),"per_class":per_class,
                "expected_calibration_error":_expected_calibration_error(confidences,correct)}
        if self.family=="segmentation":
            ious=[]
            for label in labels:
                tp=sum(a==label and b==label for a,b in zip(y,pred))
                fp=sum(a!=label and b==label for a,b in zip(y,pred))
                fn=sum(a==label and b!=label for a,b in zip(y,pred))
                union=tp+fp+fn
                if union: ious.append(tp/union)
            result["mean_iou"]=sum(ious)/len(ious) if ious else 0.0
        return result

class VideoCpuAdapter(CpuCentroidClassifier):
    def __init__(self): super().__init__("video")
class SegmentationCpuAdapter(CpuCentroidClassifier):
    def __init__(self): super().__init__("segmentation")
class TemporalCpuAdapter(CpuCentroidClassifier):
    def __init__(self): super().__init__("temporal")

def build_initial_cpu_registry():
    registry=BackendRegistry()
    for adapter in (VideoCpuAdapter(),SegmentationCpuAdapter(),TemporalCpuAdapter()):
        registry.register(adapter)
    return registry

def describe_initial_cpu_backends():
    return [{"backend_id":d.backend_id,"family":d.family,"framework":d.framework,
             "revision":d.model_revision,"model_license":d.model_license,
             "runtime_profile":d.runtime_profile}
            for d in build_initial_cpu_registry().list()]
