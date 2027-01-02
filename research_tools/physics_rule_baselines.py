#!/usr/bin/env python3
"""Evaluate generator-aligned physics-rule and conservative interval baselines for S01/V01/M01."""
from __future__ import annotations
import argparse, json, math, statistics
from pathlib import Path
from research_tools.generate_audit_12topic_dataset import build_topic_artifacts
from research_tools.integrated_synthetic_baseline import _encode, _centroid_predict, _gaussian_nb_predict
from research_tools.statistical_evaluation import per_class_metrics

SEEDS=(8901,18901,28901,38901,48901,58901,68901,78901,88901,98901)
TCRIT=2.2621571627409915

def _metrics(y,pred):
    keep=[(a,p) for a,p in zip(y,pred) if p is not None]
    if not keep: return {'accepted':0,'coverage':0.0,'accuracy':None,'macro_f1':None,'false_safe_rate':None,'false_alarm_rate':None}
    yy=[a for a,_ in keep]; pp=[p for _,p in keep]
    m=per_class_metrics(yy,pp)
    if yy and yy[0] in ('traversable','non_traversable'):
        false_safe=sum(a=='non_traversable' and p=='traversable' for a,p in keep)
        denom=sum(a=='non_traversable' for a in yy)
        false_alarm=sum(a=='traversable' and p=='non_traversable' for a,p in keep)
        safe_denom=sum(a=='traversable' for a in yy)
    else:
        false_safe=sum(a=='hazard' and p=='no_declared_hazard' for a,p in keep)
        denom=sum(a=='hazard' for a in yy)
        false_alarm=sum(a=='no_declared_hazard' and p=='hazard' for a,p in keep)
        safe_denom=sum(a=='no_declared_hazard' for a in yy)
    return {'accepted':len(keep),'coverage':len(keep)/len(y) if y else 0.0,
            'accuracy':m['accuracy'],'macro_f1':m['macro_f1'],
            'false_safe_rate':false_safe/denom if denom else None,
            'false_alarm_rate':false_alarm/safe_denom if safe_denom else None}

def _interval_decision(topic,x):
    if topic=='S01':
        if not x.get('geometry_known'): return None
        sig={'slope_deg':3.0,'roughness_index':.08,'step_height_m':.025,'footprint_clearance_m':.03,'friction_coefficient':.05}
        limits={'slope_deg':25.0,'roughness_index':.55,'step_height_m':.18,'footprint_clearance_m':.18,'friction_coefficient':.35}
        safe=[]; unsafe=[]
        for k,lim in limits.items():
            v=float(x[k]); d=2*sig[k]
            if k in ('slope_deg','roughness_index','step_height_m'):
                safe.append(v+d<=lim); unsafe.append(v-d>lim)
            else:
                safe.append(v-d>=lim); unsafe.append(v+d<lim)
        if all(safe): return 'traversable'
        if any(unsafe): return 'non_traversable'
        return None
    if topic=='V01':
        d=float(x['hazard_distance_measurement_m']); v=float(x['ego_speed_measurement_mps'])
        sd=.25+.02*d; sv=.15
        vmin=max(.001,v-2*sv); vmax=max(.001,v+2*sv)
        ttc_low=max(0,d-2*sd)/vmax; ttc_high=(d+2*sd)/vmin
        w=float(x['water_depth_measurement_mm']); mu=float(x['road_friction_estimate'])
        hazard=(ttc_high<3.0) or (w-24>300) or (mu+.05<.25)
        nohaz=(ttc_low>=3.0) and (w+24<=300) and (mu-.05>=.25)
        if hazard: return 'hazard'
        if nohaz: return 'no_declared_hazard'
        return None
    if topic=='M01':
        w=float(x['rider_view_water_depth_estimate_mm']); sw=43.0  # fixed worst-case declared generator noise bound; not sample-specific oracle metadata
        cur=float(x['water_current_estimate_mps']); vis=float(x['surface_visibility_estimate'])
        hazard=(w-2*sw>100) or (cur-.16>.7) or (vis+.08<.25)
        nohaz=(w+2*sw<=100) and (cur+.16<=.7) and (vis-.08>=.25)
        if hazard: return 'hazard'
        if nohaz: return 'no_declared_hazard'
        return None
    raise ValueError(topic)

def _direct_decision(topic,x):
    if topic=='S01':
        if not x.get('geometry_known'): return None
        safe=(float(x['slope_deg'])<=25 and float(x['roughness_index'])<=.55 and float(x['step_height_m'])<=.18 and float(x['footprint_clearance_m'])>=.18 and float(x['friction_coefficient'])>=.35)
        return 'traversable' if safe else 'non_traversable'
    if topic=='V01':
        if int(x['usable_modality_count'])<2: return None
        ttc=float(x['hazard_distance_measurement_m'])/max(float(x['ego_speed_measurement_mps']),.1)
        hazard=ttc<3 or float(x['water_depth_measurement_mm'])>300 or float(x['road_friction_estimate'])<.25
        return 'hazard' if hazard else 'no_declared_hazard'
    if topic=='M01':
        if not x.get('water_surface_reference_known') or float(x['camera_quality'])<.25: return None
        hazard=float(x['rider_view_water_depth_estimate_mm'])>100 or float(x['water_current_estimate_mps'])>.7 or float(x['surface_visibility_estimate'])<.25
        return 'hazard' if hazard else 'no_declared_hazard'
    raise ValueError(topic)

def _model_baseline(rows,topic):
    train=[r for r in rows if r['split']=='train' and r['ground_truth']['status']=='KNOWN']
    test=[r for r in rows if r['split']=='test' and r['ground_truth']['status']=='KNOWN']
    def label(r):
        value=r['ground_truth']['value']
        return value if isinstance(value,str) else value.get('hazard_state')
    ytr=[label(r) for r in train]; yte=[label(r) for r in test]
    xtr,xte,cols=_encode(train,test)
    means=[sum(v[j] for v in xtr)/len(xtr) for j in range(len(cols))]
    scales=[math.sqrt(sum((v[j]-means[j])**2 for v in xtr)/len(xtr)) or 1.0 for j in range(len(cols))]
    xtr=[[(v[j]-means[j])/scales[j] for j in range(len(cols))] for v in xtr]
    xte=[[(v[j]-means[j])/scales[j] for j in range(len(cols))] for v in xte]
    classes=sorted(set(ytr)); pred=_centroid_predict(xtr,ytr,xte,classes); nb=_gaussian_nb_predict(xtr,ytr,xte,classes)
    maj=max(classes,key=lambda cl:sum(v==cl for v in ytr)); mp=[maj]*len(yte)
    return {'nearest_centroid':per_class_metrics(yte,pred),'gaussian_naive_bayes':per_class_metrics(yte,nb),'majority_class':{'accuracy':sum(a==b for a,b in zip(yte,mp))/len(yte)}}

def one(topic,seed,count):
    payload, metadata=build_topic_artifacts(topic,count,seed)
    rows=[json.loads(line) for line in payload.decode('utf-8').splitlines() if line.strip()]
    if metadata['structural_audit']['status']!='PASS' or metadata['semantic_audit']['status']!='PASS': raise ValueError(f'{topic} audit failed')
    group_splits={}
    for row in rows: group_splits.setdefault(row['scenario_group_id'],set()).add(row['split'])
    if any(len(v)!=1 for v in group_splits.values()): raise ValueError('scenario-group split leakage')
    test=[r for r in rows if r['split']=='test']
    known=[r for r in test if r['ground_truth']['status']=='KNOWN']
    y=[r['ground_truth']['value'] if isinstance(r['ground_truth']['value'],str) else r['ground_truth']['value'].get('hazard_state') for r in known]
    direct=[_direct_decision(topic,r['inputs']) for r in known]
    interval=[_interval_decision(topic,r['inputs']) for r in known]
    return {'topic':topic,'seed':seed,'record_count':len(rows),'test_count':len(test),'known_test_count':len(known),
      'test_group_count':len({r['scenario_group_id'] for r in test}),'known_coverage':len(known)/len(test) if test else 0,
      'dataset_sha256':metadata['sha256_jsonl'],'split_leakage_check':'PASS',
      'direct_rule':_metrics(y,direct),'conservative_interval_rule':_metrics(y,interval),
      'model_baseline':_model_baseline(rows,topic)}

def agg(values):
    vals=[float(v) for v in values if v is not None]
    m=statistics.mean(vals); sd=statistics.stdev(vals) if len(vals)>1 else 0
    h=TCRIT*sd/math.sqrt(len(vals)) if len(vals)==10 else None
    ci=[m-h,m+h] if h is not None else None
    if ci is not None and all(0.0 <= v <= 1.0 for v in vals): ci=[max(0.0,ci[0]),min(1.0,ci[1])]
    return {'mean':m,'sample_sd':sd,'seed_level_95pct_t_interval':ci,'seed_count':len(vals)}

def run(out,count,authorize):
    if not authorize: raise PermissionError("explicit --authorize-synthetic-baseline is required")
    out.mkdir(parents=True,exist_ok=False); allres={}
    for topic in ('S01','V01','M01'):
        rr=[one(topic,s,count) for s in SEEDS]; allres[topic]=rr
    summary={}
    for topic,rr in allres.items():
        summary[topic]={}
        for method in ('direct_rule','conservative_interval_rule'):
            for metric in ('accuracy','macro_f1','coverage','false_safe_rate','false_alarm_rate'):
                summary[topic][f'{method}.{metric}']=agg([r[method][metric] for r in rr])
        for metric in ('accuracy','macro_f1'):
            summary[topic][f'nearest_centroid.{metric}']=agg([r['model_baseline']['nearest_centroid'][metric] for r in rr])
            summary[topic][f'gaussian_nb.{metric}']=agg([r['model_baseline']['gaussian_naive_bayes'][metric] for r in rr])
        summary[topic]['majority_accuracy']=agg([r['model_baseline']['majority_class']['accuracy'] for r in rr])
        summary[topic]['known_test_coverage']=agg([r['known_coverage'] for r in rr])
    report={'schema_version':'pui89.physics.rules.baseline.v1','status':'PASS_SYNTHETIC_EXECUTION_ONLY','evidence_class':'SYNTHETIC_ONLY',
      'seeds':list(SEEDS),'records_per_topic_per_seed':count,'topics':allres,'aggregate':summary,
      'scientific_gate':'HOLD','physical_validation':'NOT_PERFORMED','limitations':[
       'Rules intentionally use the same published simulator thresholds as the deterministic label definition; this is a generator-aligned reference heuristic, not an independent novel method.',
       'The direct rules use noisy synthetic tabular sensor/geometry measurements, not RGB imagery.',
       'The conservative interval rules use declared synthetic noise parameters; these are not physically calibrated.',
       'No physical robot, road, vehicle, rider-view image or water-depth reference validation was performed.' ]}
    p=out/'physics_rule_baseline_report.json'; p.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    return report

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--output-dir',type=Path,required=True); ap.add_argument('--count',type=int,default=1200); ap.add_argument('--authorize-synthetic-baseline',action='store_true'); a=ap.parse_args()
    r=run(a.output_dir,a.count,a.authorize_synthetic_baseline); print(json.dumps({'status':r['status'],'topics':{k:v for k,v in r['aggregate'].items()}},indent=2))
