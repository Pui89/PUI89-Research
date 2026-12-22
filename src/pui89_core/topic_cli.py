"""CLI for topic-specific PUI89 synthetic datasets."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from .topic_generators import TOPIC_PRODUCTS,build_manifest,canonical_jsonl,generate_topic_records,validate_topic_records
def _write(code,count,seed,out):
 rows=generate_topic_records(code,count,seed); out.mkdir(parents=True,exist_ok=True)
 data=out/f"{code}_seed{seed}.jsonl"; meta=out/f"{code}_seed{seed}_manifest.json"
 data.write_bytes(canonical_jsonl(rows)); meta.write_text(json.dumps(build_manifest(rows),indent=2)+"\n",encoding="utf-8")
 return {"topic":code,"records":len(rows),"dataset":str(data),"manifest":str(meta),"validation":validate_topic_records(rows)["status"],"training_authorized":False}
def main():
 p=argparse.ArgumentParser(prog="pui89-topic-synthetic"); s=p.add_subparsers(dest="command",required=True)
 one=s.add_parser("generate"); one.add_argument("--topic",required=True); one.add_argument("--count",type=int,default=100); one.add_argument("--seed",type=int,default=89); one.add_argument("--out",default="artifacts/topic_synthetic")
 allg=s.add_parser("generate-all"); allg.add_argument("--count",type=int,default=100); allg.add_argument("--seed",type=int,default=89); allg.add_argument("--out",default="artifacts/topic_synthetic")
 val=s.add_parser("validate"); val.add_argument("--input",required=True)
 va=s.add_parser("validate-all"); va.add_argument("--input",required=True); va.add_argument("--seed",type=int,default=89)
 a=p.parse_args()
 if a.command=="generate": result=_write(a.topic.upper(),a.count,a.seed,Path(a.out))
 elif a.command=="generate-all":
  reports=[_write(c,a.count,a.seed,Path(a.out)) for c in TOPIC_PRODUCTS]; result={"topic_count":len(reports),"reports":reports,"training_authorized":False}
 elif a.command=="validate":
  rows=[json.loads(x) for x in Path(a.input).read_text(encoding="utf-8").splitlines() if x.strip()]; result=validate_topic_records(rows)
 else:
  root=Path(a.input); reports=[]
  for c in TOPIC_PRODUCTS:
   f=root/f"{c}_seed{a.seed}.jsonl"
   if not f.is_file(): reports.append({"topic":c,"status":"BLOCKED","error":"dataset_missing"}); continue
   rows=[json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()]; reports.append({"topic":c,**validate_topic_records(rows)})
  result={"topic_count":len(reports),"reports":reports,"status":"PASS" if all(x.get("status")=="PASS" for x in reports) else "FAIL","training_authorized":False}
 print(json.dumps(result,indent=2))
 if result.get("status")=="FAIL": raise SystemExit(1)
if __name__=="__main__": main()
