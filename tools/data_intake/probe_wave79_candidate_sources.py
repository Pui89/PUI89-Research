#!/usr/bin/env python3
"""Probe all Wave 78/79 official candidate endpoints; metadata only, never downloads."""
from __future__ import annotations
import argparse, json, socket, ssl, time, urllib.error, urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "docs/intake/PUI89_WAVE79_CANDIDATE_INTAKE_REGISTRY_2026-12-13.json"
UA = "PUI89-Wave79-Official-Metadata-Intake/1.0"

def probe(candidate, attempts, delay, timeout):
    url = candidate["metadata_url"]
    host = urlparse(url).hostname
    out = {"candidate_id":candidate["id"], "name":candidate["name"],
           "source":candidate["source"], "metadata_url":url,
           "acquisition_permission":candidate["acquisition_permission"],
           "download_policy":candidate["download_policy"], "attempts":[]}
    for n in range(1, attempts+1):
        item = {"attempt":n, "utc":datetime.now(timezone.utc).isoformat()}
        try:
            ips = sorted({x[4][0] for x in socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)})
            item["dns"] = {"status":"PASS", "addresses":ips}
            req = urllib.request.Request(url, headers={"User-Agent":UA,"Accept":"application/json,text/html"})
            with urllib.request.urlopen(req,timeout=timeout,context=ssl.create_default_context()) as res:
                sample = res.read(8192)
                item["http"] = {"status":"PASS","code":res.status,
                                "content_type":res.headers.get("Content-Type"),
                                "sample_bytes":len(sample)}
                if candidate["source"] == "Zenodo":
                    try:
                        data=json.loads(sample.decode("utf-8"))
                        md=data.get("metadata",{})
                        item["observed_license"]=(md.get("license") or {}).get("id")
                        item["observed_title"]=md.get("title")
                    except Exception: pass
                elif candidate["source"] == "Mendeley Data":
                    try:
                        data=json.loads(sample.decode("utf-8"))
                        lic=data.get("data_licence") or {}
                        item["observed_license"]=lic.get("short_name") or lic.get("name")
                        item["observed_title"]=data.get("name")
                    except Exception: pass
                item["status"]="PASS"
        except socket.gaierror as e:
            item["dns"]={"status":"BLOCKED","error":str(e)}
            item["status"]="BLOCKED_DNS"
        except urllib.error.HTTPError as e:
            item["status"]="HTTP_ERROR"; item["http_code"]=e.code; item["error"]=str(e)
        except (urllib.error.URLError,TimeoutError,ssl.SSLError,OSError) as e:
            item["status"]="NETWORK_ERROR"; item["error"]=str(e)
        out["attempts"].append(item)
        if item["status"]=="PASS": break
        if n<attempts: time.sleep(delay)
    out["final_status"]=out["attempts"][-1]["status"]
    out["download_started"]=False
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--attempts",type=int,default=2)
    p.add_argument("--delay-seconds",type=float,default=3)
    p.add_argument("--timeout-seconds",type=float,default=15)
    p.add_argument("--output",type=Path,default=None)
    a=p.parse_args()
    if not 1<=a.attempts<=5: p.error("--attempts must be 1..5")
    registry=json.loads(REGISTRY.read_text(encoding="utf-8"))
    report={"created_utc":datetime.now(timezone.utc).isoformat(),
            "mode":"OFFICIAL_METADATA_ONLY","downloads_started":False,
            "candidate_count":len(registry["candidates"]),
            "results":[probe(c,a.attempts,a.delay_seconds,a.timeout_seconds) for c in registry["candidates"]]}
    rendered=json.dumps(report,indent=2,ensure_ascii=False)
    if a.output:
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(rendered+"\\n",encoding="utf-8")
    print(rendered)
    return 0 if all(x["final_status"]=="PASS" for x in report["results"]) else 2

if __name__=="__main__": raise SystemExit(main())
