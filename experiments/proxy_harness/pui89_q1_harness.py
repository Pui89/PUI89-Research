#!/usr/bin/env python3
"""PUI89 deterministic synthetic-PROXY pipeline harness; stdlib only.
WARNING: not a physics simulator, realistic sensor renderer, or publishable benchmark.
Used only to test CSV generation, deterministic labels, group splits, hashes and pipeline plumbing.
"""
import argparse,csv,hashlib,json,random,statistics
from collections import Counter,defaultdict
from pathlib import Path
VERSION="0.1.0"; SEED=890122
TOPICS={
"C01":("Coconut appearance proxy",["colour","texture","glare","occlusion","blur"],["appearance_A","appearance_B","appearance_C","appearance_D"]),
"C02":("Coconut localization observability proxy",["range","view_angle","occlusion","depth_noise","calibration_error"],["well_observed","partially_observed","unobservable"]),
"S01":("Quadruped traversability proxy",["slope","roughness","step_height","gap","payload"],["traversable_in_proxy","marginal_in_proxy","not_traversable_in_proxy"]),
"S02":("Quadruped vibration source proxy",["gait_harmonic","contact_impulse","joint_residual","imu_noise","sync_error"],["terrain_excitation","robot_anomaly","mixed_or_unknown"]),
"H01":("Identity-free occupancy proxy",["range_density","zone_coverage","occlusion","motion_energy","sensor_dropout"],["unoccupied","occupied","unknown"]),
"H02":("Home hazard evidence proxy",["water_signal","humidity_delta","power_delta","sensor_health","timestamp_conflict"],["hazard_supported","no_hazard_supported","unknown_or_conflict"]),
"N01":("Luggage handling event proxy",["linear_accel","angular_rate","contact_impulse","payload_shift","clock_jitter"],["normal_handling","impact_event","ambiguous_event"]),
"N02":("Thermal cooling degradation proxy",["thermal_residual","ambient_temp","workload","fan_health","sensor_drift"],["nominal_cooling","degraded_cooling","sensor_or_model_unknown"]),
"V01":("Vehicle road-water observability proxy",["waterline_cue","road_geometry","reflection","visibility_loss","calibration_error"],["observable_low_hazard","observable_hazard","depth_unknown"]),
"V02":("Asynchronous vehicle sensor fusion proxy",["camera_risk","radar_risk","timestamp_offset","sensor_health","modality_conflict"],["low_risk_supported","risk_supported","unknown_or_conflict"]),
"M01":("Scooter flood depth observability proxy",["waterline_cue","road_profile","camera_pitch","reflection","visibility_loss"],["below_declared_proxy_limit","above_declared_proxy_limit","depth_unknown"]),
"M02":("Two-wheel stability proxy",["lean_residual","yaw_rate","wheel_speed_error","imu_bias","road_disturbance"],["nominal_state","instability_proxy","sensor_fault_or_unknown"])}
def clamp(v): return max(0.,min(1.,v))
def target(t,x):
 if t=="C01":
  s=.55*x["colour"]+.45*x["texture"]
  return "appearance_D" if (x["glare"]>.82 or x["occlusion"]>.88 or x["blur"]>.92) and s>.72 else ["appearance_A","appearance_B","appearance_C","appearance_D"][min(3,int(s*4))]
 if t=="C02":
  q=1-.42*x["occlusion"]-.28*x["depth_noise"]-.2*x["calibration_error"]-.1*x["view_angle"]
  return "well_observed" if q>.72 else "partially_observed" if q>.38 else "unobservable"
 if t=="S01":
  r=.3*x["slope"]+.25*x["roughness"]+.2*x["step_height"]+.15*x["gap"]+.1*x["payload"]
  return "traversable_in_proxy" if r<.38 else "marginal_in_proxy" if r<.62 else "not_traversable_in_proxy"
 if t=="S02":
  a=x["contact_impulse"]+.35*x["gait_harmonic"]; b=x["joint_residual"]+.3*x["imu_noise"]
  return "mixed_or_unknown" if x["sync_error"]>.8 or abs(a-b)<.18 else "terrain_excitation" if a>b else "robot_anomaly"
 if t=="H01":
  return "unknown" if x["sensor_dropout"]>.72 or x["zone_coverage"]<.12 else "occupied" if .6*x["range_density"]+.4*x["motion_energy"]>.49 else "unoccupied"
 if t=="H02":
  if x["sensor_health"]<.25 or x["timestamp_conflict"]>.75:return "unknown_or_conflict"
  return "hazard_supported" if .42*x["water_signal"]+.3*x["humidity_delta"]+.28*x["power_delta"]>.58 else "no_hazard_supported"
 if t=="N01":
  return "ambiguous_event" if x["clock_jitter"]>.82 or x["payload_shift"]>.9 else "impact_event" if .65*x["contact_impulse"]+.35*x["linear_accel"]>.68 else "normal_handling"
 if t=="N02":
  if x["sensor_drift"]>.8 or x["fan_health"]<.12:return "sensor_or_model_unknown"
  return "degraded_cooling" if .55*x["thermal_residual"]+.3*(1-x["fan_health"])+.15*x["workload"]>.57 else "nominal_cooling"
 if t=="V01":
  if x["reflection"]>.72 or x["visibility_loss"]>.82 or x["calibration_error"]>.8:return "depth_unknown"
  return "observable_hazard" if .5*x["waterline_cue"]+.5*x["road_geometry"]>.58 else "observable_low_hazard"
 if t=="V02":
  if x["sensor_health"]<.22 or x["timestamp_offset"]>.8 or x["modality_conflict"]>.72:return "unknown_or_conflict"
  return "risk_supported" if .5*x["camera_risk"]+.5*x["radar_risk"]>.58 else "low_risk_supported"
 if t=="M01":
  if x["reflection"]>.7 or x["visibility_loss"]>.8 or x["camera_pitch"]>.9:return "depth_unknown"
  return "above_declared_proxy_limit" if .55*x["waterline_cue"]+.3*x["road_profile"]+.15*x["camera_pitch"]>.57 else "below_declared_proxy_limit"
 if t=="M02":
  if x["imu_bias"]>.82 or x["wheel_speed_error"]>.82:return "sensor_fault_or_unknown"
  return "instability_proxy" if .45*x["lean_residual"]+.35*x["yaw_rate"]+.2*x["road_disturbance"]>.62 else "nominal_state"
 raise KeyError(t)
def split(group):
 n=int(hashlib.sha256(group.encode()).hexdigest()[:8],16)%100
 return "train" if n<70 else "validation" if n<85 else "test"
def digest(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1<<20),b""):h.update(b)
 return h.hexdigest()
def generate(t,groups=600,repeats=3):
 rng=random.Random(SEED+sum(map(ord,t))); rows=[]; names=TOPICS[t][1]
 for g in range(groups):
  base={k:rng.random() for k in names}
  for j in range(repeats):
   x={k:round(clamp(v+rng.uniform(-.12,.12)),8) for k,v in base.items()}
   y=target(t,x)
   r={"topic_id":t,"sample_id":f"{t}-g{g:05d}-r{j:03d}","group_id":f"{t}-g{g:05d}","generator_version":VERSION,"seed":SEED+sum(map(ord,t)),"gt_method":"DETERMINISTIC_PROXY_RULE_V1","evidence_type":"SYNTHETIC_PROXY_NOT_PHYSICS_GROUND_TRUTH","label":y,"unknown_flag":str(any(z in y for z in ("unknown","ambiguous","unobservable","conflict"))).lower()}
   r.update(x);rows.append(r)
 return rows
def nearest_centroid(train,test,features,classes):
 centers={}
 for c in classes:
  q=[r for r in train if r["label"]==c]
  if q:centers[c]=[statistics.mean(float(r[f]) for r in q) for f in features]
 good=total=0
 for r in test:
  if not centers:continue
  pred=min(centers,key=lambda c:sum((float(r[f])-centers[c][i])**2 for i,f in enumerate(features)))
  good+=pred==r["label"];total+=1
 return (good/total if total else 0.,total)
def build(t,out,groups,repeats):
 out.mkdir(parents=True,exist_ok=True);rows=generate(t,groups,repeats);data=out/f"{t}_proxy.csv"
 with data.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 gm={r["group_id"]:split(r["group_id"]) for r in rows};sp=out/f"{t}_split_manifest.csv"
 with sp.open("w",newline="",encoding="utf-8") as f:
  w=csv.writer(f);w.writerow(["group_id","split"]);w.writerows(sorted(gm.items()))
 assert len(gm)==groups and all(len({gm[r["group_id"]] for r in rows if r["group_id"]==g})==1 for g in gm)
 assert all(r["gt_method"]=="DETERMINISTIC_PROXY_RULE_V1" and r["evidence_type"]=="SYNTHETIC_PROXY_NOT_PHYSICS_GROUND_TRUTH" for r in rows)
 sets=defaultdict(list)
 for r in rows:sets[gm[r["group_id"]]].append(r)
 acc,n=nearest_centroid(sets["train"],sets["test"],TOPICS[t][1],TOPICS[t][2])
 m={"topic_id":t,"title":TOPICS[t][0],"harness_version":VERSION,"seed":SEED+sum(map(ord,t)),"n_groups":groups,"n_samples":len(rows),"class_counts":dict(sorted(Counter(r["label"] for r in rows).items())),"split_group_counts":{s:sum(v==s for v in gm.values()) for s in ("train","validation","test")},"split_sample_counts":{s:len(v) for s,v in sets.items()},"smoke_test_nearest_centroid_accuracy":round(acc,6),"test_n":n,"data_sha256":digest(data),"split_manifest_sha256":digest(sp),"status":"PIPELINE_SMOKE_TEST_ONLY_NOT_PAPER_RESULT","limitations":["not a physics simulator","not realistic sensor/image data","proxy labels encode deterministic rules and are not independent ground truth"]}
 (out/f"{t}_manifest.json").write_text(json.dumps(m,indent=2,sort_keys=True)+"\n",encoding="utf-8")
 return m
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",default="artifacts/synthetic_proxy_v0.1");p.add_argument("--groups",type=int,default=600);p.add_argument("--repeats",type=int,default=3);p.add_argument("--topics",nargs="*",default=list(TOPICS));a=p.parse_args()
 if a.groups<100 or a.repeats<1 or set(a.topics)-set(TOPICS):p.error("groups>=100, repeats>=1 and valid topic IDs required")
 out=Path(a.out);res=[build(t,out,a.groups,a.repeats) for t in a.topics]
 (out/"portfolio_summary.json").write_text(json.dumps({"harness_version":VERSION,"topics":res,"status":"PIPELINE_SMOKE_TEST_ONLY_NOT_PAPER_RESULT"},indent=2,sort_keys=True)+"\n",encoding="utf-8")
 print(json.dumps({"topics_generated":len(res),"samples_generated":sum(x["n_samples"] for x in res),"output":str(out),"status":"PIPELINE_SMOKE_TEST_ONLY_NOT_PAPER_RESULT"},indent=2))
if __name__=="__main__":main()
