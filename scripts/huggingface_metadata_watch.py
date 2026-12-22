#!/usr/bin/env python3
"""Read-only Hugging Face metadata discovery. Never downloads weights or trains."""
from __future__ import annotations
import argparse, json, time, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timezone
from pathlib import Path

QUERIES = {
 "vision":["self-supervised vision","image feature extraction","video understanding"],
 "time_series":["time series anomaly detection","time series forecasting","sensor fault detection"],
 "depth_geometry":["stereo depth","3d reconstruction","monocular depth"],
 "robotics":["robot perception","legged robot","robot vibration"],
}
BLOCKED = ("qwen","deepseek","thu-sail","time-rcd")

def get_json(url):
 req=urllib.request.Request(url,headers={"User-Agent":"PUI89-ModelMetadataAudit/1.0"})
 with urllib.request.urlopen(req,timeout=20) as response:
  return json.loads(response.read().decode("utf-8"))

def search_models(term,limit):
 params=urllib.parse.urlencode({"search":term,"sort":"lastModified","direction":"-1","limit":limit,"full":"false"})
 return get_json("https://huggingface.co/api/models?"+params)

def screen(item,group):
 repo=item.get("modelId") or item.get("id") or ""
 tags=item.get("tags") or []
 blocked=any(token in repo.lower() for token in BLOCKED)
 return {"repo_id":repo,"query_group":group,"publisher_namespace":repo.split("/",1)[0] if "/" in repo else "",
 "revision":item.get("sha") or "","last_modified":item.get("lastModified") or "",
 "pipeline_tag":item.get("pipeline_tag") or "",
 "license_tags":[x.split(":",1)[1] for x in tags if x.startswith("license:")],
 "gated":bool(item.get("gated",False)),"downloads_30d":item.get("downloads",0),"likes":item.get("likes",0),
 "name_filter":"EXCLUDE_NAME_MATCH" if blocked else "DISCOVERY_ONLY",
 "country_control":"NOT_VERIFIED","commercial_rights":"NOT_VERIFIED",
 "upstream_data_provenance":"NOT_VERIFIED","china_dependency_review":"NOT_VERIFIED",
 "weights_downloaded":False,"inference_run":False,"training_authorized":False}

def scan(queries=None,limit=30,pause=0.2):
 results={}
 for group,terms in (queries or QUERIES).items():
  seen=set(); rows=[]
  for term in terms:
   try:
    for item in search_models(term,limit):
     repo=item.get("modelId") or item.get("id")
     if repo and repo not in seen:
      seen.add(repo); rows.append(screen(item,group))
   except (urllib.error.URLError,TimeoutError,ValueError) as exc:
    rows.append({"query":term,"error":str(exc),"name_filter":"SCAN_ERROR"})
   time.sleep(pause)
  results[group]=rows
 return {"schema_version":"1.0","generated_at_utc":datetime.now(timezone.utc).isoformat(),
 "source":"Hugging Face public model metadata API","weights_downloaded":False,
 "inference_run":False,"training_authorized":False,"results":results}

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--out",default="reports/huggingface_daily_metadata_watch.json")
 p.add_argument("--limit",type=int,default=30); a=p.parse_args()
 report=scan(limit=max(1,min(a.limit,100)))
 out=Path(a.out); out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
 count=sum(map(len,report["results"].values()))
 print(f"DISCOVERY_ONLY: recorded {count} metadata rows at {out}")
 print("No weights/datasets downloaded; no inference or training performed.")
 return 0
if __name__=="__main__": raise SystemExit(main())
