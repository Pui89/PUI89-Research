"""Section 1 procedural multimodal synthetic data generator.

Creates PPM still images and frame-sequence videos, CSV sensor signals,
model-facing deterministic labels, and separate latent-state audit records.
Standard-library only. PPM frame sequences are not encoded MP4 files.
This is an illustrative procedural prototype, not a calibrated simulator.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
import random
from pathlib import Path

TOPICS = ("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")
VERSION = "2.0.0"
W, H = 192, 128

PALETTES = {
 "C01": ((75,125,65),(110,150,70),(190,175,65),(105,75,45)),
 "C02": ((70,115,65),(130,155,95),(90,125,165),(210,190,130)),
 "S01": ((105,105,105),(135,115,90),(70,130,75),(175,165,145)),
 "S02": ((65,90,70),(130,115,95),(180,70,60),(65,130,180)),
 "H01": ((225,220,205),(175,190,205),(75,145,190),(80,155,105)),
 "H02": ((225,220,205),(175,190,205),(190,70,55),(70,145,95)),
 "N01": ((45,65,85),(90,115,135),(190,150,75),(75,170,160)),
 "N02": ((45,65,85),(90,115,135),(220,95,45),(70,170,180)),
 "V01": ((90,135,180),(75,85,95),(190,190,180),(210,80,60)),
 "V02": ((90,135,180),(75,85,95),(210,165,55),(70,170,120)),
 "M01": ((85,145,185),(70,90,105),(45,110,155),(220,190,100)),
 "M02": ((85,145,185),(70,90,105),(190,75,55),(220,190,100)),
}

def clamp(v, lo=0, hi=255):
    return max(lo, min(hi, int(v)))

def make_scene(topic, rng):
    if topic == "C01":
        stage = rng.randrange(4)
        return {"appearance_group":stage,"object_x":rng.randint(55,137),
                "object_y":rng.randint(42,79),"scale":rng.uniform(.75,1.3),
                "light":rng.uniform(.55,1.35),"occlusion":rng.random()*.45}
    if topic == "C02":
        return {"objects":[(rng.randint(25,165),rng.randint(35,85),rng.uniform(7,15)) for _ in range(4)],
                "camera_yaw":rng.uniform(-.7,.7),"occlusion":rng.random()*.6}
    if topic in ("S01","S02"):
        return {"terrain":rng.randrange(4),"slope":rng.uniform(0,38),"roughness":rng.random(),
                "robot_x":rng.uniform(15,165),"robot_y":rng.uniform(55,95),"fault":rng.random()<.12}
    if topic == "H01":
        return {"room":rng.randrange(3),"person_present":rng.random()<.5,
                "obstacle":rng.random()<.35,"sensor_fault":rng.random()<.12,
                "person_x":rng.randint(35,155),"person_y":rng.randint(45,90)}
    if topic == "H02":
        return {"room":rng.randrange(3),"leak_present":rng.random()<.25,
                "obstacle":rng.random()<.35,"sensor_fault":rng.random()<.12,
                "person_x":rng.randint(35,155),"person_y":rng.randint(45,90)}
    if topic in ("N01","N02"):
        return {"motion":rng.randrange(4),"load":rng.random(),"impact":rng.random()<.15,
                "ambient_c":rng.uniform(18,35),"cooling_efficiency":rng.uniform(.35,1)}
    if topic in ("V01","V02"):
        return {"road":rng.randrange(3),"rain":rng.random(),"water_depth_m":rng.uniform(0,0.55),
                "obstacle":rng.random()<.3,"sensor_fault":rng.random()<.1,
                "arrival_skew_ms":rng.uniform(0,180)}
    return {"water_depth_m":rng.uniform(0,0.8),"lean_rad":rng.uniform(-.45,.45),
            "turn_rate":rng.uniform(-.8,.8),"vibration":rng.random(),
            "stability_margin":rng.uniform(-.2,1.0)}

def pixel_scene(topic, state, frame, frames, seed):
    rng = random.Random(seed + frame*7919)
    p0,p1,p2,p3 = PALETTES[topic]
    light = state.get("light",1.0)
    pixels = bytearray()
    for y in range(H):
        for x in range(W):
            if y < H*0.58:
                t=y/(H*.58)
                base=tuple(clamp((1-t)*p0[k]+t*p1[k]) for k in range(3))
            else:
                base=p1
            # deterministic fine texture, with mild frame-to-frame sensor grain
            grain=rng.randint(-4,4)
            rgb=[clamp(c*light+grain) for c in base]
            # Horizon / ground features
            if y > 78 + int(4*math.sin(x/19 + frame*.12)):
                rgb=[clamp(c*.82) for c in p2]
            # moving target / person / robot / vehicle / rider marker
            cx=int(state.get("object_x",state.get("robot_x",state.get("person_x",96))) +
                   math.sin(frame/max(1,frames-1)*math.pi*2)*8)
            cy=int(state.get("object_y",state.get("robot_y",state.get("person_y",70))))
            radius=int(9*state.get("scale",1))
            if topic=="C02" and state.get("objects"):
                for ox,oy,rr in state["objects"]:
                    if (x-ox)**2+(y-oy)**2 < rr**2:
                        rgb=list(p3)
            elif (x-cx)**2+(y-cy)**2 < radius**2:
                rgb=list(PALETTES[topic][state.get("appearance_group",2)] if topic=="C01" else p3)
            # waterline / hazard stripe / terrain irregularity
            if topic in ("M01","V01","V02") and y > int(95-state.get("water_depth_m",0)*55):
                rgb=list(p2)
            if topic in ("S01","S02") and y > 84 + int(8*math.sin(x/11+state.get("roughness",.3)*8)):
                rgb=list(p2)
            if topic=="H02" and state.get("leak_present",False) and 48<x<92 and 92<y<112:
                rgb=list(p2)
            if state.get("obstacle",False) and 105<x<132 and 65<y<94:
                rgb=list(p3)
            # simple sensor-fault visual marker
            if state.get("sensor_fault",False) and x<18 and y<18:
                rgb=[220,35,35]
            pixels.extend(rgb)
    return bytes(pixels)

def ppm(path, pixels):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("wb") as f:
        f.write(f"P6\n{W} {H}\n255\n".encode("ascii"))
        f.write(pixels)

def make_signals(topic, state, frames, samples_per_frame, seed):
    rng=random.Random(seed ^ 0x89A51)
    channels = {
      "C01":["rgb_r","rgb_g","rgb_b","texture_index"],
      "C02":["camera_yaw_rad","depth_m","visible_fraction","occlusion_ratio"],
      "S01":["imu_accel_mps2","gyro_rps","terrain_slope_deg","contact_force_n","vibration_rms"],
      "S02":["imu_roll_rad","imu_pitch_rad","vibration_rms","contact_force_n","joint_torque_nm"],
      "H01":["range_m","occupancy_proxy","temperature_c","sensor_health"],
      "H02":["humidity_pct","temperature_c","water_leak_proxy","power_w","sensor_health"],
      "N01":["accel_mps2","gyro_rps","handle_force_n","wheel_speed_mps","impact_g"],
      "N02":["ambient_c","device_temp_c","power_w","fan_rpm","cooling_efficiency"],
      "V01":["vehicle_speed_mps","range_m","water_depth_m","rain_intensity","imu_yaw_rps"],
      "V02":["camera_confidence","radar_confidence","arrival_skew_ms","sensor_health","evidence_conflict"],
      "M01":["water_depth_m","camera_pitch_rad","imu_pitch_rad","ultrasonic_depth_m"],
      "M02":["speed_mps","yaw_rate_rps","lean_rad","lateral_accel_mps2","vibration_rms"],
    }[topic]
    rows=[]
    for i in range(frames*samples_per_frame):
        t=i/(samples_per_frame*10)
        n=lambda scale: rng.gauss(0,scale)
        if topic=="C01": vals=[.25+.5*state["appearance_group"]/3+n(.02),.7-.4*state["appearance_group"]/3+n(.02),.2+n(.02),.3+.1*state["appearance_group"]+n(.03)]
        elif topic=="C02": vals=[state["camera_yaw"],rng.uniform(1,8)+n(.04),1-state["occlusion"]+n(.02),state["occlusion"]+n(.02)]
        elif topic in ("S01","S02"): vals=[9.81+n(.2),state["slope"]/100+n(.02),state["slope"]+n(1),20+state["roughness"]*50+n(2),state["roughness"]*4+n(.1)]
        elif topic=="H01": vals=[rng.uniform(.5,5),float(state["person_present"])+n(.03),22+n(.4),0.0 if state["sensor_fault"] else 1.0]
        elif topic=="H02": vals=[48+12*float(state["leak_present"])+n(2),23+n(.5),float(state["leak_present"])+n(.02),85+10*float(state["leak_present"])+n(3),0.0 if state["sensor_fault"] else 1.0]
        elif topic=="N01": vals=[n(1),n(.2),20+state["load"]*80+n(3),rng.uniform(0,2),4.0 if state["impact"] else abs(n(.1))]
        elif topic=="N02":
            temp=state["ambient_c"]+state["load"]*30*(1-state["cooling_efficiency"])
            vals=[state["ambient_c"],temp+n(.3),20+state["load"]*120+n(2),1500+state["cooling_efficiency"]*2500+n(20),state["cooling_efficiency"]]
        elif topic=="V01": vals=[rng.uniform(0,35),rng.uniform(2,100),state["water_depth_m"],state["rain"],n(.1)]
        elif topic=="V02": vals=[rng.uniform(.4,1),rng.uniform(.4,1),state["arrival_skew_ms"]+n(2),0.0 if state["sensor_fault"] else 1.0,rng.random()*.3]
        elif topic=="M01": vals=[state["water_depth_m"],n(.05),state["lean_rad"]+n(.02),state["water_depth_m"]+n(.015)]
        else:
            speed=rng.uniform(1,20); vals=[speed,state["turn_rate"],state["lean_rad"]+n(.01),speed*state["turn_rate"],state["vibration"]+n(.03)]
        rows.append([round(t,5)]+[round(float(v),6) for v in vals])
    return channels, rows

def labels(topic,s):
    if topic=="C01": return ["appearance_group_0","appearance_group_1","appearance_group_2","appearance_group_3"][s["appearance_group"]]
    if topic=="C02": return "occluded" if s["occlusion"]>=.5 else "visible"
    if topic=="S01": return "challenging_terrain" if s["slope"]>22 or s["roughness"]>.72 else "candidate_traversable"
    if topic=="S02": return "sensor_fault_present" if s["fault"] else "nominal_motion"
    if topic=="H01": return "person_present" if s["person_present"] else "no_person_detected"
    if topic=="H02": return "sensor_fault_present" if s["sensor_fault"] else ("water_leak_event" if s["leak_present"] else "normal")
    if topic=="N01": return "impact_event" if s["impact"] else "nominal_motion"
    if topic=="N02": return "cooling_degraded" if s["cooling_efficiency"]<.6 else "cooling_nominal"
    if topic=="V01": return "water_hazard" if s["water_depth_m"]>=.3 else ("obstacle_present" if s["obstacle"] else "no_synthetic_hazard")
    if topic=="V02": return "sensor_fault_present" if s["sensor_fault"] else ("asynchronous_arrival" if s["arrival_skew_ms"]>80 else "nominal_alignment")
    if topic=="M01": return "high_water_hazard" if s["water_depth_m"]>=.3 else "low_or_no_water"
    return "stability_margin_low" if s["stability_margin"]<.25 else "stability_margin_nominal"

def run(out, scenarios=20, frames=12, samples_per_frame=10, seed=89):
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    summary={"version":VERSION,"origin":"PUI89_GENERATED_SYNTHETIC","topics":{}}
    for topic in TOPICS:
        root=out/topic.lower(); (root/"images").mkdir(parents=True,exist_ok=True)
        (root/"video_frames").mkdir(parents=True,exist_ok=True)
        (root/"signals").mkdir(parents=True,exist_ok=True)
        model_rows=[]; latent_rows=[]; topic_hash=hashlib.sha256()
        for j in range(scenarios):
            sseed=seed+j*1009+int(topic[1:])
            rng=random.Random(sseed); state=make_scene(topic,rng)
            sid=f"{topic}-scene-{j:06d}"
            still=pixel_scene(topic,state,0,frames,sseed)
            ppm(root/"images"/(sid+".ppm"),still)
            for k in range(frames):
                ppm(root/"video_frames"/sid/(f"frame_{k:05d}.ppm"),
                    pixel_scene(topic,state,k,frames,sseed))
            channels, signal_rows=make_signals(topic,state,frames,samples_per_frame,sseed)
            signal_path=root/"signals"/(sid+".csv")
            with signal_path.open("w",newline="",encoding="utf-8") as f:
                w=csv.writer(f); w.writerow(["time_s"]+channels); w.writerows(signal_rows)
            label=labels(topic,state)
            model_rows.append({"topic_id":topic,"scenario_id":sid,"image_path":f"images/{sid}.ppm",
                "video_frame_dir":f"video_frames/{sid}","signal_path":f"signals/{sid}.csv",
                "ground_truth":label,"label_source":"deterministic_rule_from_latent_state_v2",
                "data_origin":"PUI89_GENERATED_SYNTHETIC"})
            latent_rows.append({"topic_id":topic,"scenario_id":sid,"latent_state":state,
                "ground_truth":label,"seed":sseed,"generator_version":VERSION})
            topic_hash.update(still); topic_hash.update(json.dumps(state,sort_keys=True).encode())
        for name,rows in (("model_index.jsonl",model_rows),("latent_audit.jsonl",latent_rows)):
            with (root/name).open("w",encoding="utf-8") as f:
                for row in rows: f.write(json.dumps(row,sort_keys=True)+"\n")
        summary["topics"][topic]={"scenarios":scenarios,"frames_per_video":frames,
            "signal_samples_per_video":frames*samples_per_frame,"image_format":"PPM P6",
            "video_format":"ordered PPM frame sequence (not MP4)","signal_channels":channels,
            "sha256_images_and_latent":topic_hash.hexdigest(),"label_counts":{
                label:sum(x["ground_truth"]==label for x in model_rows) for label in sorted({x["ground_truth"] for x in model_rows})}}
    (out/"portfolio_manifest.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    return summary

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",default="build/section1/multimodal_v2")
    p.add_argument("--scenarios",type=int,default=20)
    p.add_argument("--frames",type=int,default=12)
    p.add_argument("--samples-per-frame",type=int,default=10)
    p.add_argument("--seed",type=int,default=89)
    a=p.parse_args()
    if min(a.scenarios,a.frames,a.samples_per_frame)<1: p.error("counts must be >= 1")
    print(json.dumps(run(a.out,a.scenarios,a.frames,a.samples_per_frame,a.seed),indent=2,sort_keys=True))
if __name__=="__main__": main()
