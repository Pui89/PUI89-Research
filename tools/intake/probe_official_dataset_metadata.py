#!/usr/bin/env python3
"""Read-only metadata probe for PUI89's two admitted official dataset endpoints.
No archive bytes are downloaded. Python stdlib only. Mendeley may require OAuth;
set MENDELEY_ACCESS_TOKEN in the runtime environment; never commit credentials.
"""
from __future__ import annotations
import argparse,json,os
from urllib.error import HTTPError,URLError
from urllib.parse import urlencode
from urllib.request import Request,urlopen
MENDELEY_ID="px5p6zdk6k"; MENDELEY_VERSION=3; ZENODO_ID="7457983"
def get_json(url,token=None):
    h={"Accept":"application/json","User-Agent":"PUI89-Research/1.0 read-only metadata probe"}
    if token: h["Authorization"]="Bearer "+token
    with urlopen(Request(url,headers=h),timeout=25) as r:
        if r.geturl().split("/")[2].lower() not in {"api.data.mendeley.com","zenodo.org"}: raise ValueError("redirect left official allowlisted host")
        return json.loads(r.read().decode("utf-8"))
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--out",default="-"); a=p.parse_args()
    out={"probe":"READ_ONLY_METADATA_ONLY","archives_downloaded":0,"sources":{}}
    mu="https://api.data.mendeley.com/datasets/publics/"+MENDELEY_ID+"/files?"+urlencode({"version":MENDELEY_VERSION,"$limit":100})
    try: out["sources"]["SRC-001"]={"status":"METADATA_RETRIEVED","endpoint":mu,"response":get_json(mu,os.environ.get("MENDELEY_ACCESS_TOKEN"))}
    except (HTTPError,URLError,TimeoutError,ValueError,json.JSONDecodeError) as e: out["sources"]["SRC-001"]={"status":"BLOCKED_METADATA_PROBE","endpoint":mu,"reason":str(e),"next_step":"Check official API access/authentication; do not use mirrors or bypass controls."}
    zu="https://zenodo.org/api/records/"+ZENODO_ID
    try:
        d=get_json(zu); out["sources"]["SRC-002"]={"status":"METADATA_RETRIEVED","endpoint":zu,"record_id":d.get("id"),"version":d.get("metadata",{}).get("version"),"license":d.get("metadata",{}).get("license",{}).get("id"),"files":[{"key":f.get("key"),"size":f.get("size"),"checksum":f.get("checksum"),"self":f.get("links",{}).get("self")} for f in d.get("files",[])]}
    except (HTTPError,URLError,TimeoutError,ValueError,json.JSONDecodeError) as e: out["sources"]["SRC-002"]={"status":"BLOCKED_METADATA_PROBE","endpoint":zu,"reason":str(e)}
    s=json.dumps(out,indent=2,ensure_ascii=False)+"\n"
    if a.out=="-": print(s,end="")
    else:
        with open(a.out,"w",encoding="utf-8") as f:f.write(s)
    return 0 if all(v["status"]=="METADATA_RETRIEVED" for v in out["sources"].values()) else 3
if __name__=="__main__": raise SystemExit(main())
