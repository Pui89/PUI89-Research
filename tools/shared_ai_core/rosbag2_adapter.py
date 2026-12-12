"""Optional ROS 2 bag extraction boundary; requires an existing ROS 2 runtime."""
from pathlib import Path
from .pipeline_contracts import PipelineBlocked
def inspect_rosbag(uri: str, topic_allowlist: list[str]):
    path=Path(uri)
    if not path.exists(): raise PipelineBlocked("rosbag_path_not_found")
    if not topic_allowlist: raise PipelineBlocked("explicit_topic_allowlist_required")
    try: from rosbag2_py import SequentialReader, StorageOptions, ConverterOptions
    except ImportError as exc: raise PipelineBlocked("rosbag2_py_not_installed_ros2_extraction_not_executed") from exc
    reader=SequentialReader(); storage_id="mcap" if path.suffix.lower()==".mcap" else "sqlite3"
    reader.open(StorageOptions(uri=str(path),storage_id=storage_id),ConverterOptions(input_serialization_format="cdr",output_serialization_format="cdr"))
    topics=[t.name for t in reader.get_all_topics_and_types() if t.name in set(topic_allowlist)]
    if not topics: raise PipelineBlocked("no_allowlisted_topics_found")
    return {"topics":topics,"reader":"rosbag2_py","status":"TOPIC_INDEXED_MESSAGE_EXTRACTION_NOT_YET_IMPLEMENTED"}
