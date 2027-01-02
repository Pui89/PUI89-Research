#!/usr/bin/env python3
"""Group-max split-conformal comparator for synthetic PUI89 C02 data.

This is a synthetic-only comparison against the existing validation-fitted
Monte Carlo scale selector. It is not a reproduction of Dong and Li (2026).
"""
from __future__ import annotations
import argparse, hashlib, json, math, random
from collections import defaultdict
from pathlib import Path
from statistics import mean

def triangulate(x):
    k=x["camera_intrinsics"]
    fx,fy,cx,cy=map(float,(k["fx_px"],k["fy_px"],k["cx_px"],k["cy_px"]))
    offsets=x["camera_lateral_offsets_m"]; obs=[]
    for p in x["projected_pixels"]:
        if p.get("occluded"): continue
        j=int(p["view_id"])
        if 0<=j<len(offsets):
            obs.append(((float(p["u_px"])-cx)/fx,(float(p["v_px"])-cy)/fy,float(offsets[j])))
    n=len(obs)
    if n<2: return None
    sx=sum(v[0] for v in obs); sx2=sum(v[0]**2 for v in obs)
    so=sum(v[2] for v in obs); sxo=sum(v[0]*v[2] for v in obs)
    det=n*sx2-sx*sx
    if abs(det)<1e-12: return None
    xx=(so*sx2-sx*sxo)/det; zz=(-n*sxo+sx*so)/det
    if not math.isfinite(zz) or zz<=0: return None
    return [xx,zz*sum(v[1] for v in obs)/n,zz]

def mc_radius(x, rid, draws):
    sigma=float(x.get("projection_noise_sigma_px",.35))
    rng=random.Random(int(hashlib.sha256(str(rid).encode()).hexdigest()[:8],16))
    points=[]
    for _ in range(draws):
        y=dict(x); pixels=[]
        for p in x["projected_pixels"]:
            q=dict(p)
            if not q.get("occluded"):
                q["u_px"]=float(q["u_px"])+rng.gauss(0,sigma)
                q["v_px"]=float(q["v_px"])+rng.gauss(0,sigma)
            pixels.append(q)
        y["projected_pixels"]=pixels; v=triangulate(y)
        if v is not None: points.append(v)
    if len(points)<max(20,draws//2): return None
    center=[mean(p[i] for p in points) for i in range(3)]
    radii=sorted(math.dist(p,center) for p in points)
    return radii[min(len(radii)-1,math.ceil(.95*len(radii))-1)]

def qfinite(scores,alpha):
    a=sorted(scores); rank=math.ceil((len(a)+1)*(1-alpha))
    return math.inf if rank>len(a) else a[rank-1]

def wilson(k,n):
    if not n: return [None,None]
    z=1.959963984540054; p=k/n; d=1+z*z/n
    c=(p+z*z/(2*n))/d
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return [max(0,c-h),min(1,c+h)]

def run_seed(folder,alpha,scale,draws):
    manifest=json.loads((folder/"manifest.json").read_text())
    meta=manifest["topics"]["C02"]; raw=(folder/"C02.jsonl").read_bytes()
    if hashlib.sha256(raw).hexdigest()!=meta["sha256_jsonl"]: raise ValueError(f"{folder}: SHA-256 mismatch")
    rows=[json.loads(line) for line in raw.decode().splitlines() if line.strip()]
    if len(rows)!=meta["record_count"]: raise ValueError(f"{folder}: record count mismatch")
    splits=defaultdict(set)
    for r in rows: splits[r["scenario_group_id"]].add(r["split"])
    if any(len(v)!=1 for v in splits.values()): raise ValueError(f"{folder}: group crosses splits")
    records=[]
    for r in rows:
        if r["ground_truth"]["status"]!="KNOWN": continue
        estimate=triangulate(r["inputs"])
        if estimate is None: continue
        truth=r["ground_truth"]["value"]["center_camera_m"]
        radius=mc_radius(r["inputs"],r["record_id"],draws)
        if radius is not None and radius>0:
            records.append((r["split"],r["scenario_group_id"],math.dist(estimate,truth),radius))
    val=[r for r in records if r[0]=="validation"]; test=[r for r in records if r[0]=="test"]
    vg=defaultdict(list)
    for _,g,e,r in val: vg[g].append(e/r)
    q=qfinite([max(v) for v in vg.values()],alpha)
    ch=[e<=q*r for _,_,e,r in test]; sh=[e<=scale*r for _,_,e,r in test]
    cg=defaultdict(list); sg=defaultdict(list)
    for row,a,b in zip(test,ch,sh): cg[row[1]].append(a); sg[row[1]].append(b)
    ck=sum(all(v) for v in cg.values()); sk=sum(all(v) for v in sg.values()); ng=len(cg)
    return {
      "seed_directory":folder.name,"validation_groups":len(vg),"test_records":len(test),"test_groups":ng,
      "group_score_quantile":q,"conformal_record_coverage":mean(ch),
      "conformal_group_coverage":ck/ng,"conformal_group_wilson95":wilson(ck,ng),
      "current_scale":scale,"current_record_coverage":mean(sh),
      "current_group_coverage":sk/ng,"current_group_wilson95":wilson(sk,ng),
      "mean_conformal_radius_m":mean(q*r for _,_,_,r in test),
      "mean_current_radius_m":mean(scale*r for _,_,_,r in test),
      "quantile_is_max_calibration_group_score":math.isclose(q,max(max(v) for v in vg.values()))
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dataset-root",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--alpha",type=float,default=.05)
    p.add_argument("--current-scale",type=float,default=1.25)
    p.add_argument("--draws",type=int,default=64)
    a=p.parse_args()
    if not 0<a.alpha<1 or a.draws<20: p.error("alpha must be in (0,1); draws >= 20")
    folders=sorted(x for x in a.dataset_root.glob("seed_*") if (x/"C02.jsonl").is_file())
    if not folders: p.error("no seed_*/C02.jsonl datasets found")
    results=[run_seed(x,a.alpha,a.current_scale,a.draws) for x in folders]
    out={"schema_version":"1.0","method":"group_max_split_conformal_on_MC_normalized_position_error",
         "evidence_class":"SYNTHETIC_ONLY","alpha":a.alpha,"draws":a.draws,"results":results,
         "summary":{"seeds":len(results),
          "mean_conformal_record_coverage":mean(x["conformal_record_coverage"] for x in results),
          "mean_conformal_group_coverage":mean(x["conformal_group_coverage"] for x in results),
          "mean_current_record_coverage":mean(x["current_record_coverage"] for x in results),
          "mean_current_group_coverage":mean(x["current_group_coverage"] for x in results),
          "mean_conformal_radius_m":mean(x["mean_conformal_radius_m"] for x in results),
          "mean_current_radius_m":mean(x["mean_current_radius_m"] for x in results)},
         "limitations":["Synthetic pinhole projection only; no orchard or physical camera validation.",
          "Group exchangeability is assumed, not established by this simulator.",
          "Only 19-20 valid calibration groups per seed; finite-sample quantile is the maximum group score.",
          "This comparator is not a reproduction of Dong and Li (2026).",
          "Both methods use the same Monte Carlo score family; calibration rule is the changed factor."]}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps({"status":"COMPLETED_SYNTHETIC_COMPARISON","summary":out["summary"]},indent=2))
if __name__=="__main__": main()
