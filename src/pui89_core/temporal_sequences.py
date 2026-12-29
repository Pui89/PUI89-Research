"""Deterministic temporal packaging and sensor-clock alignment for synthetic scenes.
Exports ROS 2-friendly JSONL/CSV records, not rosbag2. Sensor proxies are idealized.
"""
from __future__ import annotations
import csv, hashlib, io, json, math, random
from pathlib import Path
from typing import Any
from .topic_generators import TOPIC_PRODUCTS, generate_topic_records
from .visual_scenes import render_scene

SCHEMA_VERSION = 1
SENSOR_NAMES = ("camera", "depth", "lidar_proxy", "imu_proxy")

def _jsonl(rows):
    return ("".join(json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n" for x in rows)).encode()

def _csv_bytes(rows):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue().encode()

def _sensor_payload(record, geometry):
    inputs = record["inputs"]
    imu_keys = ("imu_accel_xyz_mps2", "imu_angular_speed_rad_s", "body_roll_deg", "body_pitch_deg", "roll_rate_deg_s")
    imu = {k: inputs[k] for k in imu_keys if k in inputs}
    points = []
    for obj in geometry["objects"]:
        x0, y0, x1, y1 = obj["bbox_xyxy"]
        points.append({"x_image_norm": round(((x0+x1)/2)/geometry["width"], 6),
                       "y_image_norm": round(((y0+y1)/2)/geometry["height"], 6),
                       "z_declared_layer_m": obj["depth_m"], "class_id": obj["class_id"],
                       "source_object": obj["object_name"]})
    return {"lidar_proxy": {"status":"SYNTHETIC_GEOMETRY_PROXY_NOT_LIDAR","points":points},
            "imu_proxy": {"status":"IDEALIZED_INPUT_FIELDS_ONLY" if imu else "NOT_MODELED","values":imu}}

def generate_temporal_dataset(topic_code, count=30, seed=89, out_dir="artifacts/temporal_synthetic",
                              frame_period_s=0.1, sync_tolerance_s=0.025):
    code=topic_code.upper()
    if code not in TOPIC_PRODUCTS: raise ValueError(f"unknown topic: {topic_code}")
    if not isinstance(seed, int) or isinstance(seed, bool): raise ValueError("seed must be an integer")
    if not isinstance(count, int) or isinstance(count, bool) or not 1 <= count <= 10000: raise ValueError("count must be an integer between 1 and 10000")
    if isinstance(frame_period_s, bool) or not isinstance(frame_period_s, (int, float)) or not math.isfinite(frame_period_s) or not 0.001 <= frame_period_s <= 10: raise ValueError("frame_period_s must be finite and between 0.001 and 10")
    if isinstance(sync_tolerance_s, bool) or not isinstance(sync_tolerance_s, (int, float)) or not math.isfinite(sync_tolerance_s) or not 0 <= sync_tolerance_s <= frame_period_s/2: raise ValueError("sync_tolerance_s must be finite and between 0 and half the frame period")
    root=Path(out_dir)/code/f"seed_{seed}"; root.mkdir(parents=True,exist_ok=True)
    records=generate_topic_records(code,count,seed)
    rng=random.Random(seed ^ 0x89A5)
    # Keep clock jitter below 20% of the frame period so each sensor stream
    # remains strictly ordered even at the minimum supported frame period.
    offset_limit=min(0.02, frame_period_s*0.2)
    offsets={name:[rng.uniform(-offset_limit,offset_limit) for _ in records] for name in SENSOR_NAMES}
    sync_rows=[]; topic_rows=[]; point_rows=[]; file_entries=[]; frame_file_entries=[]
    for i,record in enumerate(records):
        base_t=round(0.02+i*frame_period_s,9); sample_dir=root/f"sample_{i:06d}"; sample_dir.mkdir(parents=True,exist_ok=True)
        rendered=render_scene(code,record); geometry=json.loads(rendered["geometry.json"]); payloads=_sensor_payload(record,geometry)
        sample_files={}
        for filename,data in rendered.items():
            path=sample_dir/filename; path.write_bytes(data)
            sample_files[filename]={"path":str(path.relative_to(root)),"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)}
            frame_file_entries.append({"path":str(path.relative_to(root)),"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)})
        times={name:round(base_t+offsets[name][i],9) for name in SENSOR_NAMES}
        deltas={name:round(times[name]-base_t,9) for name in SENSOR_NAMES}
        max_delta=max(abs(v) for v in deltas.values())
        sync_rows.append({"sequence_id":record["sequence_id"],"sample_index":i,"reference_timestamp_s":base_t,
            **{f"{n}_timestamp_s":times[n] for n in SENSOR_NAMES},
            **{f"{n}_offset_s":deltas[n] for n in SENSOR_NAMES},
            "max_abs_offset_s":round(max_delta,9),"within_tolerance":max_delta<=sync_tolerance_s,
            "tolerance_s":sync_tolerance_s})
        topic_rows.append({"schema_version":SCHEMA_VERSION,"topic":f"/pui89/{code.lower()}/camera",
            "timestamp_s":times["camera"],"timestamp_ns":round(times["camera"]*1_000_000_000),
            "frame_id":f"{code.lower()}_camera","sequence_id":record["sequence_id"],"sample_index":i,
            "encoding":"PPM_P6","data_class":"SYNTHETIC","payload_file":sample_files["rgb.ppm"]["path"]})
        for j,point in enumerate(payloads["lidar_proxy"]["points"]):
            point_rows.append({"sequence_id":record["sequence_id"],"sample_index":i,
                "timestamp_s":times["lidar_proxy"],"point_index":j,**point})
    streams=[]
    for row in sync_rows:
        i=row["sample_index"]; rec=records[i]; folder=root/f"sample_{i:06d}"
        geom=json.loads((folder/"geometry.json").read_text()); proxy=_sensor_payload(rec,geom)
        for sensor in SENSOR_NAMES:
            if sensor=="camera": payload={"file":str((folder/"rgb.ppm").relative_to(root)),"encoding":"PPM_P6"}
            elif sensor=="depth": payload={"file":str((folder/"depth.pgm").relative_to(root)),"encoding":"PGM_P5_16BIT","calibrated":False}
            elif sensor=="lidar_proxy": payload=proxy["lidar_proxy"]
            else: payload=proxy["imu_proxy"]
            t=row[f"{sensor}_timestamp_s"]
            streams.append({"schema_version":SCHEMA_VERSION,"topic":f"/pui89/{code.lower()}/{sensor}",
                "timestamp_s":t,"timestamp_ns":round(t*1_000_000_000),"frame_id":f"{code.lower()}_{sensor}",
                "sequence_id":rec["sequence_id"],"sample_index":i,"data_class":"SYNTHETIC","payload":payload})
    def write(name,data):
        path=root/name; path.write_bytes(data)
        file_entries.append({"path":name,"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)})
    write("sensor_sync.csv",_csv_bytes(sync_rows))
    write("ros2_compatible_topics.jsonl",_jsonl(streams))
    write("lidar_geometry_proxy.jsonl",_jsonl(point_rows))
    write("ground_truth.jsonl",_jsonl(records))
    manifest={"manifest_version":1,"topic_code":code,"product":TOPIC_PRODUCTS[code],"seed":seed,
        "record_count":count,"frame_period_s":frame_period_s,"sync_tolerance_s":sync_tolerance_s,
        "sensor_names":list(SENSOR_NAMES),"sensor_offsets_are_synthetic":True,"clock_offset_bound_s":offset_limit,"lidar_is_geometry_proxy":True,
        "imu_is_idealized_input_proxy":True,"ros2_bag_created":False,"human_annotation":False,
        "pseudo_labels":False,"ai_predictions_are_ground_truth":False,"training_authorized":False,
        "sequence_semantics":"independent_single_sample_scenes_not_temporal_trajectories",
        "sequence_count":count,"sequence_boundary_rule":"each independently sampled scene has a unique sequence_id; temporal windows and cross-sample trajectory claims are prohibited until correlated trajectory generation is implemented",
        "sync_pass_count":sum(x["within_tolerance"] for x in sync_rows),
        "sync_fail_count":sum(not x["within_tolerance"] for x in sync_rows),"files":file_entries,"frame_files":frame_file_entries,
        "evidence_status":"TEMPORAL_SYNTHETIC_EXPORT_NOT_CALIBRATED_NOT_PHYSICALLY_VALIDATED"}
    raw=(json.dumps(manifest,sort_keys=True,indent=2)+"\n").encode(); (root/"manifest.json").write_bytes(raw)
    return {"topic_code":code,"record_count":count,"output_dir":str(root),
        "sync_pass_count":manifest["sync_pass_count"],"sync_fail_count":manifest["sync_fail_count"],
        "manifest_sha256":hashlib.sha256(raw).hexdigest(),"training_authorized":False,
        "ros2_bag_created":False,"evidence_status":manifest["evidence_status"]}
