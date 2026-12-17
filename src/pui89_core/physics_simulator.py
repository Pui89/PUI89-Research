"""Deterministic, approximate 2D dynamics for PUI89 synthetic sequences."""
from __future__ import annotations
import hashlib, json, math, random
from pathlib import Path
from .topic_generators import TOPIC_PRODUCTS, generate_topic_records

G=9.80665

def _cfg(code, a):
    slope=float(a.get("slope_deg",0.0)); mu=float(a.get("friction_coefficient",a.get("surface_friction",0.65)))
    if code=="M01": mu=max(.05,.75-float(a["water_depth_mm"])/900)
    if code=="N02": mu=max(.08,min(.95,float(a["free_space_fraction"])))
    if code=="V01": mu=float(a["road_friction"])
    mass={"C01":1.,"C02":1.,"S01":42.,"S02":42.,"H01":65.,"H02":18.,"N01":float(a.get("payload_mass_kg",8))+7,"N02":28.,"V01":1800.,"V02":1800.,"M01":115.,"M02":115.}[code]
    speed={"C01":0.,"C02":0.,"S01":.2,"S02":.2,"H01":.25,"H02":.2,"N01":.8,"N02":.5,"V01":float(a.get("ego_speed_mps",12)),"V02":8.,"M01":2.,"M02":float(a.get("speed_mps",5))}[code]
    drive=0.
    if code=="N01" and a.get("simulator_event_state")=="rolling": drive=12.
    elif code=="N02": drive=18.
    elif code=="M02": drive=mass*(2*float(a["throttle_fraction"])-4*float(a["brake_fraction"]))
    elif code=="M01": drive=35.
    elif code in ("H01","H02"): drive=3.
    elif code in ("S01","S02"): drive=10.
    obstacle=math.inf; radius=0.
    if code=="N02":
        ox,oy=a["obstacle_position_camera_m"]; obstacle=max(1.,math.hypot(float(ox),float(oy))); radius=.35
    elif code=="S01": obstacle=1.5+float(a["step_height_m"]); radius=.25
    elif code=="V01": obstacle=max(1.,float(a["hazard_distance_m"])); radius=.5
    elif code=="M01": obstacle=1.+float(a["road_edge_clearance_m"]); radius=.2
    return {"mass":mass,"speed":speed,"drive":drive,"slope":slope,"mu":max(.03,min(1.2,mu)),"obstacle":obstacle,"radius":radius}

def simulate_physics_sequence(topic_code,count=30,seed=89,dt_s=.02,substeps=4,out_dir="artifacts/physics_synthetic"):
    code=topic_code.upper()
    if code not in TOPIC_PRODUCTS: raise ValueError(f"unknown topic: {topic_code}")
    if not 1<=count<=10000: raise ValueError("count must be between 1 and 10000")
    if not .001<=dt_s<=.2: raise ValueError("dt_s must be between 0.001 and 0.2")
    if not 1<=substeps<=20: raise ValueError("substeps must be between 1 and 20")
    records=generate_topic_records(code,count,seed); rng=random.Random(seed^0x89F1)
    c=_cfg(code,records[0]["inputs"]); mass=c["mass"]; mu=c["mu"]; slope=math.radians(c["slope"])
    x=y=0.; vx=c["speed"]; vy=0.
    roll=math.radians(float(records[0]["inputs"].get("body_roll_deg",0))); roll_rate=0.
    rows=[]; collisions=0; penetration=0.; h=dt_s/substeps
    for i,rec in enumerate(records):
        a=rec["inputs"]; drive=c["drive"]
        disturbance=math.radians(float(a.get("roll_rate_deg_s",0)))*.015 if code=="S02" else (rng.random()-.5)*.015
        impulse_total=0.; ax=0.; normal=mass*G*math.cos(slope); limit=mu*normal
        for _ in range(substeps):
            gravity_x=G*math.sin(slope); force=drive-mass*gravity_x
            drag=min(limit,abs(vx)*mass*.025)
            if abs(vx)>1e-12: force-=math.copysign(drag,vx)
            ax=force/mass; vx+=ax*h; x+=vx*h
            if c["radius"]>0 and x>=c["obstacle"]-c["radius"] and vx>0:
                penetration=max(penetration,x-(c["obstacle"]-c["radius"]))
                impulse=(1.15)*mass*vx; impulse_total+=impulse; vx=-.15*vx
                x=c["obstacle"]-c["radius"]; collisions+=1
            roll_acc=disturbance-3*roll-.8*roll_rate
            roll_rate+=roll_acc*h; roll+=roll_rate*h
        ke=.5*mass*(vx*vx+vy*vy); pe=mass*G*max(0.,x*math.sin(slope))
        rows.append({"schema_version":1,"topic_code":code,"sequence_id":rec["sequence_id"],
          "sample_index":i,"timestamp_s":round(i*dt_s,9),"data_class":"SYNTHETIC",
          "state":{"position_xy_m":[round(x,7),round(y,7)],"velocity_xy_mps":[round(vx,7),round(vy,7)],
            "speed_mps":round(math.hypot(vx,vy),7),"acceleration_x_mps2":round(ax,7),
            "roll_rad":round(roll,7),"roll_rate_rad_s":round(roll_rate,7)},
          "forces":{"drive_force_n":round(drive,6),"normal_force_n":round(normal,6),
            "friction_limit_n":round(limit,6),"contact_impulse_ns":round(impulse_total,7)},
          "energy":{"kinetic_j":round(ke,7),"gravitational_potential_j":round(pe,7)},
          "contact":{"occurred":impulse_total>0,"cumulative_collision_events":collisions},
          "ground_truth":{"source":"deterministic_semi_implicit_euler_dynamics_and_contact_rule","status":"KNOWN",
            "value":{"position_xy_m":[round(x,7),round(y,7)],"velocity_xy_mps":[round(vx,7),round(vy,7)],"contact":impulse_total>0},
            "human_annotation":False,"pseudo_label":False,"ai_prediction_used_as_ground_truth":False},
          "assumptions":{"mass_kg":mass,"friction_coefficient":mu,"slope_deg":c["slope"],
            "restitution":.15,"integrator":"semi_implicit_euler","substeps":substeps}})
    root=Path(out_dir)/code/f"seed_{seed}"; root.mkdir(parents=True,exist_ok=True)
    data=("".join(json.dumps(r,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n" for r in rows)).encode()
    path=root/"physics_states.jsonl"; path.write_bytes(data)
    manifest={"manifest_version":1,"topic_code":code,"product":TOPIC_PRODUCTS[code],"seed":seed,
      "record_count":count,"dt_s":dt_s,"substeps":substeps,"integrator":"semi_implicit_euler",
      "physics_model":"2D point-mass; slope gravity; friction-limited rolling drag; fixed obstacle contact; damped roll proxy",
      "model_status":"APPROXIMATE_RESEARCH_FIXTURE_NOT_VALIDATED_PHYSICS_ENGINE",
      "mass_and_friction":"declared synthetic scenario assumptions, not measured product properties",
      "sensor_calibration":False,"human_annotation":False,"pseudo_labels":False,
      "ai_predictions_are_ground_truth":False,"training_authorized":False,"collision_count":collisions,
      "max_penetration_m":round(penetration,7),
      "files":[{"path":path.name,"sha256":hashlib.sha256(data).hexdigest(),"bytes":len(data)}],
      "evidence_status":"SYNTHETIC_PHYSICS_INSPIRED_SEQUENCE_NOT_PHYSICALLY_VALIDATED"}
    raw=(json.dumps(manifest,sort_keys=True,indent=2)+"\n").encode(); (root/"manifest.json").write_bytes(raw)
    return {"topic_code":code,"record_count":count,"output_dir":str(root),"collision_count":collisions,
      "manifest_sha256":hashlib.sha256(raw).hexdigest(),"training_authorized":False,
      "evidence_status":manifest["evidence_status"]}
