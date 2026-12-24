#!/usr/bin/env python3
"""Free-metadata literature discovery for PUI89's canonical 12 Q1 topics.

Uses public Crossref and Europe PMC APIs. Online services are optional discovery sources, not permanent dependencies.
Metadata discovery only: no paywall bypass, restricted PDF download or reuse claim.
"""
from __future__ import annotations
import argparse, csv, json, time, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timezone
from pathlib import Path

TOPICS = {
"C01":"coconut fruit appearance classification visual variation illumination texture occlusion grading computer vision",
"C02":"occlusion aware 3D object localization geometric reconstruction multi view depth uncertainty fruit",
"S01":"robot conditioned quadruped terrain traversability contact support geometry uncertainty",
"S02":"terrain induced vibration source separation robot anomaly detection multibody dynamics sensor fault",
"H01":"privacy preserving identity free occupancy estimation anonymous ambient sensing",
"H02":"multimodal home hazard detection sensor fault missing modality contradictory evidence abstention",
"N01":"luggage handling event reconstruction inertial contact sensors impact exposure time series",
"N02":"thermal model residual cooling degradation fault detection energy aware control portable edge computing",
"V01":"vehicle road water hazard perception adverse weather road geometry water surface",
"V02":"asynchronous multimodal sensor fusion vehicle risk estimation sensor faults abstention uncertainty",
"M01":"rider view floodwater depth estimation two wheel mobility hazard road water geometry",
"M02":"two wheel vehicle stability anomaly detection physics guided sensor fault dynamics",
}
UA="PUI89-Q1-LiteratureDiscovery/1.0"

def get_json(url):
    req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept":"application/json"})
    with urllib.request.urlopen(req,timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))

def normalise(topic,source,item):
    doi=item.get("doi") or item.get("DOI") or ""
    doi=doi.replace("https://doi.org/","").strip().lower() if isinstance(doi,str) else ""
    title=item.get("title") or item.get("display_name") or ""
    if isinstance(title,list): title=title[0] if title else ""
    oa=item.get("open_access") or {}
    oa_url=oa.get("oa_url") or ""
    for loc in item.get("locations") or []:
        if not oa_url and loc.get("is_oa"):
            oa_url=loc.get("landing_page_url") or ""
    pmcid=item.get("pmcid") or ""
    if pmcid and not oa_url: oa_url="https://europepmc.org/articles/"+pmcid
    return {"topic_id":topic,"source":source,"title":str(title).strip(),
      "year":item.get("publication_year") or item.get("year") or "",
      "doi":doi,"authors":json.dumps(item.get("author") or item.get("authorships") or [],ensure_ascii=False),
      "venue":item.get("journalTitle") or item.get("container-title") or "",
      "abstract":item.get("abstract") or item.get("abstractText") or "",
      "landing_url":item.get("url") or item.get("id") or "",
      "oa_candidate_url":oa_url,"pmcid":pmcid,"license":item.get("license") or "",
      "rights_status":"REVIEW_REQUIRED"}

def crossref(topic,q,rows,n):
    p=urllib.parse.urlencode({"query.bibliographic":q,"rows":n,"select":"DOI,title,author,published,container-title,URL"})
    for x in get_json("https://api.crossref.org/works?"+p).get("message",{}).get("items",[]):
        x["year"]=((x.get("published") or {}).get("date-parts") or [[""]])[0][0]
        rows.append(normalise(topic,"Crossref",x))

def europepmc(topic,q,rows,n):
    p=urllib.parse.urlencode({"query":q,"format":"json","pageSize":n,"resultType":"core"})
    for x in get_json("https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+p).get("resultList",{}).get("result",[]):
        rows.append(normalise(topic,"EuropePMC",x))

def openalex(topic,q,rows,n):
    p={"search":q,"per-page":str(n),"select":"id,doi,title,publication_year,authorships,open_access,locations"}
    key=os.environ.get("OPENALEX_API_KEY","").strip()
    if key: p["api_key"]=key
    for x in get_json("https://api.openalex.org/works?"+urllib.parse.urlencode(p)).get("results",[]):
        rows.append(normalise(topic,"OpenAlex",x))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--topics",nargs="*",choices=TOPICS,default=list(TOPICS))
    ap.add_argument("--limit",type=int,default=25)
    ap.add_argument("--out",type=Path,default=Path("runs/literature_discovery"))
    a=ap.parse_args()
    if not 1<=a.limit<=100: ap.error("--limit must be 1..100")
    a.out.mkdir(parents=True,exist_ok=True)
    rows=[]; errors=[]
    for topic in a.topics:
        for source,fn in (("Crossref",crossref),("EuropePMC",europepmc)):
            try: fn(topic,TOPICS[topic],rows,a.limit)
            except (urllib.error.URLError,TimeoutError,ValueError,KeyError) as exc:
                errors.append({"topic_id":topic,"source":source,"error":str(exc)})
            time.sleep(.25)
    unique={}
    for row in rows:
        key=row["doi"] or row["source"]+"|"+row["title"].casefold()
        if key not in unique or (not unique[key]["abstract"] and row["abstract"]): unique[key]=row
    records=sorted(unique.values(),key=lambda x:(x["topic_id"],str(x["year"]),x["title"]))
    fields=list(records[0]) if records else ["topic_id","source","title","doi"]
    with (a.out/"literature_candidates.csv").open("w",newline="",encoding="utf-8-sig") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(records)
    with (a.out/"literature_candidates.jsonl").open("w",encoding="utf-8") as f:
        for row in records: f.write(json.dumps(row,ensure_ascii=False)+"\n")
    report={"created_utc":datetime.now(timezone.utc).isoformat(),"topics":a.topics,
      "unique_records":len(records),"source_errors":errors,
      "warning":"Metadata discovery only. Verify relevance, peer review, version, corrections/retractions, full text and exact licence. No paywall bypass or automatic reuse."}
    (a.out/"discovery_report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps(report,indent=2))
    return 0 if records else 2
if __name__=="__main__": raise SystemExit(main())
