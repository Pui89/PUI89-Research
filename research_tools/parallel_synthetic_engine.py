#!/usr/bin/env python3
"""Generate deterministic, topic-specific PUI89 synthetic tabular/geometry datasets.

These are structured simulator-style records, not photorealistic images or physical data.
Ground truth is derived only from known generator state and deterministic equations.
"""
from __future__ import annotations
import argparse, hashlib, json, math, random, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

TOPICS = {
"C01": ("Automatic Coconut Appearance-Group Classification under Visual Variations", "appearance_group"),
"C02": ("Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction", "visible_fraction"),
"S01": ("Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation", "traversability"),
"S02": ("Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies", "vibration_source"),
"H01": ("Privacy-Preserving Identity-Free Occupancy Estimation", "occupancy_count"),
"H02": ("Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment", "hazard_state"),
"N01": ("Luggage Handling-Event Reconstruction from Multimodal Sensor Data", "handling_event"),
"N02": ("Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage", "cooling_state"),
"V01": ("Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions", "water_hazard"),
"V02": ("Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention", "risk_state"),
"M01": ("Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment", "mobility_hazard"),
"M02": ("Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults", "stability_state"),
}
SCHEMA = "pui89.synthetic.structured.v1"

def split_for_group(group: str) -> str:
    n = int(hashlib.sha256(group.encode()).hexdigest()[:8], 16) % 100
    return "train" if n < 70 else ("validation" if n < 85 else "test")

def make_record(topic: str, scenario: int, variant: int, rng: random.Random) -> dict:
    group = f"{topic}-scene-{scenario:06d}"
    sid = f"{group}-v{variant:03d}"
    noise = lambda scale: rng.uniform(-scale, scale)
    f, gt, rationale = {}, None, ""
    if topic == "C01":
        # Procedural appearance descriptors; deliberately not biological maturity.
        hue = rng.random(); texture = rng.random(); specular = rng.random()
        groups = ("green-dominant","yellow-dominant","brown-dominant","mixed-or-uncertain")
        idx = 0 if hue < .25 else 1 if hue < .58 else 2 if hue > .86 and texture > .55 else 3
        f = {"hue_index":round(hue,5),"texture_index":round(texture,5),"specular_index":round(specular,5),
             "illumination":round(rng.uniform(.35,1.4),5),"occlusion_fraction":round(rng.uniform(0,.65),5),
             "viewpoint_deg":round(rng.uniform(-80,80),3)}
        gt, rationale = groups[idx], "Deterministic procedural appearance-bin rule; not maturity or harvest readiness."
    elif topic == "C02":
        x,y,z = (rng.uniform(-2,2),rng.uniform(-2,2),rng.uniform(1,5))
        radius = rng.uniform(.10,.22); occ = rng.uniform(0,.9); focal = rng.uniform(500,1200)
        visible = 1.0-occ
        f={"camera_focal_px":round(focal,4),"object_center_camera_m":[round(x,5),round(y,5),round(z,5)],
           "object_radius_m":round(radius,5),"occlusion_fraction":round(occ,5),
           "projected_center_px":[round(focal*x/z,3),round(focal*y/z,3)]}
        gt={"center_camera_m":[round(x,5),round(y,5),round(z,5)],"radius_m":round(radius,5),
            "visible_fraction":round(visible,5),"visibility_state":"visible" if visible>=.25 else "mostly_occluded"}
        rationale="Exact generated 3D object transform and visibility geometry."
    elif topic == "S01":
        slope=rng.uniform(0,38); friction=rng.uniform(.15,1.1); rough=rng.uniform(0,1); robot=rng.choice(["quadruped-light","quadruped-loaded"])
        margin=friction*30-slope-rough*5-(4 if robot.endswith("loaded") else 0)
        f={"slope_deg":round(slope,4),"friction_coefficient":round(friction,5),"roughness_index":round(rough,5),"robot_configuration":robot}
        gt={"traversability":"traversable" if margin>3 else "uncertain" if margin>-5 else "non_traversable","stability_margin_deg_equivalent":round(margin,5)}
        rationale="Deterministic simulator terrain/robot rule; simplified proxy, not validated robot dynamics."
    elif topic == "S02":
        terrain=rng.uniform(0,2.5); imbalance=rng.uniform(0,1.5); motor=rng.uniform(0,1.2); freq=rng.uniform(3,80)
        total=math.sqrt(terrain**2+imbalance**2+motor**2)
        src="terrain_dominant" if terrain>=max(imbalance,motor) else "robot_anomaly_dominant" if max(imbalance,motor)>.8 else "mixed_or_low"
        f={"terrain_vibration_rms":round(terrain+noise(.02),5),"wheel_or_leg_imbalance_rms":round(imbalance+noise(.02),5),
           "motor_vibration_rms":round(motor+noise(.02),5),"dominant_frequency_hz":round(freq,4),"combined_rms":round(total,5)}
        gt={"vibration_source":src,"injected_robot_anomaly":bool(max(imbalance,motor)>.8)}
        rationale="Independent known source amplitudes in generator; measured channels are noisy observations."
    elif topic == "H01":
        count=rng.randint(0,5); zone=rng.choice(["living","kitchen","hall","bedroom"]); obsc=rng.uniform(0,.8)
        f={"depth_occupancy_signal":round(max(0,count*(1-obsc)+noise(.15)),4),"zone":zone,"occlusion_fraction":round(obsc,4),
           "identity_features_present":False,"face_or_biometric_fields_present":False}
        gt={"occupancy_count":count,"zone_occupied":count>0}
        rationale="Simulator agent count and zone state; no identity or biometric ground truth."
    elif topic == "H02":
        leak=rng.random()<.12; overheat=rng.random()<.10; electrical=rng.random()<.08
        fault=rng.choice(["none","humidity_sensor_stuck","water_sensor_dropout","vibration_bias"])
        water=(1.0 if leak else .05)+noise(.04); temp=(78 if overheat else 30)+noise(2); current=(18 if electrical else 4)+noise(.5)
        valid={"water":fault!="water_sensor_dropout","humidity":fault!="humidity_sensor_stuck","vibration":True}
        hazard="water_leak" if leak else "overheat" if overheat else "electrical_overload" if electrical else "none"
        f={"water_signal":round(water,4),"temperature_c":round(temp,4),"current_a":round(current,4),
           "humidity_pct":round(rng.uniform(30,90),3),"sensor_fault":fault,"modality_validity":valid}
        gt={"hazard_state":hazard,"fault_state":fault,"hazard_present":hazard!="none"}
        rationale="Known injected hazard and sensor-fault state; no model-generated labels."
    elif topic == "N01":
        event=rng.choice(["stationary","carry","rolling","lift","set_down","impact_transient"])
        levels={"stationary":.03,"carry":.45,"rolling":.28,"lift":.75,"set_down":.62,"impact_transient":1.5}
        accel=levels[event]+noise(.04); gyro=rng.uniform(0,.8)+(0.5 if event=="carry" else 0)
        f={"acceleration_rms_m_s2":round(accel,5),"angular_rate_rms_rad_s":round(gyro,5),
           "orientation_change_deg":round(rng.uniform(0,70) if event in ("lift","set_down","carry") else rng.uniform(0,4),4),
           "contact_state":event in ("stationary","rolling","set_down")}
        gt={"handling_event":event,"event_boundary_known":True}
        rationale="Known rigid-body event state and generated IMU/contact measurements."
    elif topic == "N02":
        ambient=rng.uniform(18,38); load=rng.uniform(2,18); fan=rng.uniform(.2,1); degraded=rng.random()<.25
        resistance=.9 if degraded else .35
        steady=ambient+load*(resistance/(fan+.15))
        measured=steady+noise(1.2)
        residual=measured-(ambient+load*(.35/(fan+.15)))
        f={"ambient_c":round(ambient,4),"compute_load_w":round(load,4),"fan_command":round(fan,5),
           "temperature_measured_c":round(measured,4),"fan_current_a":round((.7*fan if not degraded else .45*fan)+noise(.02),5)}
        gt={"cooling_state":"degraded" if degraded else "nominal","thermal_model_residual_c":round(residual,5),
            "energy_proxy_w":round(load+.7*fan,5)}
        rationale="Known thermal RC-like parameters and injected cooling degradation; simplified model."
    elif topic == "V01":
        depth=rng.uniform(0,.65); road_slope=rng.uniform(0,12); rain=rng.uniform(0,1); glare=rng.uniform(0,1)
        f={"water_depth_m":round(depth+noise(.01),5),"road_slope_deg":round(road_slope,4),
           "rain_intensity_index":round(rain,4),"glare_index":round(glare,4),"camera_visibility_index":round(1-.45*rain-.35*glare,5)}
        gt={"water_hazard":"high" if depth>=.35 else "moderate" if depth>=.15 else "low",
            "true_water_depth_m":round(depth,5)}
        rationale="Known generated water surface relative to road plane; synthetic geometry proxy."
    elif topic == "V02":
        hazard=rng.random()<.3; fault=rng.choice(["none","camera_dropout","range_stale","clock_offset"])
        risk=(.85 if hazard else .12)+noise(.04); available={"camera":fault!="camera_dropout","range":fault!="range_stale","vehicle_state":True}
        stamps={"camera_ms":1000+rng.randint(-10,10),"range_ms":1000+rng.randint(-30,30),"vehicle_state_ms":1000}
        f={"camera_risk_signal":round(risk+noise(.03),5),"range_m":round(rng.uniform(2,60),4),
           "vehicle_speed_m_s":round(rng.uniform(0,35),4),"modality_available":available,"timestamps_ms":stamps,"injected_fault":fault}
        gt={"risk_state":"hazard" if hazard else "nominal","abstention_required":fault!="none" and not all(available.values()),"fault_state":fault}
        rationale="Known simulated hazard, asynchronous timestamps and injected modality fault."
    elif topic == "M01":
        depth=rng.uniform(0,.5); speed=rng.uniform(0,18); visibility=rng.uniform(.2,1)
        f={"estimated_water_surface_offset_m":round(depth+noise(.015),5),"road_plane_pitch_deg":round(rng.uniform(-8,8),4),
           "rider_speed_m_s":round(speed,4),"visibility_index":round(visibility,4)}
        gt={"true_flood_depth_m":round(depth,5),"mobility_hazard":"high" if depth>=.25 or (depth>=.15 and speed>8) else "moderate" if depth>=.1 else "low"}
        rationale="Known simulated water surface and road plane; hazard threshold is a research assumption, not safety advice."
    elif topic == "M02":
        lean=rng.uniform(0,45); lateral=rng.uniform(0,8); speed=rng.uniform(0,22); fault=rng.choice(["none","imu_bias","imu_dropout"])
        measured=lean+(2.5 if fault=="imu_bias" else 0)+noise(.5)
        margin=45-lean-.8*lateral-.25*speed
        state="unstable" if margin<8 else "stable"
        f={"lean_angle_measured_deg":round(measured,4),"lateral_acceleration_m_s2":round(lateral,4),
           "speed_m_s":round(speed,4),"imu_fault":fault,"yaw_rate_rad_s":round(rng.uniform(0,1.2),5)}
        gt={"stability_state":state,"stability_margin_deg_proxy":round(margin,5),"sensor_fault_state":fault}
        rationale="Known simulated state and injected IMU fault; proxy dynamics require later physical validation."
    return {"schema":SCHEMA,"topic_id":topic,"topic_title":TOPICS[topic][0],
            "sample_id":sid,"scenario_group_id":group,"split":split_for_group(group),
            "variant_index":variant,"features":f,"ground_truth":gt,
            "ground_truth_provenance":{"source":"deterministic_generator_state_and_rules","rationale":rationale,
              "human_annotation":False,"manual_correction":False,"ai_pseudo_label":False},
            "evidence_class":"SYNTHETIC_ONLY","physical_validated":False}

def generate(args):
    out=Path(args.output_dir); out.mkdir(parents=True,exist_ok=True)
    started=time.perf_counter(); summary={"schema":SCHEMA,"generated_utc":datetime.now(timezone.utc).isoformat(),
      "seed":args.seed,"scenarios_per_topic":args.scenarios,"variants_per_scenario":args.variants,
      "total_records":0,"topics":{},"limitations":["Structured numeric/geometry records only; no rendered RGB images, videos, CAD meshes or real sensor captures.",
      "Synthetic labels validate software/data plumbing, not real-world accuracy or physical safety.",
      "All physics and thresholds are simplified hypotheses requiring independent validation."]}
    for topic in TOPICS:
        path=out/f"{topic}.jsonl"; counts=Counter(); split_groups={"train":set(),"validation":set(),"test":set()}
        with path.open("w",encoding="utf-8") as stream:
            for s in range(args.scenarios):
                for v in range(args.variants):
                    rng=random.Random(args.seed + int(hashlib.sha256(f"{topic}:{s}:{v}".encode()).hexdigest()[:8],16))
                    row=make_record(topic,s,v,rng)
                    stream.write(json.dumps(row,sort_keys=True,separators=(",",":"),ensure_ascii=False)+"\n")
                    counts[row["split"]]+=1; split_groups[row["split"]].add(row["scenario_group_id"])
        raw=path.read_bytes()
        summary["topics"][topic]={"title":TOPICS[topic][0],"path":path.name,"records":sum(counts.values()),
          "split_records":dict(counts),"split_groups":{k:len(v) for k,v in split_groups.items()},
          "sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw)}
        summary["total_records"]+=sum(counts.values())
    summary["duration_seconds"]=round(time.perf_counter()-started,6)
    summary["records_per_second"]=round(summary["total_records"]/max(summary["duration_seconds"],1e-9),2)
    summary["status"]="SYNTHETIC_DATA_GENERATED_NOT_MODEL_TRAINED"
    manifest=out/"manifest.json"; manifest.write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2,ensure_ascii=False))
    return 0

def audit(args):
    root = Path(args.dataset_dir).resolve()
    problems = []
    total = 0
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        print(json.dumps({"status": "FAIL", "problems": ["manifest_missing"]}, indent=2))
        return 1
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "FAIL", "problems": [f"manifest_invalid:{exc}"]}, indent=2))
        return 1
    if manifest.get("schema") != SCHEMA:
        problems.append("manifest_schema_mismatch")
    if set(manifest.get("topics", {})) != set(TOPICS):
        problems.append("manifest_topic_registry_mismatch")
    topic_reports = {}
    for topic in TOPICS:
        meta = manifest.get("topics", {}).get(topic)
        if not isinstance(meta, dict):
            problems.append(f"{topic}:manifest_entry_missing")
            continue
        rel = Path(str(meta.get("path", "")))
        if not meta.get("path") or rel.is_absolute() or ".." in rel.parts:
            problems.append(f"{topic}:unsafe_manifest_path")
            continue
        p = (root / rel).resolve()
        if root not in p.parents or not p.is_file():
            problems.append(f"{topic}:dataset_file_missing_or_outside_root")
            continue
        raw = p.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if digest != meta.get("sha256"):
            problems.append(f"{topic}:sha256_mismatch")
        seen = set()
        group_splits = {}
        counts = Counter()
        count = 0
        for line_number, line in enumerate(raw.decode("utf-8").splitlines(), start=1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                problems.append(f"{topic}:invalid_json_line:{line_number}")
                continue
            count += 1
            if row.get("schema") != SCHEMA or row.get("topic_id") != topic:
                problems.append(f"{topic}:schema_or_topic_mismatch:{line_number}")
            sid, group, split = row.get("sample_id"), row.get("scenario_group_id"), row.get("split")
            if not isinstance(sid, str) or not sid or sid in seen:
                problems.append(f"{topic}:missing_or_duplicate_sample_id:{line_number}")
            else:
                seen.add(sid)
            if not isinstance(group, str) or not group.startswith(f"{topic}-scene-"):
                problems.append(f"{topic}:invalid_scenario_group:{line_number}")
            if split not in ("train", "validation", "test"):
                problems.append(f"{topic}:invalid_split:{line_number}")
            else:
                counts[split] += 1
                if isinstance(group, str) and split != split_for_group(group):
                    problems.append(f"{topic}:non_deterministic_group_split:{line_number}")
            if isinstance(group, str):
                group_splits.setdefault(group, set()).add(split)
            provenance = row.get("ground_truth_provenance", {})
            if provenance.get("source") != "deterministic_generator_state_and_rules":
                problems.append(f"{topic}:unsupported_gt_provenance:{line_number}")
            if any(provenance.get(k) is not False for k in
                   ("human_annotation", "manual_correction", "ai_pseudo_label")):
                problems.append(f"{topic}:forbidden_label_source:{line_number}")
            if row.get("evidence_class") != "SYNTHETIC_ONLY" or row.get("physical_validated") is not False:
                problems.append(f"{topic}:invalid_evidence_class:{line_number}")
            if not isinstance(row.get("features"), dict) or not isinstance(row.get("ground_truth"), dict):
                problems.append(f"{topic}:invalid_features_or_ground_truth:{line_number}")
            elif TOPICS[topic][1] not in row["ground_truth"]:
                problems.append(f"{topic}:missing_canonical_target:{line_number}")
            if row.get("topic_title") != TOPICS[topic][0]:
                problems.append(f"{topic}:topic_title_mismatch:{line_number}")
        if count != meta.get("records"):
            problems.append(f"{topic}:record_count_mismatch")
        if set(counts) != {"train", "validation", "test"}:
            problems.append(f"{topic}:missing_split")
        if any(len(v) != 1 for v in group_splits.values()):
            problems.append(f"{topic}:scenario_group_leakage")
        if len(group_splits) != int(manifest.get("scenarios_per_topic", -1)):
            problems.append(f"{topic}:scenario_group_count_mismatch")
        topic_reports[topic] = {"records": count, "sha256": digest,
                                "split_records": dict(counts), "scenario_groups": len(group_splits)}
        total += count
    if total != manifest.get("total_records"):
        problems.append("manifest_total_record_count_mismatch")
    result = {
        "status": "PASS" if not problems else "FAIL",
        "topics": len(topic_reports),
        "records_audited": total,
        "topic_reports": topic_reports,
        "problems": problems,
        "scope": "Integrity, schema, provenance, exact registry, file containment and split-leakage audit only; not scientific or physical validation."
    }
    print(json.dumps(result, indent=2))
    return 0 if not problems else 1

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest="command",required=True)
    g=sub.add_parser("generate"); g.add_argument("--scenarios",type=int,default=100); g.add_argument("--variants",type=int,default=3)
    g.add_argument("--seed",type=int,default=8901); g.add_argument("--output-dir",default="datasets/synthetic/structured_v1")
    a=sub.add_parser("audit"); a.add_argument("--dataset-dir",default="datasets/synthetic/structured_v1")
    args=p.parse_args()
    if args.scenarios<20 or args.variants<1: p.error("scenarios must be >=20 and variants >=1")
    return generate(args) if args.command=="generate" else audit(args)
if __name__=="__main__": raise SystemExit(main())
