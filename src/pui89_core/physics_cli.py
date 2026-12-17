"""CLI for physics-inspired temporal synthetic sequences."""
import argparse,json
from .topic_generators import TOPIC_PRODUCTS
from .physics_simulator import simulate_physics_sequence

def main():
    p=argparse.ArgumentParser(description=__doc__); s=p.add_subparsers(dest="command",required=True)
    one=s.add_parser("generate"); one.add_argument("--topic",required=True,choices=sorted(TOPIC_PRODUCTS))
    allp=s.add_parser("generate-all")
    for q in (one,allp):
        q.add_argument("--count",type=int,default=30); q.add_argument("--seed",type=int,default=89)
        q.add_argument("--dt",type=float,default=.02); q.add_argument("--substeps",type=int,default=4)
        q.add_argument("--out",default="artifacts/physics_synthetic")
    a=p.parse_args(); topics=[a.topic] if a.command=="generate" else sorted(TOPIC_PRODUCTS)
    print(json.dumps([simulate_physics_sequence(t,a.count,a.seed,a.dt,a.substeps,a.out) for t in topics],indent=2))

if __name__=="__main__": main()
