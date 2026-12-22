"""CLI for temporal synthetic sequence export."""
from __future__ import annotations
import argparse, json
from .topic_generators import TOPIC_PRODUCTS
from .temporal_sequences import generate_temporal_dataset

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    one=sub.add_parser("generate"); one.add_argument("--topic",required=True,choices=sorted(TOPIC_PRODUCTS))
    all_topics=sub.add_parser("generate-all")
    for item in (one,all_topics):
        item.add_argument("--count",type=int,default=30); item.add_argument("--seed",type=int,default=89)
        item.add_argument("--out",default="artifacts/temporal_synthetic")
        item.add_argument("--frame-period",type=float,default=0.1)
        item.add_argument("--sync-tolerance",type=float,default=0.025)
    args=parser.parse_args()
    topics=[args.topic] if args.command=="generate" else sorted(TOPIC_PRODUCTS)
    result=[generate_temporal_dataset(c,args.count,args.seed,args.out,args.frame_period,args.sync_tolerance) for c in topics]
    print(json.dumps(result,indent=2))

if __name__=="__main__": main()
