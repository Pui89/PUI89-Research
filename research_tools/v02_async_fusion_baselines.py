#!/usr/bin/env python3
"""V02 synthetic freshness-aware asynchronous fusion diagnostic; no physical vehicle claims."""
from __future__ import annotations
import argparse,json,math,statistics,random
from pathlib import Path
from research_tools.generate_audit_12topic_dataset import build_topic_artifacts
from research_tools.integrated_synthetic_baseline import _encode,_centroid_predict,_gaussian_nb_predict
from research_tools.statistical_evaluation import per_class_metrics
SEEDS=(8901,18901,28901,38901,48901,58901,68901,78901,88901,98901)
SENSORS=('camera','radar','wheel_speed','imu'); TAU=.1; AGE_MAX=.2; Q_MIN=.5; SPREAD_MAX=.2; MIN_SENSORS=3; THRESHOLD=.5
TCRIT=2.2621571627409915

def _decide(x,mode):
    q=x['modality_quality']; age=x['sensor_timestamp_age_s']; est=x['normalized_hazard_estimates']
    if mode=='synchronous_mean': chosen=list(SENSORS); weights={s:1.0 for s in chosen}
    elif mode=='quality_weighted':
        chosen=[s for s in SENSORS if float(q[s])>=Q_MIN]
        weights={s:float(q[s]) for s in chosen}
    elif mode=='async_freshness_weighted':
        chosen=[s for s in SENSORS if float(q[s])>=Q_MIN and float(age[s])<=AGE_MAX]
        if len(chosen)<MIN_SENSORS: return None,None
        values=[float(est[s]) for s in chosen]
        if max(values)-min(values)>SPREAD_MAX: return None,None
        weights={s:float(q[s])*math.exp(-float(age[s])/TAU) for s in chosen}
    else: raise ValueError(mode)
    if mode!='synchronous_mean' and len(chosen)<MIN_SENSORS: return None,None
    if not chosen: return None,None
    total=sum(weights.values()); score=sum(weights[s]*float(est[s]) for s in chosen)/total
    return ('hazard' if score>=THRESHOLD else 'no_declared_hazard'),score

def _metrics(y,pred,all_test_count):
    pairs=[(a,p) for a,p in zip(y,pred) if p is not None]
    if not pairs: return {'accepted':0,'coverage':0.0,'accuracy':None,'macro_f1':None,'selective_risk':None,'false_safe_rate':None,'false_alarm_rate':None}
    yy=[a for a,p in pairs]; pp=[p for a,p in pairs]; m=per_class_metrics(yy,pp)
    hazard=sum(a=='hazard' for a in yy); safe=sum(a=='no_declared_hazard' for a in yy)
    fs=sum(a=='hazard' and p=='no_declared_hazard' for a,p in pairs)
    fa=sum(a=='no_declared_hazard' and p=='hazard' for a,p in pairs)
    return {'accepted':len(pairs),'coverage':len(pairs)/all_test_count if all_test_count else 0.0,'accuracy':m['accuracy'],'macro_f1':m['macro_f1'],'selective_risk':1-m['accuracy'],'false_safe_rate':fs/hazard if hazard else None,'false_alarm_rate':fa/safe if safe else None}

def _model(rows):
    tr=[r for r in rows if r['split']=='train' and r['ground_truth']['status']=='KNOWN']; te=[r for r in rows if r['split']=='test' and r['ground_truth']['status']=='KNOWN']
    ytr=[r['ground_truth']['value']['risk_state'] for r in tr]; yte=[r['ground_truth']['value']['risk_state'] for r in te]
    xtr,xte,cols=_encode(tr,te); means=[sum(v[j] for v in xtr)/len(xtr) for j in range(len(cols))]; scales=[math.sqrt(sum((v[j]-means[j])**2 for v in xtr)/len(xtr)) or 1 for j in range(len(cols))]
    xtr=[[(v[j]-means[j])/scales[j] for j in range(len(cols))] for v in xtr]; xte=[[(v[j]-means[j])/scales[j] for j in range(len(cols))] for v in xte]
    cls=sorted(set(ytr)); cen=_centroid_predict(xtr,ytr,xte,cls); nb=_gaussian_nb_predict(xtr,ytr,xte,cls); maj=max(cls,key=lambda z:sum(v==z for v in ytr)); return {'nearest_centroid':per_class_metrics(yte,cen),'gaussian_nb':per_class_metrics(yte,nb),'majority_accuracy':sum(a==maj for a in yte)/len(yte)}

def one(seed,count):
    payload,meta=build_topic_artifacts('V02',count,seed); rows=[json.loads(x) for x in payload.decode().splitlines() if x.strip()]
    if meta['structural_audit']['status']!='PASS' or meta['semantic_audit']['status']!='PASS': raise ValueError('audit failed')
    groups={}
    for r in rows: groups.setdefault(r['scenario_group_id'],set()).add(r['split'])
    if any(len(v)!=1 for v in groups.values()): raise ValueError('group split leakage')
    test=[r for r in rows if r['split']=='test']; known=[r for r in test if r['ground_truth']['status']=='KNOWN']; y=[r['ground_truth']['value']['risk_state'] for r in known]
    out={'seed':seed,'record_count':len(rows),'test_count':len(test),'known_test_count':len(known),'known_coverage':len(known)/len(test),'test_group_count':len({r['scenario_group_id'] for r in test}),'dataset_sha256':meta['sha256_jsonl'],'split_leakage_check':'PASS'}
    for mode in ('synchronous_mean','quality_weighted','async_freshness_weighted'):
        preds=[_decide(r['inputs'],mode)[0] for r in known]
        out[mode]=_metrics(y,preds,len(test))
    stress={}
    for fault in ('single_sensor_dropout','single_sensor_stale','single_sensor_bias'):
        pred=[]
        for row in known:
            x=json.loads(json.dumps(row['inputs'])); sensor=max(SENSORS,key=lambda s:float(x['modality_quality'][s]))
            if fault=='single_sensor_dropout': x['modality_quality'][sensor]=0.0
            elif fault=='single_sensor_stale': x['sensor_timestamp_age_s'][sensor]=.3
            else: x['normalized_hazard_estimates'][sensor]=min(1.0,float(x['normalized_hazard_estimates'][sensor])+.25)
            pred.append(_decide(x,'async_freshness_weighted')[0])
        stress[fault]=_metrics(y,pred,len(test))
    out['fault_stress']=stress; out['model_baseline']=_model(rows)
    return out

def agg(vals):
    v=[float(x) for x in vals if x is not None]; m=statistics.mean(v); sd=statistics.stdev(v) if len(v)>1 else 0; h=TCRIT*sd/math.sqrt(len(v)) if len(v)==10 else None; ci=[m-h,m+h] if h is not None else None
    if ci and all(0<=x<=1 for x in v): ci=[max(0,ci[0]),min(1,ci[1])]
    return {'mean':m,'sample_sd':sd,'seed_level_95pct_t_interval':ci,'seed_count':len(v)}

def run(out,count,authorize):
    if not authorize: raise PermissionError('explicit --authorize-synthetic-baseline required')
    out.mkdir(parents=True,exist_ok=False); rr=[one(s,count) for s in SEEDS]
    summary={}
    for mode in ('synchronous_mean','quality_weighted','async_freshness_weighted'):
        for metric in ('accuracy','macro_f1','coverage','selective_risk','false_safe_rate','false_alarm_rate'):
            summary[f'{mode}.{metric}']=agg([r[mode][metric] for r in rr])
    for fault in ('single_sensor_dropout','single_sensor_stale','single_sensor_bias'):
        for metric in ('accuracy','coverage','selective_risk','false_safe_rate','false_alarm_rate'):
            summary[f'{fault}.{metric}']=agg([r['fault_stress'][fault][metric] for r in rr])
    for model in ('nearest_centroid','gaussian_nb'):
        for metric in ('accuracy','macro_f1'):
            summary[f'{model}.{metric}']=agg([r['model_baseline'][model][metric] for r in rr])
    summary['majority_accuracy']=agg([r['model_baseline']['majority_accuracy'] for r in rr]); summary['known_coverage']=agg([r['known_coverage'] for r in rr])
    report={'schema_version':'pui89.v02.async.fusion.diagnostic.v1','status':'PASS_SYNTHETIC_EXECUTION_ONLY','topic':'V02','seeds':list(SEEDS),'records_per_seed':count,'total_records':count*len(SEEDS),'seed_results':rr,'aggregate':summary,'scientific_gate':'HOLD','evidence_class':'SYNTHETIC_ONLY','physical_validation':'NOT_PERFORMED','limitations':['The generator uses one static latent risk value per record; this is freshness-aware asynchronous fusion, not dynamic temporal state estimation.','Ground-truth KNOWN eligibility uses the same quality, timestamp-age, modality-count and spread thresholds as the asynchronous gate.','Sensor estimates are noisy synthetic scalar proxies, not camera/radar/IMU streams or calibrated vehicle measurements.','No physical vehicle or road validation; no claim of deployable vehicle safety.']}
    (out/'v02_async_fusion_report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n'); return report

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--output-dir',type=Path,required=True); p.add_argument('--count',type=int,default=1200); p.add_argument('--authorize-synthetic-baseline',action='store_true'); a=p.parse_args(); r=run(a.output_dir,a.count,a.authorize_synthetic_baseline); print(json.dumps({'status':r['status'],'aggregate':r['aggregate']},indent=2))
