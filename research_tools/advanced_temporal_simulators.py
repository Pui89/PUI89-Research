#!/usr/bin/env python3
"""CPU-only temporal simulators for S02, H02, N01, V02 and M02.

This produces time-series observations and separate simulator-oracle labels.
It is a synthetic research dataset generator, not a validated physical model.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import random
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = "pui89.temporal.synthetic.v1"
TOPICS = ("S02", "H02", "N01", "V02", "M02")

def _split(group: str) -> str:
    value = int(hashlib.sha256(group.encode()).hexdigest()[:8], 16) % 100
    return "train" if value < 70 else "validation" if value < 85 else "test"

def _noise(rng, sigma):
    return rng.gauss(0.0, sigma)

def _s02(rng, steps):
    dt = 0.005
    f_terrain, f_gait, f_motor = (rng.uniform(3, 18), rng.uniform(18, 32), rng.uniform(35, 75))
    a_terrain, a_gait, a_motor = (rng.uniform(.1, 1.2), rng.uniform(.1, .8), rng.uniform(.05, .7))
    fault = rng.choice(("none", "bearing_impulse", "motor_amplitude_drift"))
    signals = [[], [], []]
    oracle_sources = {"terrain": [], "gait": [], "motor": [], "fault": []}
    source_energy = {"terrain": 0.0, "gait": 0.0, "motor": 0.0, "fault": 0.0}
    for i in range(steps):
        t = i * dt
        terrain = a_terrain * math.sin(2*math.pi*f_terrain*t)
        gait = a_gait * math.sin(2*math.pi*f_gait*t + .2)
        motor_amp = a_motor * (1.0 + .5*t/max(dt*steps, dt)) if fault == "motor_amplitude_drift" else a_motor
        motor = motor_amp * math.sin(2*math.pi*f_motor*t + .5)
        impulse = (1.1 * math.exp(-((i % 64)-8)**2/5.0)) if fault == "bearing_impulse" else 0.0
        oracle_sources["terrain"].append(round(terrain, 6))
        oracle_sources["gait"].append(round(gait, 6))
        oracle_sources["motor"].append(round(motor, 6))
        oracle_sources["fault"].append(round(impulse, 6))
        source_energy["terrain"] += terrain**2
        source_energy["gait"] += gait**2
        source_energy["motor"] += motor**2
        source_energy["fault"] += impulse**2
        mixtures = (
            terrain + .45*gait + .20*motor + impulse,
            .25*terrain + gait + .35*motor + .5*impulse,
            .35*terrain + .20*gait + motor + .8*impulse,
        )
        for axis, value in enumerate(mixtures):
            signals[axis].append(round(value + _noise(rng, .035), 6))
    dominant = max(source_energy, key=source_energy.get)
    return {
        "features": {"sample_rate_hz": 200.0, "sensor_axes": signals},
        "ground_truth": {"dominant_source": dominant, "source_energy": source_energy,
                         "source_waveforms": oracle_sources,
                         "injected_fault_state": fault, "sample_interval_s": dt},
        "ground_truth_rationale": "Known independently generated source waveforms and injected fault."
    }

def _h02(rng, steps):
    hazards = ("none", "water_leak", "overheat", "electrical_overload")
    hazard = rng.choices(hazards, weights=(.58, .16, .14, .12))[0]
    start = rng.randint(steps//5, steps//2)
    duration = rng.randint(max(5, steps//8), max(6, steps//3)) if hazard != "none" else 0
    fault = rng.choice(("none", "water_dropout", "temperature_stuck", "current_bias"))
    water, temp, current, valid = [], [], [], []
    for i in range(steps):
        active = hazard != "none" and start <= i < min(steps, start+duration)
        w = (1.0 if active and hazard == "water_leak" else .05) + _noise(rng, .025)
        t = (74.0 if active and hazard == "overheat" else 29.0) + _noise(rng, .7)
        a = (17.0 if active and hazard == "electrical_overload" else 3.5) + _noise(rng, .25)
        if fault == "water_dropout": w = None
        if fault == "temperature_stuck": t = 29.0
        if fault == "current_bias": a += 3.0
        water.append(None if w is None else round(w, 5))
        temp.append(round(t, 4)); current.append(round(a, 4))
        valid.append({"water": fault != "water_dropout", "temperature": True, "current": True})
    return {
        "features": {"water_signal": water, "temperature_c": temp,
                     "current_a": current, "modality_validity": valid},
        "ground_truth": {"hazard_state": hazard, "hazard_start_index": start if duration else None,
                         "hazard_end_index": min(steps, start+duration) if duration else None,
                         "sensor_fault_state": fault},
        "ground_truth_rationale": "Known hazard event interval and independently injected sensor fault."
    }

def _n01(rng, steps):
    labels = ("stationary", "carry", "rolling", "lift", "set_down", "impact_transient")
    segments = []
    cursor = 0
    while cursor < steps:
        label = rng.choice(labels)
        length = min(steps-cursor, rng.randint(8, 24))
        segments.append((cursor, cursor+length, label))
        cursor += length
    accel, gyro, contact, boundaries, frame_labels = [], [], [], [], [""]*steps
    levels = {"stationary": .03, "carry": .45, "rolling": .28,
              "lift": .75, "set_down": .62, "impact_transient": 1.5}
    for begin, end, label in segments:
        boundaries.append({"start_index": begin, "end_index": end, "event": label})
        for i in range(begin, end):
            phase = (i-begin)/max(1, end-begin)
            pulse = math.exp(-((phase-.5)/.12)**2)
            a = levels[label] + _noise(rng, .035)
            if label in ("lift", "set_down"): a += .25*pulse
            if label == "impact_transient": a += 1.1*pulse
            g = rng.uniform(.1, .8) + (.35 if label == "carry" else 0) + _noise(rng, .025)
            accel.append(round(a, 5)); gyro.append(round(g, 5))
            contact.append(label in ("stationary", "rolling", "set_down"))
            frame_labels[i] = label
    return {
        "features": {"sample_rate_hz": 50.0, "acceleration_rms_m_s2": accel,
                     "angular_rate_rms_rad_s": gyro, "contact_state": contact},
        "ground_truth": {"frame_event_labels": frame_labels, "event_boundaries": boundaries},
        "ground_truth_rationale": "Rigid-body handling-event sequence and exact simulator segment boundaries."
    }

def _v02(rng, steps):
    hazard = rng.random() < .3
    start = rng.randint(steps//5, steps//2) if hazard else None
    duration = rng.randint(max(4, steps//8), max(5, steps//3)) if hazard else 0
    fault = rng.choice(("none", "camera_dropout", "range_stale", "clock_offset"))
    camera, ranges, speed, timestamps, valid, risk_states = [], [], [], [], [], []
    for i in range(steps):
        active = bool(hazard and start <= i < min(steps, start+duration))
        base_risk = .84 if active else .12
        camera.append(round(base_risk + _noise(rng, .04), 5))
        ranges.append(round(rng.uniform(2, 60), 4))
        speed.append(round(rng.uniform(0, 30), 4))
        cam_t = i*50 + rng.randint(-8, 8)
        range_t = i*50 + rng.randint(-25, 25)
        if fault == "camera_dropout": camera[-1] = None
        if fault == "range_stale" and i > 0: ranges[-1] = ranges[-2]
        if fault == "clock_offset": cam_t += 120
        timestamps.append({"camera_ms": cam_t, "range_ms": range_t, "vehicle_ms": i*50})
        valid.append({"camera": fault != "camera_dropout", "range": fault != "range_stale", "vehicle": True})
        risk_states.append("hazard" if active else "nominal")
    return {
        "features": {"camera_risk_signal": camera, "range_m": ranges,
                     "vehicle_speed_m_s": speed, "timestamps_ms": timestamps,
                     "modality_validity": valid},
        "ground_truth": {"risk_state_sequence": risk_states,
                         "hazard_present": hazard,
                         "hazard_start_index": start,
                         "hazard_end_index": min(steps, start+duration) if hazard else None,
                         "sensor_fault_state": fault,
                         "abstention_required": fault in ("camera_dropout", "range_stale", "clock_offset")},
        "ground_truth_rationale": "Independent simulated hazard event, timestamp jitter and injected modality fault."
    }

def _m02(rng, steps):
    speed = rng.uniform(5, 18)
    fault = rng.choice(("none", "imu_bias", "imu_dropout"))
    steering, yaw, roll, lateral, imu_roll, validity = [], [], [], [], [], []
    roll_state = 0.0
    for i in range(steps):
        delta = .08*math.sin(i/17.0) + .025*math.sin(i/5.0)
        yaw_rate = speed/1.35 * math.tan(delta)
        lateral_acc = speed*yaw_rate
        desired_roll = math.atan2(lateral_acc, 9.81)
        roll_state += .18*(desired_roll-roll_state) + _noise(rng, .001)
        measured = roll_state + _noise(rng, .008)
        if fault == "imu_bias": measured += .06
        if fault == "imu_dropout" and i % 7 == 0: measured = None
        steering.append(round(delta, 6)); yaw.append(round(yaw_rate, 6))
        roll.append(round(roll_state, 6)); lateral.append(round(lateral_acc, 6))
        imu_roll.append(None if measured is None else round(measured, 6))
        validity.append(measured is not None)
    stability = ["unstable" if abs(phi) > math.radians(28) or abs(a_lat) > 5.5 else "stable"
                 for phi, a_lat in zip(roll, lateral)]
    return {
        "features": {"speed_m_s": round(speed, 5), "steering_rad": steering,
                     "yaw_rate_rad_s": yaw, "lateral_acceleration_m_s2": lateral,
                     "imu_roll_measured_rad": imu_roll, "imu_valid": validity},
        "ground_truth": {"roll_angle_rad": roll, "stability_state": stability,
                         "sensor_fault_state": fault},
        "ground_truth_rationale": "Declared simplified single-track kinematic proxy and independent IMU fault injection."
    }

GENERATORS = {"S02": _s02, "H02": _h02, "N01": _n01, "V02": _v02, "M02": _m02}

def make_record(topic, scenario, seed, steps):
    group = f"{topic}-episode-{scenario:07d}"
    rng_seed = int(hashlib.sha256(f"{seed}:{group}".encode()).hexdigest()[:16], 16)
    rng = random.Random(rng_seed)
    payload = GENERATORS[topic](rng, steps)
    return {
        "schema": SCHEMA, "topic_id": topic, "sample_id": group,
        "scenario_group_id": group, "split": _split(group),
        "features": payload["features"], "ground_truth": payload["ground_truth"],
        "ground_truth_provenance": {
            "source": "deterministic_temporal_simulator_state_and_rules",
            "rationale": payload["ground_truth_rationale"],
            "human_annotation": False, "manual_correction": False, "ai_pseudo_label": False
        },
        "evidence_class": "SYNTHETIC_ONLY", "physical_validated": False
    }

def generate(args):
    root = Path(args.output_dir); root.mkdir(parents=True, exist_ok=True)
    manifest = {
        "schema": SCHEMA, "seed": args.seed, "scenarios_per_topic": args.scenarios,
        "steps_per_sequence": args.steps, "topics": {}, "total_records": 0,
        "evidence_class": "SYNTHETIC_ONLY",
        "limitations": ["Simplified synthetic temporal models; not calibrated physical sensor simulators.",
                       "Oracle labels are stored separately from model-observable features.",
                       "No human labels, manual corrections or AI pseudo-labels."]
    }
    for topic in TOPICS:
        path = root / f"{topic}.jsonl"; counts = Counter()
        with path.open("w", encoding="utf-8") as stream:
            for scenario in range(args.scenarios):
                row = make_record(topic, scenario, args.seed, args.steps)
                stream.write(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n")
                counts[row["split"]] += 1
        raw = path.read_bytes()
        manifest["topics"][topic] = {"path": path.name, "records": sum(counts.values()),
            "sha256": hashlib.sha256(raw).hexdigest(), "split_records": dict(counts)}
        manifest["total_records"] += sum(counts.values())
    manifest["generated_utc"] = datetime.now(timezone.utc).isoformat()
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "TEMPORAL_SYNTHETIC_DATA_GENERATED",
                      "topics": len(TOPICS), "records": manifest["total_records"],
                      "output_dir": str(root), "evidence_class": "SYNTHETIC_ONLY"}, indent=2))
    return 0

def audit(args):
    root = Path(args.dataset_dir).resolve()
    problems, total = [], 0
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        print(json.dumps({"status": "FAIL", "problems": ["manifest_missing"]}, indent=2)); return 1
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema") != SCHEMA or set(manifest.get("topics", {})) != set(TOPICS):
        problems.append("manifest_schema_or_topic_registry_mismatch")
    for topic in TOPICS:
        meta = manifest.get("topics", {}).get(topic)
        if not isinstance(meta, dict): problems.append(f"{topic}:manifest_entry_missing"); continue
        rel = Path(str(meta.get("path", "")))
        if not meta.get("path") or rel.is_absolute() or ".." in rel.parts:
            problems.append(f"{topic}:unsafe_path"); continue
        path = (root / rel).resolve()
        if root not in path.parents or not path.is_file():
            problems.append(f"{topic}:file_missing_or_outside_root"); continue
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != meta.get("sha256"):
            problems.append(f"{topic}:sha256_mismatch")
        rows = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
        if len(rows) != meta.get("records"): problems.append(f"{topic}:record_count_mismatch")
        groups = {}
        for row in rows:
            if row.get("schema") != SCHEMA or row.get("topic_id") != topic:
                problems.append(f"{topic}:schema_or_topic_mismatch")
            group, split = row.get("scenario_group_id"), row.get("split")
            if not isinstance(group, str) or not group:
                problems.append(f"{topic}:invalid_scenario_group")
            elif split != _split(group):
                problems.append(f"{topic}:invalid_or_non_deterministic_split")
            if isinstance(group, str):
                groups.setdefault(group, set()).add(split)
            if row.get("sample_id") != group:
                problems.append(f"{topic}:sample_group_identity_mismatch")
            features, oracle = row.get("features"), row.get("ground_truth")
            if not isinstance(features, dict) or not isinstance(oracle, dict):
                problems.append(f"{topic}:invalid_record_payload")
                continue
            steps = int(manifest.get("steps_per_sequence", 0))
            sequence_fields = {
                "S02": (("sensor_axes", 3),),
                "H02": (("water_signal", steps), ("temperature_c", steps), ("current_a", steps), ("modality_validity", steps)),
                "N01": (("acceleration_rms_m_s2", steps), ("angular_rate_rms_rad_s", steps), ("contact_state", steps)),
                "V02": (("camera_risk_signal", steps), ("range_m", steps), ("vehicle_speed_m_s", steps), ("timestamps_ms", steps), ("modality_validity", steps)),
                "M02": (("steering_rad", steps), ("yaw_rate_rad_s", steps), ("lateral_acceleration_m_s2", steps), ("imu_roll_measured_rad", steps), ("imu_valid", steps)),
            }
            for field, expected in sequence_fields[topic]:
                value = features.get(field)
                if not isinstance(value, list) or len(value) != expected:
                    problems.append(f"{topic}:invalid_sequence_length:{field}")
                elif topic == "S02" and any(not isinstance(axis, list) or len(axis) != steps for axis in value):
                    problems.append(f"{topic}:invalid_sensor_axis_sequence_length")
            if topic == "N01" and len(oracle.get("frame_event_labels", [])) != steps:
                problems.append(f"{topic}:invalid_event_label_sequence_length")
            if topic == "V02" and len(oracle.get("risk_state_sequence", [])) != steps:
                problems.append(f"{topic}:invalid_risk_sequence_length")
            if topic == "M02" and (len(oracle.get("roll_angle_rad", [])) != steps or
                                   len(oracle.get("stability_state", [])) != steps):
                problems.append(f"{topic}:invalid_stability_oracle_sequence_length")
            forbidden_feature_keys = {"injected_fault", "sensor_fault_state", "ground_truth", "oracle_state"}
            if forbidden_feature_keys.intersection(features):
                problems.append(f"{topic}:oracle_or_fault_identifier_in_features")
            prov = row.get("ground_truth_provenance", {})
            if prov.get("source") != "deterministic_temporal_simulator_state_and_rules":
                problems.append(f"{topic}:invalid_gt_source")
            if any(prov.get(k) is not False for k in ("human_annotation", "manual_correction", "ai_pseudo_label")):
                problems.append(f"{topic}:forbidden_label_source")
            if row.get("evidence_class") != "SYNTHETIC_ONLY" or row.get("physical_validated") is not False:
                problems.append(f"{topic}:invalid_evidence_class")
            if not isinstance(row.get("features"), dict) or not isinstance(row.get("ground_truth"), dict):
                problems.append(f"{topic}:invalid_record_payload")
        if any(len(v) != 1 for v in groups.values()): problems.append(f"{topic}:group_split_leakage")
        total += len(rows)
    if total != manifest.get("total_records"): problems.append("manifest_total_count_mismatch")
    result = {"status": "PASS" if not problems else "FAIL", "topics": len(TOPICS),
              "records_audited": total, "problems": problems,
              "scope": "Temporal data integrity only; not model evaluation or physical validation."}
    print(json.dumps(result, indent=2)); return 0 if not problems else 1

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    gen = sub.add_parser("generate")
    gen.add_argument("--scenarios", type=int, default=200)
    gen.add_argument("--steps", type=int, default=128)
    gen.add_argument("--seed", type=int, default=8901)
    gen.add_argument("--output-dir", default="datasets/synthetic/temporal_v1")
    aud = sub.add_parser("audit")
    aud.add_argument("--dataset-dir", default="datasets/synthetic/temporal_v1")
    args = parser.parse_args(argv)
    if args.command == "generate":
        if args.scenarios < 20 or args.steps < 16: parser.error("scenarios >=20 and steps >=16 required")
        return generate(args)
    return audit(args)

if __name__ == "__main__":
    raise SystemExit(main())
