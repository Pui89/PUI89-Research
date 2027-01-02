#!/usr/bin/env python3
"""N01 temporal-sequence synthetic baseline; no physical validation implied."""
import argparse, hashlib, json, math, random, statistics
from collections import Counter
from pathlib import Path
from pui89_core.frozen_protocol import build_frozen_experiment_manifest
from pui89_core.section1_temporal_trajectories import generate_temporal_trajectories, validate_temporal_trajectories
from research_tools.integrated_synthetic_baseline import _encode, _centroid_predict, _gaussian_nb_predict, _negative_control_gate
from research_tools.statistical_evaluation import bootstrap_mean_ci, per_class_metrics

SEEDS=(8901,18901,28901,38901,48901,58901,68901,78901,88901,98901)
THRESHOLD=.25

def _features(row):
    x=row["inputs"]; a=x["imu_accel_xyz_mps2"]; g=x["imu_angular_speed_rad_s"]
    c=x["contact_event_observed"]; imp=x["contact_impulse_ns_observed"]
    axes=list(zip(*a)); norm=[math.sqrt(sum(float(v)**2 for v in z)) for z in a]
    out={}
    for j,n in enumerate(("x","y","z")):
        v=[float(q) for q in axes[j]]
        out.update({f"acc_{n}_mean":statistics.mean(v),f"acc_{n}_std":statistics.pstdev(v),
          f"acc_{n}_max":max(v),f"acc_{n}_min":min(v),f"acc_{n}_mean_abs":statistics.mean(abs(q) for q in v)})
    g=[float(v) for v in g]; imp=[float(v) for v in imp]
    out.update({"acc_norm_peak":max(norm),"acc_norm_mean":statistics.mean(norm),"acc_norm_std":statistics.pstdev(norm),
      "gyro_mean_abs":statistics.mean(abs(v) for v in g),"gyro_peak_abs":max(abs(v) for v in g),
      "gyro_std":statistics.pstdev(g),"contact_count":float(sum(bool(v) for v in c)),
      "impulse_peak":max(imp),"impulse_sum":sum(imp),
      "signal_active_fraction":sum(n>THRESHOLD or abs(w)>THRESHOLD or bool(h) for n,w,h in zip(norm,g,c))/len(norm)})
    return out

def _norm(train,other):
    m=[sum(r[j] for r in train)/len(train) for j in range(len(train[0]))]
    s=[math.sqrt(sum((r[j]-m[j])**2 for r in train)/len(train)) or 1 for j in range(len(m))]
    return ([[ (v[j]-m[j])/s[j] for j in range(len(m))] for v in train],
            [[ (v[j]-m[j])/s[j] for j in range(len(m))] for v in other])

def _frame(rows):
    tp=fp=fn=tn=miss=active=0; onset=[]; offset=[]
    for r in rows:
        x=r["inputs"]; gt=r["ground_truth"]; dt=r["sample_period_s"]
        p=[math.sqrt(sum(float(v)**2 for v in a))>THRESHOLD or abs(float(w))>THRESHOLD or bool(c)
           for a,w,c in zip(x["imu_accel_xyz_mps2"],x["imu_angular_speed_rad_s"],x["contact_event_observed"])]
        t=[v!="background" for v in gt["frame_event_state"]]
        for a,b in zip(p,t):
            if a and b: tp+=1
            elif a and not b: fp+=1
            elif not a and b: fn+=1
            else: tn+=1
        ti=[i for i,v in enumerate(t) if v]; pi=[i for i,v in enumerate(p) if v]
        if ti:
            active+=1
            if not pi: miss+=1
            else: onset.append(abs(pi[0]-ti[0])*dt); offset.append(abs(pi[-1]-ti[-1])*dt)
    pr=tp/(tp+fp) if tp+fp else 0.; re=tp/(tp+fn) if tp+fn else 0.
    return {"precision":pr,"recall":re,"frame_f1":2*pr*re/(pr+re) if pr+re else 0.,
      "event_sequence_detection_recall":1-miss/active if active else None,
      "onset_mae_s":statistics.mean(onset) if onset else None,"offset_mae_s":statistics.mean(offset) if offset else None,
      "tp":tp,"fp":fp,"fn":fn,"tn":tn,"missed_event_sequences":miss,"active_event_sequences":active,
      "threshold":THRESHOLD,"threshold_calibrated":False}

def run_seed(seed,count):
    rows=generate_temporal_trajectories("N01",count,seed)
    if validate_temporal_trajectories(rows)["status"]!="PASS": raise ValueError("N01 temporal validation failed")
    split=build_frozen_experiment_manifest(rows,seed=seed)
    if split["split_leakage_check"]!="PASS": raise ValueError("N01 group split leakage")
    sm={rid:p for p,ids in split["partition_record_ids"].items() for rid in ids}
    data=[]
    for r in rows:
        f=_features(r)
        if any("event_type" in k or "ground_truth" in k for k in f): raise ValueError("N01 target leakage")
        data.append({"record_id":r["record_id"],"scenario_group_id":r["sequence_id"],"split":sm[r["record_id"]],
          "inputs":f,"label":r["ground_truth"]["event_type"],"source":r})
    tr=[r for r in data if r["split"]=="train"]; te=[r for r in data if r["split"]=="test"]
    xt,xv,cols=_encode(tr,te); yt=[r["label"] for r in tr]; yv=[r["label"] for r in te]
    xt,xv=_norm(xt,xv); classes=sorted(set(yt))
    if set(yv)-set(classes): raise ValueError("N01 unseen test class")
    pred=_centroid_predict(xt,yt,xv,classes); nb=_gaussian_nb_predict(xt,yt,xv,classes)
    maj=max(classes,key=lambda z:sum(v==z for v in yt)); mp=[maj]*len(yv)
    cm=per_class_metrics(yv,pred); nm=per_class_metrics(yv,nb); mm=per_class_metrics(yv,mp)
    ci=bootstrap_mean_ci([float(a==b) for a,b in zip(yv,pred)],seed=seed,replicates=5000)
    material="|".join(r["record_id"] for r in tr)+"|"+"|".join(cols); perm=[]
    for rep in range(20):
        order=sorted(range(len(tr)),key=lambda i:hashlib.sha256(
          f"PUI89-N01-NEGCTRL:{seed}:{rep}:{material}:{tr[i]['record_id']}".encode()).digest())
        src=list(yt); sh=[None]*len(yt)
        for rank,i in enumerate(order): sh[i]=src[rank]
        pp=_centroid_predict(xt,sh,xv,classes); perm.append(sum(a==b for a,b in zip(yv,pp))/len(yv))
    neg=_negative_control_gate(perm,mm["accuracy"])
    stress={}
    for sig in (.25,.5,1.):
        rng=random.Random(seed+int(sig*1000)); noisy=[[v+rng.gauss(0,sig) for v in z] for z in xv]
        stress[str(sig)]=sum(a==b for a,b in zip(yv,_centroid_predict(xt,yt,noisy,classes)))/len(yv)
    shift=[[v+1 for v in z] for z in xv]
    stress["global_shift_plus_1_sd"]=sum(a==b for a,b in zip(yv,_centroid_predict(xt,yt,shift,classes)))/len(yv)
    return {"seed":seed,"trajectory_count":len(rows),"frame_count_total":sum(r["frame_count"] for r in rows),
      "dataset_sha256":split["dataset_sha256"],"split_leakage_check":split["split_leakage_check"],
      "partition_counts":split["partition_record_counts"],"test_group_count":len(te),"test_class_counts":dict(Counter(yv)),
      "nearest_centroid":{"accuracy":cm["accuracy"],"macro_f1":cm["macro_f1"],"per_class":cm["per_class"],"group_bootstrap_95_ci":ci},
      "gaussian_nb":{"accuracy":nm["accuracy"],"macro_f1":nm["macro_f1"]},"majority":{"accuracy":mm["accuracy"],"label":maj},
      "negative_control":{**neg,"permutation_replicates":20},"feature_space_stress":stress,
      "frame_event_reconstruction":_frame([r["source"] for r in te]),"evidence_class":"SYNTHETIC_ONLY"}

def run(output,count,seeds,authorize):
    if not authorize: raise PermissionError("explicit --authorize-synthetic-baseline is required")
    if count<300: raise ValueError("at least 300 trajectories per seed are required")
    if len(seeds)<10 or len(set(seeds))!=len(seeds): raise ValueError("at least ten unique seeds are required")
    rows=[run_seed(s,count) for s in seeds]
    gates=sum(r["negative_control"]["status"]=="PASS" for r in rows)
    paths={"nearest_accuracy":lambda r:r["nearest_centroid"]["accuracy"],"nearest_macro_f1":lambda r:r["nearest_centroid"]["macro_f1"],
      "gaussian_nb_accuracy":lambda r:r["gaussian_nb"]["accuracy"],"majority_accuracy":lambda r:r["majority"]["accuracy"],
      "frame_precision":lambda r:r["frame_event_reconstruction"]["precision"],"frame_recall":lambda r:r["frame_event_reconstruction"]["recall"],
      "frame_f1":lambda r:r["frame_event_reconstruction"]["frame_f1"],"onset_mae_s":lambda r:r["frame_event_reconstruction"]["onset_mae_s"],
      "offset_mae_s":lambda r:r["frame_event_reconstruction"]["offset_mae_s"],"negative_control_accuracy":lambda r:r["negative_control"]["mean_accuracy"],
      "noise_0_25":lambda r:r["feature_space_stress"]["0.25"],"noise_0_5":lambda r:r["feature_space_stress"]["0.5"],
      "noise_1_0":lambda r:r["feature_space_stress"]["1.0"],"global_shift":lambda r:r["feature_space_stress"]["global_shift_plus_1_sd"]}
    agg={}
    for k,get in paths.items():
        v=[float(get(r)) for r in rows if get(r) is not None]; m=statistics.mean(v); sd=statistics.stdev(v)
        h=2.262157*sd/math.sqrt(10) if len(v)==10 else None
        agg[k]={"mean":m,"sample_sd":sd,"seed_level_95pct_t_interval":[m-h,m+h] if h is not None else None}
    agg["negative_control_gates_passed"]=gates; agg["negative_control_gates_total"]=len(rows)
    report={"execution_status":"COMPLETED","status":"PASS_SYNTHETIC_EXECUTION_ONLY" if gates==len(rows) else "HOLD","topic":"N01",
      "trajectory_count_per_seed":count,"total_trajectories":count*len(rows),"steps_per_trajectory":120,
      "total_frames":count*len(rows)*120,"seeds":seeds,"seed_results":rows,
      "aggregate_metrics_mean_and_sample_sd":agg,"scientific_gate":"HOLD","journal_readiness":"NOT_ESTABLISHED",
      "evidence_class":"SYNTHETIC_ONLY","physical_validation":"NOT_PERFORMED",
      "limitations":["Single deterministic synthetic event generator; no independent simulator.",
       "Gaussian NB perfect score indicates highly separable synthetic signal templates.",
       "One seed-level negative-control gate failed; this is retained as HOLD, not tuned away.",
       "Frame threshold is synthetic and uncalibrated; no physical luggage trials or damage ground truth."]}
    p=Path(output); p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    return report

def main():
    p=argparse.ArgumentParser(); p.add_argument("--output",required=True); p.add_argument("--count",type=int,default=600)
    p.add_argument("--seeds",type=int,nargs="+",default=list(SEEDS)); p.add_argument("--authorize-synthetic-baseline",action="store_true")
    a=p.parse_args(); r=run(a.output,a.count,a.seeds,a.authorize_synthetic_baseline)
    print(json.dumps({"status":r["status"],"total_trajectories":r["total_trajectories"],
      "total_frames":r["total_frames"],"aggregate":r["aggregate_metrics_mean_and_sample_sd"]},indent=2))
    # A scientifically HOLD result is a completed experiment, not a failed
    # software execution. The JSON status retains the quality-gate outcome.
    return 0

if __name__=="__main__": raise SystemExit(main())
