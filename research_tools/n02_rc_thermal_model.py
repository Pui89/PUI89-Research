#!/usr/bin/env python3
"""One-node RC thermal network, residual observer and energy-control diagnostic for N02."""
from __future__ import annotations
import argparse,json,math,random,statistics
from pathlib import Path
SEEDS=(8901,18901,28901,38901,48901,58901,68901,78901,88901,98901)
DEGRADATIONS=('healthy','heatsink_resistance_increase','fan_efficiency_loss','airflow_obstruction')
DT=1.0; STEPS=600; CTH=500.0; RTH=1.50; G_FAN=.75; TCRIT=2.2621571627409915

def clip(x,a,b): return max(a,min(b,x))

def make_episode(seed,index):
    r=random.Random(seed*10000+index); ambient0=r.uniform(30,42); workload0=r.uniform(20,35)
    degradation=DEGRADATIONS[index%len(DEGRADATIONS)]; severity=r.uniform(1.25,1.9) if degradation!='healthy' else 1.0
    fault=r.random()<.10; fault_type=r.choice(('bias','stale')) if fault else 'none'
    amb=[]; work=[]
    for k in range(STEPS):
        amb.append(ambient0+1.5*math.sin(2*math.pi*k/300)+r.uniform(-.15,.15))
        work.append(clip(workload0+4*math.sin(2*math.pi*k/180)+r.uniform(-2,2),10,36))
    return {'ambient':amb,'workload':work,'degradation':degradation,'severity':severity,'sensor_fault':fault,'sensor_fault_type':fault_type,'noise_temp':[r.gauss(0,.18) for _ in range(STEPS)]}

def fan_command(mode,temp,integral):
    if mode=='fixed_high': return 4200.0,integral
    if mode=='thermostat': return (0.0 if temp<45 else clip(900+(temp-45)*115,0,4200)),integral
    if mode=='energy_aware_pi':
        error=temp-55.0; integral=clip(integral+error*DT,-100,100)
        return (0.0 if temp<45 else clip(400+140*error+5*integral,0,4200)),integral
    raise ValueError(mode)

def simulate(ep,mode,observer=False):
    td=ep['ambient'][0]+2; that=td; integral=0; energy=0; max_temp=td; max_measured=td; above75=0; residuals=[]; detect_at=None; run=0
    for k,(ta,p) in enumerate(zip(ep['ambient'],ep['workload'])):
        cmd,integral=fan_command(mode,td,integral)
        r_actual=RTH*ep['severity'] if ep['degradation']=='heatsink_resistance_increase' else RTH
        fan_factor=1/ep['severity'] if ep['degradation'] in ('fan_efficiency_loss','airflow_obstruction') else 1.0
        fan_power=12*(cmd/4200)**3
        g_actual=1/r_actual+G_FAN*(cmd/4200)*fan_factor
        td+=(p-(td-ta)*g_actual)/CTH*DT
        energy+=fan_power*DT/3600; max_temp=max(max_temp,td); above75+=1 if td>=75 else 0
        temp_meas=td+ep['noise_temp'][k]
        if ep['sensor_fault']:
            if ep['sensor_fault_type']=='bias': temp_meas+=3
            elif k>=120: temp_meas=last_temp_meas
        last_temp_meas=temp_meas; max_measured=max(max_measured,temp_meas)
        # Independent nominal one-node RC observer; uses measured fan command and ambient/workload only.
        g_hat=1/RTH+G_FAN*(cmd/4200)
        that+=(p-(that-ta)*g_hat)/CTH*DT
        residual=temp_meas-that; residuals.append(residual)
        valid=not ep['sensor_fault']
        if observer and valid and residual>1.0: run+=1
        else: run=0
        if observer and valid and run>=5 and detect_at is None: detect_at=k-4
    return {'energy_wh':energy,'max_temperature_c':max_temp,'max_measured_temperature_c':max_measured,'time_above_75_s':above75*DT,'residuals':residuals,'detection_time_s':None if detect_at is None else detect_at*DT,'final_residual_c':residuals[-1]}

def run_seed(seed,episodes):
    detect=[]; control={m:[] for m in ('fixed_high','thermostat','energy_aware_pi')}
    for i in range(episodes):
        ep=make_episode(seed,i); det=simulate(ep,'thermostat',observer=True); valid=not ep['sensor_fault']; truth=ep['degradation']!='healthy'
        detected=det['detection_time_s'] is not None if valid else None
        detect.append({'degradation':ep['degradation'],'sensor_fault':ep['sensor_fault'],'valid':valid,'truth':truth,'detected':detected,'detection_time_s':det['detection_time_s'],'final_residual_c':det['final_residual_c']})
        control['thermostat'].append(det); control['fixed_high'].append(simulate(ep,'fixed_high')); control['energy_aware_pi'].append(simulate(ep,'energy_aware_pi'))
    valid=[x for x in detect if x['valid']]; tp=sum(x['truth'] and x['detected'] for x in valid); fn=sum(x['truth'] and not x['detected'] for x in valid); fp=sum((not x['truth']) and x['detected'] for x in valid); tn=sum((not x['truth']) and not x['detected'] for x in valid)
    sens=tp/(tp+fn) if tp+fn else None; spec=tn/(tn+fp) if tn+fp else None; delays=[x['detection_time_s'] for x in valid if x['truth'] and x['detected'] and x['detection_time_s'] is not None]
    fixed=[(x['truth'],control['thermostat'][i]['max_measured_temperature_c']>=70) for i,x in enumerate(detect) if x['valid']]
    ftp=sum(a and b for a,b in fixed); ffn=sum(a and not b for a,b in fixed); ffp=sum((not a) and b for a,b in fixed); ftn=sum((not a) and not b for a,b in fixed)
    csummary={}
    for mode,vals in control.items(): csummary[mode]={'mean_energy_wh':statistics.mean(x['energy_wh'] for x in vals),'mean_max_temperature_c':statistics.mean(x['max_temperature_c'] for x in vals),'mean_time_above_75_s':statistics.mean(x['time_above_75_s'] for x in vals)}
    return {'seed':seed,'episode_count':episodes,'sensor_fault_episodes':sum(x['sensor_fault'] for x in detect),'detection':{'valid_episodes':len(valid),'tp':tp,'fp':fp,'fn':fn,'tn':tn,'sensitivity':sens,'specificity':spec,'mean_detection_delay_s':statistics.mean(delays) if delays else None,'fixed_70c_threshold_sensitivity':ftp/(ftp+ffn) if ftp+ffn else None,'fixed_70c_threshold_specificity':ftn/(ftn+ffp) if ftn+ffp else None},'control':csummary}

def agg(v):
    vals=[float(x) for x in v if x is not None]
    if not vals: return {'mean':None,'sample_sd':None,'seed_level_95pct_t_interval':None,'seed_count':0}
    m=statistics.mean(vals); sd=statistics.stdev(vals) if len(vals)>1 else 0; h=TCRIT*sd/math.sqrt(len(vals)) if len(vals)==10 else None
    return {'mean':m,'sample_sd':sd,'seed_level_95pct_t_interval':[m-h,m+h] if h is not None else None,'seed_count':len(vals)}

def run(out,episodes):
    out.mkdir(parents=True,exist_ok=False); rr=[run_seed(s,episodes) for s in SEEDS]; summary={}
    for metric in ('sensitivity','specificity','mean_detection_delay_s','fixed_70c_threshold_sensitivity','fixed_70c_threshold_specificity'): summary[f'detection.{metric}']=agg([r['detection'][metric] for r in rr])
    for mode in ('fixed_high','thermostat','energy_aware_pi'):
        for metric in ('mean_energy_wh','mean_max_temperature_c','mean_time_above_75_s'): summary[f'{mode}.{metric}']=agg([r['control'][mode][metric] for r in rr])
    report={'schema_version':'pui89.n02.rc.thermal.prototype.v2','topic':'N02','status':'PASS_SYNTHETIC_EXECUTION_ONLY','scientific_gate':'HOLD','evidence_class':'SYNTHETIC_ONLY','seeds':list(SEEDS),'episodes_per_seed':episodes,'total_episodes':episodes*len(SEEDS),'dt_s':DT,'steps_per_episode':STEPS,'residual_threshold_c':1.0,'consecutive_samples_required':5,'fixed_temperature_baseline_threshold_c':70.0,'thermal_limit_simulator_c':75.0,'seed_results':rr,'aggregate':summary,'physical_validation':'NOT_PERFORMED','registry_disposition':'PROPOSED_DOCUMENTED_ONLY; no scope promotion','limitations':['Reduced-order one-node RC simulator and nominal RC observer are synthetic engineering models, not physically validated thermal hardware.','Degradation labels are injected simulator parameters; the observer is evaluated against this model family only.','Sensor-fault episodes are excluded from residual detection metrics as UNKNOWN; fault diagnosis is not implemented.','Energy-control results are simulation-only and do not establish battery, enclosure, thermal safety or product performance.','Novelty against established thermal fault diagnosis and RC residual observers remains unresolved.']}
    (out/'n02_rc_thermal_report.json').write_text(json.dumps(report,indent=2)+'\n'); return report

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--output-dir',type=Path,required=True); p.add_argument('--episodes-per-seed',type=int,default=60); p.add_argument('--authorize-synthetic-baseline',action='store_true'); a=p.parse_args()
    if not a.authorize_synthetic_baseline: raise SystemExit('explicit --authorize-synthetic-baseline required')
    r=run(a.output_dir,a.episodes_per_seed); print(json.dumps(r['aggregate'],indent=2))
