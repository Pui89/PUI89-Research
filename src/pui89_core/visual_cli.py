"""CLI for PUI89 schematic visual datasets."""
from __future__ import annotations
import argparse,json
from .topic_generators import TOPIC_PRODUCTS
from .visual_scenes import generate_visual_dataset
def main():
 p=argparse.ArgumentParser(prog="pui89-visual-synthetic"); s=p.add_subparsers(dest="command",required=True)
 one=s.add_parser("generate"); one.add_argument("--topic",required=True); one.add_argument("--count",type=int,default=20); one.add_argument("--seed",type=int,default=89); one.add_argument("--out",default="artifacts/visual_synthetic")
 allp=s.add_parser("generate-all"); allp.add_argument("--count",type=int,default=20); allp.add_argument("--seed",type=int,default=89); allp.add_argument("--out",default="artifacts/visual_synthetic")
 a=p.parse_args()
 if a.command=="generate": results=[generate_visual_dataset(a.topic,a.count,a.seed,a.out)]
 else: results=[generate_visual_dataset(c,a.count,a.seed,a.out) for c in TOPIC_PRODUCTS]
 print(json.dumps({"topic_count":len(results),"results":results,"training_authorized":False},indent=2))
if __name__=="__main__": main()
