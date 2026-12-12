"""Pluggable task-specific backend contracts for the six Shared AI Core families.

No deep-learning framework, weights, download or paid runtime is bundled.
Concrete adapters must declare commercial-use rights, model provenance,
dependency licences, supported hardware and reproducibility metadata.
"""
from typing import Protocol, Any
from dataclasses import dataclass
from .pipeline_contracts import PipelineBlocked

@dataclass(frozen=True)
class BackendDescriptor:
    backend_id: str
    family: str
    task_types: tuple[str, ...]
    framework: str
    model_revision: str
    model_license: str
    commercial_use_verified: bool
    origin_control_verified: bool
    runtime_profile: str

class TrainingBackend(Protocol):
    descriptor: BackendDescriptor
    def train(self, train_records: list[dict], validation_records: list[dict], config: dict) -> dict[str, Any]: ...
    def evaluate(self, model_artifact: dict, test_records: list[dict], metrics: tuple[str,...]) -> dict[str, Any]: ...

FAMILY_BACKEND_REQUIREMENTS = {
 "video": ("clip_sampling","timestamp_preservation","codec_provenance"),
 "segmentation": ("semantic_or_instance_masks","class_map_version","annotation_qc"),
 "temporal": ("causal_windowing","grouped_sequence_split","future_target_isolation"),
 "depth": ("unit","calibration_id","validity_mask_ref"),
 "lidar": ("point_format","frame_id","extrinsics_id"),
 "rosbag": ("topic_allowlist","message_schema","clock_policy"),
 "sensor_fusion": ("calibration_id","common_frame_id","max_skew_ms","observed_skew_ms","modality_features"),
}

class BackendRegistry:
    def __init__(self): self._backends = {}
    def register(self, backend: TrainingBackend):
        d=backend.descriptor
        if d.family not in FAMILY_BACKEND_REQUIREMENTS: raise PipelineBlocked("unknown_backend_family")
        if not d.commercial_use_verified or not d.origin_control_verified: raise PipelineBlocked("backend_model_rights_or_origin_not_cleared")
        if not d.model_revision or not d.model_license: raise PipelineBlocked("backend_model_revision_or_license_missing")
        self._backends[(d.family,d.backend_id)]=backend
    def get(self, family: str, backend_id: str):
        try: return self._backends[(family,backend_id)]
        except KeyError as exc: raise PipelineBlocked(f"no_approved_backend_registered:{family}:{backend_id}") from exc
    def list(self):
        return [b.descriptor for b in self._backends.values()]

def validate_family_training_records(family: str, records: list[dict]):
    if family not in FAMILY_BACKEND_REQUIREMENTS: raise PipelineBlocked("unknown_family")
    required=FAMILY_BACKEND_REQUIREMENTS[family]
    for i,row in enumerate(records):
        missing=[k for k in required if row.get(k) in (None,"",False)]
        if missing: raise PipelineBlocked(f"{family}:record_{i}:missing_backend_requirements:{','.join(missing)}")
    return True
