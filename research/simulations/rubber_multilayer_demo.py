#!/usr/bin/env python3
"""Synthetic multilayer viscoelastic interface demonstrator."""
from __future__ import annotations
import argparse, csv, math
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Layer:
    name: str
    density_kg_m3: float
    thickness_m: float
    youngs_modulus_pa: float
    damping_ratio: float

@dataclass(frozen=True)
class Scenario:
    name: str
    layers: tuple[Layer, ...]
    payload_mass_kg: float = 0.5
    area_m2: float = 0.01
    mount_stiffness_n_m: float = 50000.0
    mount_damping_ratio: float = 0.20

def _validate(s):
    if s.payload_mass_kg <= 0 or s.area_m2 <= 0: raise ValueError("Payload mass and area must be positive.")
    if s.mount_stiffness_n_m <= 0 or s.mount_damping_ratio < 0: raise ValueError("Mount stiffness must be positive and damping non-negative.")
    for x in s.layers:
        if min(x.density_kg_m3,x.thickness_m,x.youngs_modulus_pa)<=0 or x.damping_ratio<0: raise ValueError("Invalid layer properties.")

def _properties(s):
    masses=[x.density_kg_m3*s.area_m2*x.thickness_m for x in s.layers]+[s.payload_mass_kg]
    stiffness=[x.youngs_modulus_pa*s.area_m2/x.thickness_m for x in s.layers]+[s.mount_stiffness_n_m]
    damping=[]
    for i,(k,zeta) in enumerate(zip(stiffness,[x.damping_ratio for x in s.layers]+[s.mount_damping_ratio])):
        mr=masses[i] if i==0 else masses[i-1]*masses[i]/(masses[i-1]+masses[i])
        damping.append(2*zeta*math.sqrt(k*mr))
    return masses,stiffness,damping

def _base_motion(t,A,f):
    w=2*math.pi*f
    return -A*math.sin(w*t)/w**2, A*math.cos(w*t)/w, A*math.sin(w*t)

def _derivative(t,state,s,A,f):
    masses,k,c=_properties(s); n=len(masses); y,yd,_=_base_motion(t,A,f)
    q,v=state[:n],state[n:]; acc=[0.0]*n
    for i in range(n):
        lq=y if i==0 else q[i-1]; lv=yd if i==0 else v[i-1]
        fl=k[i]*(lq-q[i])+c[i]*(lv-v[i]); fr=0.0
        if i<n-1: fr=k[i+1]*(q[i+1]-q[i])+c[i+1]*(v[i+1]-v[i])
        acc[i]=(fl+fr)/masses[i]
    return v+acc

def simulate(s,amplitude=1.0,frequency=8.0,duration=5.0,sample_rate=5000.0):
    _validate(s)
    if frequency<=0 or duration<=0 or sample_rate<=0: raise ValueError("Frequency, duration and sample rate must be positive.")
    n=len(s.layers)+1; dt=1/sample_rate; steps=int(duration*sample_rate); state=[0.0]*(2*n); rows=[]
    for step in range(steps+1):
        t=step*dt; by,_,ba=_base_motion(t,amplitude,frequency); deriv=_derivative(t,state,s,amplitude,frequency)
        rows.append({"time_s":t,"base_displacement_m":by,"base_acceleration_m_s2":ba,"payload_relative_displacement_m":state[n-1],"payload_absolute_acceleration_m_s2":deriv[2*n-1]+ba})
        if step==steps: break
        k1=_derivative(t,state,s,amplitude,frequency)
        s2=[a+dt*b/2 for a,b in zip(state,k1)]; k2=_derivative(t+dt/2,s2,s,amplitude,frequency)
        s3=[a+dt*b/2 for a,b in zip(state,k2)]; k3=_derivative(t+dt/2,s3,s,amplitude,frequency)
        s4=[a+dt*b for a,b in zip(state,k3)]; k4=_derivative(t+dt,s4,s,amplitude,frequency)
        state=[a+dt*(b+2*c+2*d+e)/6 for a,b,c,d,e in zip(state,k1,k2,k3,k4)]
    return rows

def rms(vals):
    if not vals: raise ValueError("RMS requires values.")
    return math.sqrt(sum(x*x for x in vals)/len(vals))

def summarize(name,rows,s):
    steady=rows[int(len(rows)*.4):]; base=rms([r["base_acceleration_m_s2"] for r in steady]); payload=rms([r["payload_absolute_acceleration_m_s2"] for r in steady])
    return {"scenario":name,"layer_count":len(s.layers) if s else 0,"density_profile_kg_m3":";".join(f"{x.density_kg_m3:g}" for x in s.layers) if s else "RIGID","base_acceleration_rms_m_s2":base,"payload_acceleration_rms_m_s2":payload,"rms_transmissibility":payload/base if base else float("nan"),"evidence_type":"SYNTHETIC_ONLY"}

def default_scenarios(scale=1.0):
    one=(Layer("single",950*scale,.010,1e5,.25),)
    three=(Layer("outer",1100*scale,.003,2e5,.12),Layer("middle",900*scale,.006,1e5,.22),Layer("inner",650*scale,.012,5e4,.35))
    return [("rigid_reference",None),("single_layer",Scenario("single_layer",one)),("three_layer_hybrid",Scenario("three_layer_hybrid",three))]

def main():
    p=argparse.ArgumentParser(); p.add_argument("--frequency",type=float,default=8.0); p.add_argument("--amplitude",type=float,default=1.0); p.add_argument("--duration",type=float,default=5.0); p.add_argument("--sample-rate",type=float,default=5000.0); p.add_argument("--output",type=Path,default=Path("rubber_multilayer_summary.csv")); p.add_argument("--density-scales",default="0.75,1.0,1.25"); a=p.parse_args()
    summaries=[]
    for scale in map(float,a.density_scales.split(",")):
        for name,s in default_scenarios(scale):
            if s is None:
                rows=[{"base_acceleration_m_s2":a.amplitude*math.sin(2*math.pi*a.frequency*i/a.sample_rate),"payload_absolute_acceleration_m_s2":a.amplitude*math.sin(2*math.pi*a.frequency*i/a.sample_rate)} for i in range(int(a.duration*a.sample_rate)+1)]
                label=name
            else: rows=simulate(s,a.amplitude,a.frequency,a.duration,a.sample_rate); label=f"{name}_density_x{scale:g}"
            summaries.append(summarize(label,rows,s))
    with a.output.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(summaries[0])); w.writeheader(); w.writerows(summaries)
    for r in summaries: print(f"{r['scenario']}: transmissibility={r['rms_transmissibility']:.4f} [{r['evidence_type']}]")
    print(f"Wrote {len(summaries)} synthetic scenarios to {a.output}")
if __name__=="__main__": main()
