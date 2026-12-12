#!/usr/bin/env python3
"""Validate complete one-row-per-topic PUI89 P01-P12 capture specification."""
from __future__ import annotations
import argparse,csv
from pathlib import Path
EXPECTED={
"P01":"Coconut Harvest AI","P02":"Coconut Harvest AI","P03":"AI HOME","P04":"AI HOME",
"P05":"PUI89 Sentinel","P06":"PUI89 Sentinel","P07":"AI NOMAD","P08":"AI NOMAD",
"P09":"PUI89 AI Global SUV","P10":"PUI89 AI Global SUV",
"P11":"PUI89 AI Step-Through Scooter","P12":"PUI89 AI Step-Through Scooter"}
REQUIRED={"topic_id","product","pilot_capture_unit","required_modalities","ground_truth_required","diversity_axes","split_group","primary_metrics","pilot_target","status","blockers"}
def validate(path:Path):
 errors=[]
 try:
  with path.open(encoding="utf-8-sig",newline="") as f:
   rd=csv.DictReader(f);missing=REQUIRED-set(rd.fieldnames or [])
   if missing:return ["missing columns: "+", ".join(sorted(missing))]
   rows=list(rd)
 except (OSError,UnicodeError,csv.Error) as e:return [f"cannot read matrix: {e}"]
 seen=set()
 for n,r in enumerate(rows,start=2):
  t=(r.get("topic_id") or "").strip()
  if t not in EXPECTED:errors.append(f"row {n}: unknown topic {t!r}")
  elif t in seen:errors.append(f"row {n}: duplicate topic {t}")
  else:
   seen.add(t)
   if r.get("product")!=EXPECTED[t]:errors.append(f"row {n} [{t}]: product mismatch")
  for f in REQUIRED:
   if not (r.get(f) or "").strip():errors.append(f"row {n} [{t}]: blank {f}")
  if (r.get("status") or "").strip()!="NOT_COLLECTED":errors.append(f"row {n} [{t}]: status must remain NOT_COLLECTED until real assets are verified")
 for t in sorted(set(EXPECTED)-seen):errors.append(f"missing topic {t}")
 return errors
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("matrix",type=Path);a=p.parse_args();e=validate(a.matrix)
 if e:
  for x in e:print("ERROR:",x)
  return 2
 print("PASS: P01-P12 coverage specification complete; no collection or training implied")
 return 0
if __name__=="__main__":raise SystemExit(main())
