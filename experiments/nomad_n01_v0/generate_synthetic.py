#!/usr/bin/env python3
"""Reduced-order, deterministic synthetic telemetry generator for PUI89 NOMAD N01.

This is an experiment starter, NOT a validated rigid-body physics simulator.
Ground-truth labels come from the scripted event schedule and source equations,
never from sensor values or model predictions. Python standard library only.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, math, random
from pathlib import Path

VERSION = "0.1.0"
RATE_HZ, DURATION_S = 40.0, 8.0
DT = 1.0 / RATE_HZ
EVENTS = (
    ("ROLLING", .50, 2.30), ("LIFTING", 2.50, 3.35),
    ("SET_DOWN", 3.55, 4.15), ("IMPACT", 4.45, 4.60),
    ("VIBRATION", 5.00, 6.15), ("STACKING_CONTACT", 6.55, 7.20),
)
PAYLOADS = (4.0, 8.0, 12.0, 16.0)
ORIENTATIONS = (0, 90, 180, 270)
FIELDS = """episode_id split configuration_group seed generator_version timestamp_s
imu_timestamp_s contact_timestamp_s payload_mass_kg orientation_deg sensor_mount_yaw_deg
event_gt event_onset_gt event_offset_gt impact_direction_gt impact_impulse_ns_gt
ax_m_s2 ay_m_s2 az_m_s2 gx_rad_s gy_rad_s gz_rad_s contact_force_n wheel_speed_m_s
imu_valid contact_valid label_source coordinate_frame units""".split()

def sha256(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()

def split_for(payload, orientation):
    # Validation holds out orientations; test holds out payload masses.
    if payload in (4.0, 8.0) and orientation in (0, 90): return "train"
    if payload in (4.0, 8.0) and orientation in (180, 270): return "validation"
    return "test"

def event_at(t):
    for name, start, end in EVENTS:
        if start <= t < end:
            return name, abs(t-start) < DT/2, abs((t+DT)-end) < DT/2
    return "IDLE", False, False

def gaussian_area(times, center, sigma, area):
    weights = [math.exp(-.5*((t-center)/sigma)**2) for t in times]
    denom = sum(weights) * DT
    return [area*w/denom for w in weights] if denom else [0.0]*len(times)

def generate_episode(index, seed):
    rng = random.Random((seed*1_000_003 + index*97_409) & 0xffffffff)
    payload = PAYLOADS[index % 4]
    orientation = ORIENTATIONS[(index // 4) % 4]
    split = split_for(payload, orientation)
    eid = f"N01-SYN-{index:06d}"
    mount_yaw = rng.choice((0, 15, -15, 30, -30))
    ibias = [rng.uniform(-.025, .025) for _ in range(3)]
    gbias = [rng.uniform(-.003, .003) for _ in range(3)]
    imu_delay, contact_delay = rng.choice((0., 0., .025, .05)), rng.choice((0., .025, .05))
    dropout_start = rng.choice((None, 1.2, 3.0, 5.4, 6.8))
    dropout_duration = rng.choice((0., .10, .20, .35))
    times = [i*DT for i in range(int(DURATION_S*RATE_HZ))]
    delta_v = rng.uniform(.45, 1.10)
    impulse = payload * delta_v
    impact_a = gaussian_area(times, 4.525, .035, delta_v)
    impact_f = gaussian_area(times, 4.525, .035, impulse)
    direction = rng.choice(("+X", "-X", "+Y", "-Y", "+Z"))
    vectors = {"+X":(1,0,0), "-X":(-1,0,0), "+Y":(0,1,0),
               "-Y":(0,-1,0), "+Z":(0,0,1)}
    dx,dy,dz = vectors[direction]
    angle = math.radians(orientation + mount_yaw)
    c,s = math.cos(angle), math.sin(angle)
    rows = []
    for i,t in enumerate(times):
        event,onset,offset = event_at(t)
        ax=ay=az=gx=gy=gz=wheel=force=0.0
        if event == "ROLLING":
            p=2*math.pi*2.2*t; wheel=.65+.04*math.sin(p)
            ax=.08*math.sin(p); ay=.05*math.sin(.7*p); az=.12*math.sin(1.3*p)
            gz=.04*math.sin(p)
        elif event == "LIFTING":
            u=(t-2.5)/.85; az=.65*math.sin(math.pi*u); gy=.18*math.sin(math.pi*u)
        elif event == "SET_DOWN":
            u=(t-3.55)/.60; az=-.35*math.sin(math.pi*u)
            force=18*math.sin(math.pi*u)**2
        elif event == "VIBRATION":
            p=2*math.pi*9*t; ax=.22*math.sin(p); ay=.17*math.sin(p+.7)
            az=.25*math.sin(p+1.1); gx=.025*math.sin(p); gy=.020*math.sin(p+.4)
        elif event == "STACKING_CONTACT":
            u=(t-6.55)/.65; force=12*math.sin(math.pi*u)**2
            az=-.10*math.sin(math.pi*u)
        pulse=impact_a[i]; ax+=dx*pulse; ay+=dy*pulse; az+=dz*pulse
        force+=impact_f[i]
        sx,sy=c*ax+s*ay,-s*ax+c*ay
        valid_imu = not (dropout_start is not None and dropout_start <= t < dropout_start+dropout_duration)
        valid_contact = not (dropout_start is not None and dropout_start+.45 <= t < dropout_start+.45+dropout_duration)
        measured=[sx+ibias[0]+rng.gauss(0,.035), sy+ibias[1]+rng.gauss(0,.035),
                  az+9.80665+ibias[2]+rng.gauss(0,.035)]
        gyro=[gx+gbias[0]+rng.gauss(0,.004),gy+gbias[1]+rng.gauss(0,.004),
              gz+gbias[2]+rng.gauss(0,.004)]
        if not valid_imu: measured=gyro=["","",""]
        fmeas=max(0.,force+rng.gauss(0,.8)) if valid_contact else ""
        rows.append({
            "episode_id":eid,"split":split,"configuration_group":f"payload-{payload:g}kg_orientation-{orientation}deg",
            "seed":seed,"generator_version":VERSION,"timestamp_s":f"{t:.6f}",
            "imu_timestamp_s":f"{t+imu_delay:.6f}" if valid_imu else "",
            "contact_timestamp_s":f"{t+contact_delay:.6f}" if valid_contact else "",
            "payload_mass_kg":f"{payload:.3f}","orientation_deg":orientation,"sensor_mount_yaw_deg":mount_yaw,
            "event_gt":event,"event_onset_gt":int(onset),"event_offset_gt":int(offset),
            "impact_direction_gt":direction if event=="IMPACT" else "UNKNOWN",
            "impact_impulse_ns_gt":f"{impulse:.6f}" if event=="IMPACT" else "0.000000",
            "ax_m_s2":f"{measured[0]:.6f}" if valid_imu else "",
            "ay_m_s2":f"{measured[1]:.6f}" if valid_imu else "",
            "az_m_s2":f"{measured[2]:.6f}" if valid_imu else "",
            "gx_rad_s":f"{gyro[0]:.6f}" if valid_imu else "",
            "gy_rad_s":f"{gyro[1]:.6f}" if valid_imu else "",
            "gz_rad_s":f"{gyro[2]:.6f}" if valid_imu else "",
            "contact_force_n":f"{fmeas:.6f}" if valid_contact else "",
            "wheel_speed_m_s":f"{wheel:.6f}" if valid_imu else "",
            "imu_valid":int(valid_imu),"contact_valid":int(valid_contact),
            "label_source":"scripted_event_schedule_and_reduced_order_source_state_v1",
            "coordinate_frame":"sensor_frame_yaw_rotated_about_world_z","units":"SI"})
    return rows

def generate_dataset(episodes, seed):
    if episodes < 16:
        raise ValueError("Use at least 16 episodes to cover configuration-disjoint splits.")
    return [r for i in range(episodes) for r in generate_episode(i,seed)]

def write_dataset(output, episodes, seed):
    output=Path(output); output.parent.mkdir(parents=True,exist_ok=True)
    rows=generate_dataset(episodes,seed)
    with output.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    manifest={
        "dataset_id":"PUI89-NOMAD-N01-SYNTHETIC-PILOT","generator_version":VERSION,
        "seed":seed,"episodes":episodes,"rows":len(rows),"sample_rate_hz":RATE_HZ,
        "duration_s_per_episode":DURATION_S,
        "split_episodes":{k:len({r["episode_id"] for r in rows if r["split"]==k}) for k in ("train","validation","test")},
        "ground_truth_source":"scripted event schedule and reduced-order source equations; never model predictions",
        "physical_validity":"NOT_VALIDATED; reduced-order synthetic signal generator only",
        "human_annotation":"NONE","pseudo_labels":"NONE","external_data":"NONE",
        "rights_status":"No external dataset rights required for generated records; review repository/code license before redistribution.",
        "generator_sha256":sha256(Path(__file__)),"dataset_sha256":sha256(output),
        "label_policy":"UNKNOWN retained for non-applicable impact direction and missing sensor evidence; no damage labels generated."}
    output.with_suffix(output.suffix+".manifest.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    return manifest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--episodes",type=int,default=64); p.add_argument("--seed",type=int,default=8901)
    p.add_argument("--output",type=Path,default=Path("data/n01_synthetic_pilot.csv"))
    a=p.parse_args(); print(json.dumps(write_dataset(a.output,a.episodes,a.seed),indent=2,sort_keys=True))

if __name__=="__main__": main()
