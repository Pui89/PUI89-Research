"""PUI89 Section 1 synthetic-only portfolio generator (12 canonical topics).

PUI89-authored analytical proxies; no third-party data or learned pseudo-labels.
Not a calibrated sensor simulator or evidence of physical performance.
"""
from __future__ import annotations
import argparse, hashlib, json, math, random, os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

TOPICS = ("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")
VERSION = "1.0.0"

def _noise(rng, value, fraction=.02, floor=1e-5):
    return float(value) + rng.gauss(0.0, max(abs(float(value))*fraction, floor))

def _clip(x, lo, hi):
    return max(lo, min(hi, x))

def _sample(topic, rng, noise_fraction):
    u = rng.uniform
    noise = lambda value: _noise(rng, value, noise_fraction)
    if topic == "C01":
        stage = rng.randrange(4)
        pigment = (0.18, 0.38, 0.66, 0.84)[stage] + u(-.06,.06)
        return {"latent":{"stage":stage,"pigment":pigment},
                "features":{"red_reflectance":noise(.22+.48*pigment),
                            "green_reflectance":noise(.78-.38*pigment),
                            "blue_reflectance":noise(.16+.22*pigment),
                            "texture_index":noise(.25+.12*stage)},
                "label":("young_green","mature_green","yellow","brown")[stage]}
    if topic == "C02":
        x,y,z=u(-3,3),u(-3,3),u(1,8); occlusion=u(0,1)
        return {"latent":{"x_m":x,"y_m":y,"z_m":z,"occlusion":occlusion},
                "features":{"range_m":noise(math.sqrt(x*x+y*y+z*z)),
                            "azimuth_rad":noise(math.atan2(y,x)),
                            "elevation_rad":noise(math.atan2(z,math.hypot(x,y))),
                            "return_strength":noise(1-.65*occlusion)},
                "label":"visible" if occlusion<.55 else "occluded"}
    if topic == "S01":
        slope,rough,step=u(0,40),u(0,1),u(0,.35)
        return {"latent":{"slope_deg":slope,"roughness":rough,"step_m":step},
                "features":{"slope_deg":noise(slope),"roughness_index":noise(rough),
                            "step_height_m":noise(step),"depth_discontinuity":noise(step+rough*.05)},
                "label":"traversable" if slope<22 and rough<.72 and step<.18 else "challenging"}
    if topic == "S02":
        roll,pitch,rate,contact=u(-.5,.5),u(-.4,.4),u(0,2),u(0,1)
        risk=abs(roll)+.7*abs(pitch)+.15*rate+(1-contact)*.3
        return {"latent":{"roll_rad":roll,"pitch_rad":pitch,"angular_rate":rate,"contact_ratio":contact},
                "features":{"roll_imu_rad":noise(roll),"pitch_imu_rad":noise(pitch),
                            "angular_rate_rps":noise(rate),"foot_contact_ratio":noise(contact)},
                "label":"stable" if risk<.55 else ("degraded_balance" if risk<.9 else "balance_loss_risk")}
    if topic == "H01":
        occupied=rng.randrange(2); distance=u(.5,6); thermal=u(0,1)
        return {"latent":{"occupied":occupied,"distance_m":distance,"thermal_contrast":thermal},
                "features":{"depth_occupancy_proxy":noise(occupied*(1-.04*distance)),
                            "range_m":noise(distance),"thermal_presence_proxy":noise(occupied*thermal)},
                "label":"person_present" if occupied else "no_person_detected"}
    if topic == "H02":
        clearance=u(.05,1.5); obstacle=rng.randrange(2); pose=u(-1,1)
        effective=clearance if obstacle else clearance+1.0
        return {"latent":{"clearance_m":effective,"obstacle":obstacle,"robot_pose":pose},
                "features":{"range_clearance_m":noise(effective),"depth_blockage_ratio":noise(obstacle*.8),
                            "pose_offset":noise(pose)},
                "label":"blocked" if effective<.35 else "clear"}
    if topic == "N01":
        ground=u(0,2); slip_ratio=u(0,.65); wheel=ground*(1+slip_ratio)
        return {"latent":{"ground_speed_mps":ground,"wheel_speed_mps":wheel,"slip_ratio":slip_ratio},
                "features":{"wheel_encoder_mps":noise(wheel),"independent_ground_speed_mps":noise(ground),
                            "motor_current_a":noise(.8+.7*slip_ratio),"longitudinal_accel_mps2":noise(u(-1,1))},
                "label":"high_slip" if slip_ratio>.25 else "nominal_traction"}
    if topic == "N02":
        rough,load,speed=u(0,1),u(0,1),u(.1,2)
        slowdown=rough*.55+load*.2
        return {"latent":{"roughness":rough,"load":load,"nominal_speed":speed,"speed_loss":slowdown},
                "features":{"wheel_speed_mps":noise(speed*(1-slowdown)),
                            "motor_current_norm":noise(.2+.65*load+.25*rough),
                            "body_vibration_norm":noise(.05+.8*rough),
                            "imu_accel_norm":noise(.1+rough*.6)},
                "label":"mobility_degraded" if slowdown>.42 else "nominal_mobility"}
    if topic == "V01":
        distance,closing=u(2,100),u(.1,35); ttc=distance/closing
        return {"latent":{"distance_m":distance,"closing_speed_mps":closing,"ttc_s":ttc},
                "features":{"range_m":noise(distance),"relative_speed_mps":noise(closing),
                            "lane_offset_m":noise(u(-2,2))},
                "label":"imminent_hazard" if ttc<2.5 else ("developing_hazard" if ttc<5 else "no_immediate_hazard")}
    if topic == "V02":
        coverage=u(0,1); conflict=u(0,1); provenance=u(0,1)
        eligible=coverage>=.8 and conflict<.2 and provenance>=.9
        return {"latent":{"coverage":coverage,"conflict":conflict,"provenance":provenance},
                "features":{"sensor_coverage_ratio":noise(coverage),"evidence_conflict_score":noise(conflict),
                            "provenance_completeness":noise(provenance)},
                "label":"warning_eligible" if eligible else "withhold_or_abstain"}
    if topic == "M01":
        depth=u(0,1.2); uncertainty=u(.005,.08)
        return {"latent":{"water_depth_m":depth,"measurement_uncertainty_m":uncertainty},
                "features":{"gauge_depth_m":noise(depth),"ultrasonic_waterline_m":noise(depth),
                            "measurement_uncertainty_m":noise(uncertainty)},
                "label":"high_water_hazard" if depth>=.3 else "low_or_no_water"}
    if topic == "M02":
        speed,turn,mu=u(1,25),u(8,100),u(.2,1.0)
        ay=speed*speed/turn; utilization=ay/(mu*9.80665)
        return {"latent":{"speed_mps":speed,"turn_radius_m":turn,"friction":mu,"lateral_accel":ay,"utilization":utilization},
                "features":{"commanded_speed_mps":noise(speed),"yaw_rate_rps":noise(speed/turn),
                            "lateral_accel_mps2":noise(ay),"lean_angle_rad":noise(math.atan2(ay,9.80665))},
                "label":"high_lateral_acceleration_demand" if ay>=5.0 else "moderate_lateral_acceleration_demand"}
    raise ValueError("unknown topic: "+str(topic))

def generate(topic, n=1000, seed=89, noise_fraction=.02):
    if topic not in TOPICS: raise ValueError("unknown topic: "+str(topic))
    if isinstance(n,bool) or not isinstance(n,int) or n<1: raise ValueError("n must be >= 1")
    if isinstance(seed,bool) or not isinstance(seed,int): raise ValueError("seed must be integer")
    if not math.isfinite(noise_fraction) or noise_fraction<0: raise ValueError("noise_fraction must be >= 0")
    rng=random.Random(seed); rows=[]
    for i in range(n):
        item=_sample(topic,rng,noise_fraction); latent=item.pop("latent")
        # Latent states are intentionally not serialized in model-facing rows.
        rows.append({"topic_id":topic,"sample_id":f"{topic}-{seed}-{i:07d}",
                     "group_id":f"{topic}-scenario-{i//20:06d}",
                     "scenario_id":f"{topic}-scenario-{i//20:06d}",
                     "features":item["features"],"ground_truth":item["label"],
                     "label_source":"pui89_latent_state_deterministic_rule_v1",
                     "data_origin":"PUI89_GENERATED_SYNTHETIC","generator_version":VERSION})
    return rows

def manifest(rows, seed, noise_fraction):
    payload=json.dumps(rows,sort_keys=True,separators=(",",":")).encode()
    labels={}
    for row in rows: labels[row["ground_truth"]]=labels.get(row["ground_truth"],0)+1
    return {"schema_version":VERSION,"topic_id":rows[0]["topic_id"] if rows else None,
            "n":len(rows),"seed":seed,"noise_fraction":noise_fraction,
            "group_count":len({r["group_id"] for r in rows}),
            "label_counts":dict(sorted(labels.items())),
            "data_origin":"PUI89_GENERATED_SYNTHETIC",
            "sha256_canonical_rows":hashlib.sha256(payload).hexdigest(),
            "evidence_limit":"analytical synthetic proxy only; not calibrated physical simulation"}

def _write_one(job):
    topic, out, n, seed, noise_fraction = job
    rows=generate(topic,n,seed,noise_fraction); m=manifest(rows,seed,noise_fraction)
    data=out/(topic.lower()+"_synthetic.jsonl")
    with data.open("w",encoding="utf-8",newline="\\n") as f:
        for row in rows: f.write(json.dumps(row,sort_keys=True,separators=(",",":"))+"\\n")
    mp=out/(topic.lower()+"_manifest.json")
    mp.write_text(json.dumps(m,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    return {"topic_id":topic,"records":len(rows),"groups":m["group_count"],"sha256":m["sha256_canonical_rows"]}

def write_all(out, n, seed, noise_fraction, workers=1):
    out.mkdir(parents=True,exist_ok=True)
    jobs=[(topic,out,n,seed,noise_fraction) for topic in TOPICS]
    if workers < 1: raise ValueError("workers must be >= 1")
    if workers == 1:
        results=[_write_one(job) for job in jobs]
    else:
        with ProcessPoolExecutor(max_workers=min(workers,len(jobs))) as pool:
            results=list(pool.map(_write_one,jobs))
    summary={"generator_version":VERSION,"topic_count":len(TOPICS),"workers":min(workers,len(TOPICS)),
             "topics":results,"total_records":sum(x["records"] for x in results),
             "data_origin":"PUI89_GENERATED_SYNTHETIC"}
    (out/"portfolio_manifest.json").write_text(json.dumps(summary,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    return summary

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--n",type=int,default=1000)
    p.add_argument("--seed",type=int,default=89); p.add_argument("--noise-fraction",type=float,default=.02)
    p.add_argument("--out",type=Path,default=Path("build/section1/synthetic")); p.add_argument("--workers",type=int,default=min(12,os.cpu_count() or 1)); a=p.parse_args()
    print(json.dumps(write_all(a.out,a.n,a.seed,a.noise_fraction,a.workers),indent=2,sort_keys=True))
if __name__=="__main__": main()
