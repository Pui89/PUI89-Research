#!/usr/bin/env python3
"""Per-file, per-subset, per-purpose PUI89 rights gate. One JSONL row per asset/subset/use."""
import argparse,json,re,sys
from pathlib import Path
from urllib.parse import urlsplit
USES={"access","download","quarantine","annotate","test","train","publish","redistribute"}
STATUSES={"FREE-ACCESS-ONLY","DOWNLOAD-READY","QUARANTINE","ANNOTATE-READY","TEST-ONLY","TRAIN-READY","HOLD","REJECT"}
PASS={"PASS","APPROVED","VERIFIED","TRUE"}
BLOCKED={"china","prc","people's republic of china","mainland china"}
def n(v): return str(v).strip().upper()
def url(v):
 try:
  p=urlsplit(str(v)); return p.scheme in {"http","https"} and bool(p.netloc)
 except ValueError: return False
def validate_record(r,line):
 e=[]
 if not isinstance(r,dict): return [f"line {line}: record must be object"]
 req=("asset_id","subset_id","use_type","status","source_url","rights_holder","license_name","rights_evidence_url","access_lawful","file_level_scope","media_origin_country","technology_dependency_origin","processing_country","commercial_use","ai_training_permission","evaluation_permission","derivative_permission","download_permission","reviewer","reviewed_at_utc")
 for k in req:
  if k not in r or r[k] is None or r[k]=="": e.append(f"line {line}: missing {k}")
 if e:return e
 use=str(r["use_type"]).lower(); st=n(r["status"])
 if use not in USES:e.append(f"line {line}: invalid use_type")
 if st not in STATUSES:e.append(f"line {line}: invalid status")
 if not url(r["source_url"]) or not url(r["rights_evidence_url"]):e.append(f"line {line}: source and rights evidence URLs must be HTTP(S)")
 if not re.fullmatch(r"[0-9a-fA-F]{64}",str(r["file_sha256"])):e.append(f"line {line}: invalid SHA-256")
 if n(r["provenance_review"]) not in PASS:e.append(f"line {line}: provenance review not passed")
 if n(r["privacy_review"]) not in PASS:e.append(f"line {line}: privacy review not passed")
 if any(x in str(r["technology_dependency_origin"]).lower() for x in BLOCKED):e.append(f"line {line}: China-origin technology dependency prohibited")
 if any(x in str(r["processing_country"]).lower() for x in BLOCKED):e.append(f"line {line}: China-based processing prohibited")
 # Media origin is provenance only; no country-origin exclusion applies to media.
 lic=str(r["license_name"]).upper()
 if use in {"annotate","test","train","publish","redistribute"} and any(x in lic for x in ("SA","SHAREALIKE","ND","NODERIVATIVES","CUSTOM")) and n(r.get("license_review","")) not in PASS and st not in {"HOLD","REJECT"}:
  e.append(f"line {line}: SA/ND/custom licence requires exact-use license_review PASS")
 if "NC" in lic and use in {"train","annotate","publish","redistribute"} and st!="REJECT":e.append(f"line {line}: non-commercial licence cannot clear PUI89 commercial use")
 if st=="FREE-ACCESS-ONLY":
  if use!="access" or r["access_lawful"] is not True:e.append(f"line {line}: FREE-ACCESS-ONLY is access-only, not reuse")
 elif st=="QUARANTINE":
  if use!="quarantine" or r["access_lawful"] is not True or r["download_permission"] is not True:e.append(f"line {line}: QUARANTINE requires lawful acquisition and download permission")
 elif st=="ANNOTATE-READY":
  if use!="annotate" or r["access_lawful"] is not True or r["derivative_permission"] is not True:e.append(f"line {line}: ANNOTATE-READY requires exact derivative/annotation permission")
 elif st=="TEST-ONLY":
  if use!="test" or r["evaluation_permission"] is not True or r["ai_training_permission"] is True:e.append(f"line {line}: TEST-ONLY requires evaluation permission and forbids training")
 elif st=="TRAIN-READY":
  if use!="train":e.append(f"line {line}: TRAIN-READY must be scoped to train use")
  for k in ("access_lawful","download_permission","commercial_use","ai_training_permission","derivative_permission"):
   if r[k] is not True:e.append(f"line {line}: TRAIN-READY requires {k}=true")
  for k in ("rights_review","provenance_review","privacy_review","technology_exclusion_review"):
   if n(r.get(k,"")) not in PASS:e.append(f"line {line}: TRAIN-READY requires {k}=PASS")
  if not str(r["reviewer"]).strip():e.append(f"line {line}: reviewer required")
 elif st in {"HOLD","REJECT"} and not str(r.get("blocker","")).strip():e.append(f"line {line}: HOLD/REJECT requires blocker")
 return e
def validate(path):
 errs=[]; count=0; seen=set()
 for line,raw in enumerate(path.read_text(encoding="utf-8").splitlines(),1):
  if not raw.strip() or raw.lstrip().startswith("#"):continue
  count+=1
  try:r=json.loads(raw)
  except json.JSONDecodeError as ex:errs.append(f"line {line}: invalid JSON: {ex}");continue
  errs.extend(validate_record(r,line))
  if isinstance(r,dict):
   key=(r.get("asset_id"),r.get("subset_id"),r.get("use_type"))
   if key in seen:errs.append(f"line {line}: duplicate asset/subset/use record {key}")
   seen.add(key)
 if not count:errs.append("manifest has no records")
 return {"records_checked":count,"error_count":len(errs),"errors":errs,"training_authorized":False,"notice":"Declared-evidence validation only; it never grants legal or training approval."}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--manifest",required=True,type=Path);p.add_argument("--out",type=Path);a=p.parse_args()
 if not a.manifest.is_file():print("BLOCKED: manifest not found",file=sys.stderr);return 2
 r=validate(a.manifest)
 if a.out:a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(r,indent=2),encoding="utf-8")
 print(json.dumps(r,indent=2));return 0 if r["error_count"]==0 else 1
if __name__=="__main__":raise SystemExit(main())
