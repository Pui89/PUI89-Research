"""Optional ROS 2 bag full serialized-message extraction; requires ROS 2 runtime."""
from pathlib import Path
import base64
from .pipeline_contracts import PipelineBlocked

def inspect_rosbag(uri: str, topic_allowlist: list[str]):
    return extract_rosbag_messages(uri, topic_allowlist, max_messages=0)

def extract_rosbag_messages(uri: str, topic_allowlist: list[str], *, max_messages=10000):
    path=Path(uri)
    if not path.exists(): raise PipelineBlocked("rosbag_path_not_found")
    if not topic_allowlist: raise PipelineBlocked("explicit_topic_allowlist_required")
    try:
        from rosbag2_py import SequentialReader, StorageOptions, ConverterOptions
    except ImportError as exc:
        raise PipelineBlocked("rosbag2_py_not_installed_ros2_extraction_not_executed") from exc
    storage_id="mcap" if path.suffix.lower()==".mcap" else "sqlite3"
    reader=SequentialReader()
    reader.open(StorageOptions(uri=str(path),storage_id=storage_id),
                ConverterOptions(input_serialization_format="cdr",output_serialization_format="cdr"))
    metadata={t.name:t.type for t in reader.get_all_topics_and_types() if t.name in set(topic_allowlist)}
    if not metadata: raise PipelineBlocked("no_allowlisted_topics_found")
    messages=[]; count=0
    while reader.has_next() and (max_messages<=0 or count<max_messages):
        topic, serialized, timestamp_ns=reader.read_next()
        if topic not in metadata: continue
        messages.append({"topic":topic,"message_schema":metadata[topic],
                         "timestamp_ns":int(timestamp_ns),"timestamp_ms":int(timestamp_ns)/1e6,
                         "serialized_cdr_base64":base64.b64encode(bytes(serialized)).decode("ascii"),
                         "serialization":"ROS2_CDR","decoded":False})
        count+=1
    return {"topics":metadata,"messages":messages,"message_count":len(messages),
            "clock_policy":"bag_record_timestamp_ns","status":"SERIALIZED_MESSAGES_EXTRACTED_NOT_DECODED",
            "note":"Raw CDR is preserved. Typed deserialization requires matching ROS 2 message definitions."}
