"""Shared pipeline contracts for seven modality/model families; no vendor SDK required."""
from dataclasses import dataclass, asdict
from typing import Any

PIPELINE_FAMILIES = ("video", "segmentation", "temporal", "depth", "lidar", "rosbag", "sensor_fusion")

@dataclass(frozen=True)
class AssetRef:
    asset_id: str
    subset_id: str
    modality: str
    uri: str
    real_or_synthetic: str
    rights_status: str
    source_country: str
    beneficial_owner_country: str
    processing_country: str
    sha256: str = ""
    metadata: dict[str, Any] | None = None

@dataclass(frozen=True)
class PipelineResult:
    family: str
    status: str
    input_count: int
    output_count: int
    records: tuple[dict[str, Any], ...] = ()
    warnings: tuple[str, ...] = ()

@dataclass(frozen=True)
class ExperimentRoute:
    workstream_id: str
    product_id: str
    task_type: str
    pipeline_families: tuple[str, ...]
    annotation_schema: str
    metrics: tuple[str, ...]
    def to_dict(self): return asdict(self)

class PipelineBlocked(ValueError):
    """Raised when a pipeline input violates a fail-closed contract."""
