#!/usr/bin/env python3
"""Synthetic H01 privacy-utility and cross-session linkability attack; no real household data."""
from __future__ import annotations
import argparse,json,math,random,statistics
from pathlib import Path
SEEDS=(8901,18901,28901,38901,48901,58901,68901,78901,88901,98901)
NOISE_LEVELS=(0.0,.05,.10,.20,.30,.50)
HOUSEHOLDS=100; SESSIONS=5; HOURS=24

def clip(x): return max(0.0,min(1.0,x))

def make_schedule(rng):
    p=[.12]*HOURS
    a=rng.randint(6,10); da=rng.randint(2,4); b=rng.randint(16,21); db=rng.randint(2,5)
    for h in range(a,min(HOURS,a+da)): p[h]=.88
    for h in range(b,min(HOURS,b+db)): p[h]=.90
    if rng.random()<.2:
        for h in range(9,17): p[h]=.55
    return p

def session(rng,prob,privacy_noise):
    truth=[]; motion=[]; thermal=[]; door=[]
    for p in prob:
        occ=1 if rng.random()<p else 0; truth.append(occ)
        m=(.62 if occ else .25)+rng.gauss(0,.12)+rng.gauss(0,privacy_noise)
        t=(.58 if occ else .20)+rng.gauss(0,.12)+rng.gauss(0,privacy_noise)
        motion.append(clip(m)); thermal.append(clip(t)); door.append(1 if occ and rng.random()<.25 else 0)
    score=[.45*m+.45*t+.10*d for m,t,d in zip(motion,thermal,door)]
    pred=[1 if s>=.43 else 0 for s in score]
    return {'truth':truth,'motion':motion,'thermal':thermal,'door':door,'score':score,'pred':pred}

def linkability(references,queries):
    correct=0; total=0; top5=0
    for hid,sessions in queries.items():
        for q in sessions:
            ranked=[]
            for candidate,ref in references.items():
                d=sum((a-b)**2 for a,b in zip(q['score'],ref['score']))/HOURS
                ranked.append((d,candidate))
            ranked.sort(); total+=1
            if ranked[0][1]==hid: correct+=1
            if hid in [x[1] for x in ranked[:5]]: top5+=1
    return {'top1_accuracy':correct/total,'top5_accuracy':top5/total,'random_top1':1/HOUSEHOLDS,'queries':total}

def one(seed,noise):
    rng=random.Random(seed+int(noise*10000)); schedules={h:make_schedule(rng) for h in range(HOUSEHOLDS)}
    refs={}; queries={}; alltruth=[]; allpred=[]
    for h in range(HOUSEHOLDS):
        ss=[session(rng,schedules[h],noise) for _ in range(SESSIONS)]
        refs[h]=ss[0]; queries[h]=ss[1:]
        for s in ss: alltruth.extend(s['truth']); allpred.extend(s['pred'])
    tp=sum(a==1 and b==1 for a,b in zip(alltruth,allpred)); fp=sum(a==0 and b==1 for a,b in zip(alltruth,allpred)); fn=sum(a==1 and b==0 for a,b in zip(alltruth,allpred)); tn=sum(a==0 and b==0 for a,b in zip(alltruth,allpred))
    acc=(tp+tn)/len(alltruth); prec=tp/(tp+fp) if tp+fp else 0; rec=tp/(tp+fn) if tp+fn else 0; f1=2*prec*rec/(prec+rec) if prec+rec else 0
    return {'seed':seed,'privacy_noise_sigma':noise,'households':HOUSEHOLDS,'sessions_per_household':SESSIONS,'hour_bins':HOURS,'occupancy':{'accuracy':acc,'precision':prec,'recall':rec,'f1':f1,'tp':tp,'fp':fp,'fn':fn,'tn':tn},'linkability':linkability(refs,queries)}

def agg(vals):
    m=statistics.mean(vals); sd=statistics.stdev(vals); h=2.2621571627409915*sd/math.sqrt(len(vals)); return {'mean':m,'sample_sd':sd,'seed_level_95pct_t_interval':[max(0,m-h),min(1,m+h)]}

def run(out):
    out.mkdir(parents=True,exist_ok=False); results=[]
    for noise in NOISE_LEVELS:
        rr=[one(seed,noise) for seed in SEEDS]; results.extend(rr)
    summary={}
    for noise in NOISE_LEVELS:
        rr=[r for r in results if r['privacy_noise_sigma']==noise]
        summary[str(noise)]={'occupancy_accuracy':agg([r['occupancy']['accuracy'] for r in rr]),'occupancy_f1':agg([r['occupancy']['f1'] for r in rr]),'linkability_top1':agg([r['linkability']['top1_accuracy'] for r in rr]),'linkability_top5':agg([r['linkability']['top5_accuracy'] for r in rr])}
    report={'schema_version':'pui89.h01.privacy.linkability.v1','status':'PASS_SYNTHETIC_ATTACK_EXECUTION_ONLY','topic':'H01','seeds':list(SEEDS),'households_per_seed':HOUSEHOLDS,'sessions_per_household':SESSIONS,'total_sessions_per_seed':HOUSEHOLDS*SESSIONS,'noise_levels':list(NOISE_LEVELS),'seed_results':results,'aggregate':summary,'scientific_gate':'HOLD','evidence_class':'SYNTHETIC_ONLY','privacy_guarantee':'NONE; this is not differential privacy','limitations':['Synthetic routines only; no real household or resident data.','Household IDs are used only as attack-evaluation labels and never as estimator or attacker features.','The adversary links sessions using the same identity-free motion/thermal/door-derived score sequence; this demonstrates routine-pattern linkability, not direct identity disclosure.','The added Gaussian noise is a utility/privacy stress parameter, not a calibrated or formally private mechanism.']}
    (out/'h01_privacy_linkability_report.json').write_text(json.dumps(report,indent=2)+'\n'); return report

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--output-dir',type=Path,required=True); a=p.parse_args(); r=run(a.output_dir); print(json.dumps(r['aggregate'],indent=2))
