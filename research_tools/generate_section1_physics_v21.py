"""Physics/geometry-consistent Section 1 synthetic extension v2.1.

Uses the v2 procedural renderer, adds deterministic per-frame geometry maps,
scenario dynamics, sensor forward models, and per-frame ground truth.
Standard library only; analytical research prototype, not calibrated hardware simulation.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, math, random
from pathlib import Path
try:
    from .generate_section1_multimodal_v2 import TOPICS, W, H, make_scene, pixel_scene, ppm
except ImportError:
    from generate_section1_multimodal_v2 import TOPICS, W, H, make_scene, pixel_scene, ppm

VERSION = "2.1.0"

def _pgm(path, magic, pixels, maximum=255):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as f:
        f.write((f"{magic}\n{W} {H}\n{maximum}\n").encode("ascii"))
        f.write(pixels)

def _maps(topic, state, frame, frames):
    mask=bytearray(W*H); depth=bytearray(W*H)
    # A documented toy pinhole-like depth gradient; object/obstacle masks are exact
    # relative to this procedural scene, not real camera calibration.
    for y in range(H):
        for x in range(W):
            idx=y*W+x
            z=clamp_depth(255 - int(150*y/H))
            if topic=="C02" and state.get("objects"):
                hit=any((x-ox)**2+(y-oy)**2 < rr**2 for ox,oy,rr in state["objects"])
            else:
                cx=int(state.get("object_x",state.get("robot_x",state.get("person_x",96))) +
                       math.sin(frame/max(1,frames-1)*2*math.pi)*8)
                cy=int(state.get("object_y",state.get("robot_y",state.get("person_y",70))))
                hit=(x-cx)**2+(y-cy)**2 < int((9*state.get("scale",1))**2)
            if hit:
                mask[idx]=1
                z=max(1,z-45)
            if topic in ("M01","V01","V02") and y > int(95-state.get("water_depth_m",0)*55):
                mask[idx]=2
                z=max(1,z-15)
            if topic=="H02" and state.get("leak_present",False) and 48<x<92 and 92<y<112:
                mask[idx]=2
                z=max(1,z-15)
            # Match renderer draw order: obstacle geometry is painted after water.
            if state.get("obstacle",False) and 105<x<132 and 65<y<94:
                mask[idx]=1
                z=max(1,z-45)
            depth[idx]=z
    return bytes(mask),bytes(depth)

def clamp_depth(v):
    return max(1,min(255,int(v)))

def _trajectory(topic, s, t, rng):
    # All time-varying signals derive from one scenario state and shared clock.
    phase=2*math.pi*t
    if topic=="S01":
        slope=math.radians(s["slope"])
        pos=0.35*t
        accel=0.15*math.sin(phase)+9.81*math.sin(slope)
        vibration=s["roughness"]*(1+0.25*math.sin(8*phase))
        return {"position_m":pos,"velocity_mps":.35,"accel_mps2":accel,
                "gyro_rps":.04*math.sin(phase),"contact_force_n":max(0,180*math.cos(slope)-20*s["roughness"]),
                "vibration_rms":vibration,"terrain_slope_rad":slope}
    if topic=="S02":
        roll=.12*math.sin(phase)+(0.25 if s["fault"] else 0)
        pitch=.08*math.cos(phase)
        vib=.12+(.8 if s["fault"] else .08)*abs(math.sin(5*phase))
        return {"roll_rad":roll,"pitch_rad":pitch,"angular_rate_rps":.12*math.cos(phase),
                "vibration_rms":vib,"contact_ratio":max(0,1-.4*abs(roll)-(.5 if s["fault"] else 0))}
    if topic=="H01":
        return {"occupancy":int(s["person_present"]),"range_m":2.2+.15*math.sin(phase),
                "thermal_contrast":.8 if s["person_present"] else .03}
    if topic=="H02":
        leak=float(s["leak_present"]); return {"humidity_pct":48+12*leak+2*math.sin(phase),
                "temperature_c":23+.5*math.sin(phase),"leak_proxy":leak,
                "power_w":85+10*leak,"sensor_health":0 if s["sensor_fault"] else 1}
    if topic=="N01":
        displacement=.18*math.sin(phase)
        impact=bool(s["impact"] and .4<t<.6)
        return {"displacement_m":displacement,"velocity_mps":.18*2*math.pi*math.cos(phase),
                "accel_mps2":-.18*(2*math.pi)**2*math.sin(phase)+(5 if impact else 0),
                "handle_force_n":25+65*s["load"]+(35 if impact else 0),
                "impact_g":5.0 if impact else .02}
    if topic=="N02":
        ambient=s["ambient_c"]; load=s["load"]; tau=12+28*s["cooling_efficiency"]
        temp=ambient+load*28*(1-math.exp(-t/tau))/max(.2,s["cooling_efficiency"])
        return {"ambient_c":ambient,"device_temp_c":temp,"power_w":25+110*load,
                "fan_rpm":700+3200*s["cooling_efficiency"]*load,
                "cooling_efficiency":s["cooling_efficiency"]}
    if topic=="V01":
        speed=13.9; distance=max(0,45-speed*t)
        return {"vehicle_speed_mps":speed,"range_m":distance,
                "water_depth_m":s["water_depth_m"],"rain_intensity":s["rain"],
                "closing_speed_mps":speed,"ttc_s":distance/max(speed,.01)}
    if topic=="V02":
        return {"camera_timestamp_s":t,"radar_timestamp_s":max(0,t-s["arrival_skew_ms"]/1000),
                "arrival_skew_ms":s["arrival_skew_ms"],"camera_health":1,
                "radar_health":0 if s["sensor_fault"] else 1,
                "evidence_conflict":.75 if s["sensor_fault"] else .05}
    if topic=="M01":
        wave=.02*math.sin(phase)
        return {"water_depth_m":max(0,s["water_depth_m"]+wave),
                "camera_pitch_rad":.04*math.sin(phase),"imu_pitch_rad":.04*math.sin(phase),
                "ultrasonic_depth_m":max(0,s["water_depth_m"]+wave+rng.gauss(0,.008))}
    if topic=="M02":
        speed=8+1.5*math.sin(phase); yaw=s["turn_rate"]
        lateral=speed*yaw
        lean=math.atan2(lateral,9.81)
        return {"speed_mps":speed,"yaw_rate_rps":yaw,"lateral_accel_mps2":lateral,
                "lean_rad":lean,"vibration_rms":s["vibration"],
                "stability_margin":s["stability_margin"]}
    # C01/C02 still use time-linked camera geometry and appearance state.
    if topic=="C01":
        return {"appearance_group":s["appearance_group"],"illumination":s["light"],
                "scale":s["scale"],"occlusion_ratio":s["occlusion"]}
    return {"camera_yaw_rad":s["camera_yaw"],"occlusion_ratio":s["occlusion"],
            "visible_fraction":1-s["occlusion"],"frame_time_s":t}

def _label(topic,s,x):
    if topic=="C01": return f"appearance_group_{s['appearance_group']}"
    if topic=="C02": return "occluded" if x["occlusion_ratio"]>=.5 else "visible"
    if topic=="S01": return "challenging_terrain" if s["slope"]>22 or s["roughness"]>.72 else "candidate_traversable"
    if topic=="S02": return "balance_degraded" if x["contact_ratio"]<.65 else "stable_motion"
    if topic=="H01": return "person_present" if x["occupancy"] else "no_person_detected"
    if topic=="H02": return "sensor_fault" if x["sensor_health"]==0 else ("water_leak_event" if x["leak_proxy"] else "normal")
    if topic=="N01": return "impact_event" if x["impact_g"]>1 else "nominal_handling"
    if topic=="N02": return "thermal_overload_risk" if x["device_temp_c"]>s["ambient_c"]+20 else "thermal_nominal"
    if topic=="V01": return "water_hazard" if x["water_depth_m"]>=.3 else ("closing_hazard" if x["ttc_s"]<3 else "no_immediate_hazard")
    if topic=="V02": return "sensor_fault" if x["radar_health"]==0 else ("asynchronous" if x["arrival_skew_ms"]>80 else "aligned")
    if topic=="M01": return "high_water_hazard" if x["water_depth_m"]>=.3 else "low_or_no_water"
    return "stability_margin_low" if x["stability_margin"]<.25 else "stability_margin_nominal"

def run(out, scenarios=10, frames=20, fps=10, seed=89):
    if min(scenarios,frames,fps)<1: raise ValueError("scenarios, frames, fps must be >= 1")
    out=Path(out); out.mkdir(parents=True,exist_ok=True)
    portfolio={"generator_version":VERSION,"origin":"PUI89_GENERATED_SYNTHETIC","topics":{}}
    for topic in TOPICS:
        root=out/topic.lower(); index=[]; audit=[]; digest=hashlib.sha256()
        for j in range(scenarios):
            sseed=seed+j*1009+int(topic[1:]); rng=random.Random(sseed)
            state=make_scene(topic,rng); sid=f"{topic}-physics-{j:06d}"
            frame_dir=root/"frames"/sid; mask_dir=root/"segmentation"/sid; depth_dir=root/"depth"/sid
            frame_dir.mkdir(parents=True,exist_ok=True)
            mask_dir.mkdir(parents=True,exist_ok=True); depth_dir.mkdir(parents=True,exist_ok=True)
            sig_path=root/"signals"/(sid+".csv"); sig_path.parent.mkdir(parents=True,exist_ok=True)
            rows=[]; frame_labels=[]
            for k in range(frames):
                t=k/fps
                rgb=pixel_scene(topic,state,k,frames,sseed)
                ppm(frame_dir/f"frame_{k:05d}.ppm",rgb)
                mask,depth=_maps(topic,state,k,frames)
                _pgm(mask_dir/f"frame_{k:05d}.pgm","P5",mask,255)
                _pgm(depth_dir/f"frame_{k:05d}.pgm","P5",depth,255)
                x=_trajectory(topic,state,t,rng)
                x["timestamp_s"]=t
                label=_label(topic,state,x)
                rows.append({"timestamp_s":t,**x,"ground_truth":label})
                frame_labels.append(label)
                digest.update(rgb); digest.update(mask); digest.update(depth)
            with sig_path.open("w",newline="",encoding="utf-8") as f:
                w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
            index.append({"topic_id":topic,"scenario_id":sid,"frame_dir":f"frames/{sid}",
                "segmentation_dir":f"segmentation/{sid}","depth_dir":f"depth/{sid}",
                "signal_path":f"signals/{sid}.csv","frame_count":frames,
                "ground_truth_per_frame":frame_labels,"label_source":"deterministic_physics_geometry_rule_v21",
                "data_origin":"PUI89_GENERATED_SYNTHETIC"})
            audit.append({"topic_id":topic,"scenario_id":sid,"seed":sseed,
                "latent_state":state,"generator_version":VERSION,
                "model_input_exclusion":"latent_state must not be included in model features"})
        for filename,rows_out in (("model_index.jsonl",index),("latent_audit.jsonl",audit)):
            with (root/filename).open("w",encoding="utf-8") as f:
                for row in rows_out: f.write(json.dumps(row,sort_keys=True)+"\n")
        portfolio["topics"][topic]={"scenarios":scenarios,"frames_per_scenario":frames,
            "fps":fps,"segmentation":"8-bit PGM semantic IDs: 0 background, 1 object, 2 water",
            "depth":"8-bit PGM normalized inverse-depth proxy; not metric depth",
            "signal_file_count":len(index),"sha256_rendered_modalities":digest.hexdigest()}
    (out/"portfolio_manifest.json").write_text(json.dumps(portfolio,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    return portfolio

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",default="build/section1/physics_v21")
    p.add_argument("--scenarios",type=int,default=10); p.add_argument("--frames",type=int,default=20)
    p.add_argument("--fps",type=int,default=10); p.add_argument("--seed",type=int,default=89)
    a=p.parse_args()
    print(json.dumps(run(a.out,a.scenarios,a.frames,a.fps,a.seed),indent=2,sort_keys=True))
if __name__=="__main__": main()
