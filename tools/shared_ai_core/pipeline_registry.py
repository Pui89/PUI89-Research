"""Shared AI Core pipeline registry (stdlib only; no training or media access)."""
from dataclasses import dataclass
from typing import Dict, Iterable, Tuple

@dataclass(frozen=True)
class PipelineFamily:
    family_id: str
    name: str
    wave: int
    inputs: Tuple[str, ...]
    outputs: Tuple[str, ...]

FAMILIES: Tuple[PipelineFamily, ...] = (
    PipelineFamily("PF-01", "video", 1, ("video", "timestamps", "metadata"), ("verified_frames", "clip_index", "decode_report")),
    PipelineFamily("PF-02", "segmentation", 1, ("image_or_frame", "ontology", "annotation"), ("mask", "polygon", "boundary_metrics")),
    PipelineFamily("PF-03", "temporal", 1, ("ordered_frames", "timestamps", "detections"), ("tracks", "events", "temporal_metrics")),
    PipelineFamily("PF-04", "depth", 2, ("depth_map_or_stereo", "intrinsics", "extrinsics"), ("metric_depth", "point_projection", "geometry_metrics")),
    PipelineFamily("PF-05", "lidar", 2, ("point_cloud", "timestamps", "calibration"), ("validated_cloud", "registration", "3d_metrics")),
    PipelineFamily("PF-06", "ros_bag", 2, ("rosbag", "topic_types", "clock_metadata"), ("topic_inventory", "synchronised_streams", "bag_report")),
)
PRODUCTS: Tuple[str, ...] = (
    "Coconut Harvest AI", "PUI89 Sentinel", "AI HOME", "AI NOMAD",
    "PUI89 AI Global SUV", "PUI89 AI Step-Through Scooter",
)
TOPICS: Tuple[str, ...] = ("C01", "C02", "S01", "S02", "H01", "H02", "N01", "N02", "V01", "V02", "M01", "M02")

# Default family routing for every research topic. These are routing defaults,
# not exclusions: cross-family evidence may be consumed by any workstream.
TOPIC_FAMILY_ROUTING = {
    "C01": ("PF-01", "PF-02", "PF-03", "PF-04", "PF-05"),
    "C02": ("PF-02", "PF-01", "PF-04", "PF-05"),
    "S01": ("PF-04", "PF-05", "PF-01"),
    "S02": ("PF-04", "PF-05", "PF-06"),
    "H01": ("PF-01", "PF-03", "PF-06"),
    "H02": ("PF-01", "PF-02", "PF-03", "PF-04", "PF-05", "PF-06"),
    "N01": ("PF-01", "PF-02", "PF-03", "PF-04", "PF-05", "PF-06"),
    "N02": ("PF-01", "PF-02", "PF-03", "PF-04", "PF-05", "PF-06"),
    "V01": ("PF-03", "PF-06", "PF-04", "PF-05"),
    "V02": ("PF-01", "PF-02", "PF-03", "PF-06"),
    "M01": ("PF-01", "PF-02", "PF-03", "PF-04", "PF-05", "PF-06"),
    "M02": ("PF-01", "PF-02", "PF-03", "PF-04", "PF-05", "PF-06"),
}

FUSION_LAYER = {
    "name": "sensor_fusion_orchestrator",
    "consumes": tuple(f.family_id for f in FAMILIES),
    "outputs": ("aligned_multimodal_state", "uncertainty", "missing_sensor_flags", "fusion_report"),
}

def validate_registry() -> None:
    ids = [f.family_id for f in FAMILIES]
    names = [f.name for f in FAMILIES]
    if len(ids) != len(set(ids)) or len(names) != len(set(names)):
        raise ValueError("Pipeline family IDs and names must be unique")
    if len(PRODUCTS) != 6 or len(TOPICS) != 12:
        raise ValueError("PUI89 scope must remain six products × twelve topics")
    if set(TOPIC_FAMILY_ROUTING) != set(TOPICS):
        raise ValueError("Every C01-M02 topic must have a routing rule")
    if any(not set(route).issubset(set(ids)) for route in TOPIC_FAMILY_ROUTING.values()):
        raise ValueError("Topic routing references an unknown pipeline family")
    if set(FUSION_LAYER["consumes"]) != set(ids):
        raise ValueError("Fusion must consume all six pipeline families")
    if any(f.wave not in (1, 2) for f in FAMILIES):
        raise ValueError("Invalid implementation wave")

def workstream_count() -> int:
    return len(PRODUCTS) * len(TOPICS)

def family(name: str) -> PipelineFamily:
    for item in FAMILIES:
        if item.name == name or item.family_id == name:
            return item
    raise KeyError(name)

def routes_for_product(product: str) -> Tuple[str, ...]:
    if product not in PRODUCTS:
        raise KeyError(product)
    return tuple(f.family_id for f in FAMILIES)

def families_for_topic(topic_id: str) -> Tuple[str, ...]:
    try:
        return TOPIC_FAMILY_ROUTING[topic_id]
    except KeyError:
        raise KeyError(topic_id) from None

def iter_workstreams() -> Iterable[Dict[str, str]]:
    for index, product in enumerate(PRODUCTS, start=1):
        for topic in TOPICS:
            yield {"product": product, "topic_id": topic, "workstream_id": f"WS-{index:02d}-{topic}"}

if __name__ == "__main__":
    validate_registry()
    print(f"products={len(PRODUCTS)} topics={len(TOPICS)} workstreams={workstream_count()}")
    for f in FAMILIES:
        print(f"{f.family_id} wave={f.wave} name={f.name}")
    print("fusion=PF-01,PF-02,PF-03,PF-04,PF-05,PF-06")
