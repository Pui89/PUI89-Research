#!/usr/bin/env python3
"""Audit H02 synthetic evidence decisions against simulator-only latent truth."""
from __future__ import annotations
import argparse, hashlib, json
from collections import Counter
from pathlib import Path

def ratio(n, d):
    return round(n / d, 8) if d else None

def audit_rows(rows, seed):
    c, fault = Counter(), Counter()
    for i, row in enumerate(rows):
        x, gt = row.get("inputs"), row.get("ground_truth")
        if row.get("topic_code") != "H02" or row.get("data_class") != "SYNTHETIC" or not isinstance(x, dict) or not isinstance(gt, dict):
            raise ValueError(f"row {i}: invalid H02 synthetic record")
        ev = gt.get("evaluation_reference", {})
        latent = ev.get("latent_hazard_present")
        if not isinstance(latent, bool) or {"latent_hazard_present", "simulator_hazard_state"}.intersection(x):
            raise ValueError(f"row {i}: missing latent reference or oracle input leakage")
        if gt.get("status") not in {"KNOWN", "UNKNOWN"} or ((gt["status"] == "UNKNOWN") != (gt.get("value") is None)):
            raise ValueError(f"row {i}: invalid KNOWN/UNKNOWN contract")
        c["records"] += 1
        if gt["status"] == "UNKNOWN":
            c["unknown"] += 1
            c["abstain_hazard" if latent else "abstain_no_hazard"] += 1
        else:
            c["known"] += 1
            value = gt.get("value")
            if value not in {"hazard_supported", "no_hazard_supported"}:
                raise ValueError(f"row {i}: invalid evidence value")
            pred = value == "hazard_supported"
            c["tp" if pred and latent else "fp" if pred else "fn" if latent else "tn"] += 1
        modes, flags = ev.get("sensor_fault_mode"), x.get("sensor_fault")
        quality, ages, observed = x.get("sensor_quality"), x.get("sensor_age_ms"), x.get("observed_hazard_flags")
        if not all(isinstance(v, dict) for v in (modes, flags, quality, ages, observed)):
            raise ValueError(f"row {i}: malformed channel maps")
        for name, mode in modes.items():
            if name not in flags or name not in quality or name not in ages or name not in observed:
                raise ValueError(f"row {i}: incomplete channel {name}")
            injected = mode != "none" or quality[name] < .10
            fault["checked"] += 1
            fault["match" if flags[name] is injected else "mismatch"] += 1
        usable = [n for n in flags if flags[n] is False and isinstance(ages.get(n), (int,float)) and ages[n] <= 1000]
        if len({observed[n] for n in usable}) > 1:
            c["conflict"] += 1
            if gt["status"] != "UNKNOWN":
                raise ValueError(f"row {i}: conflict must abstain")
    hp, nh = c["tp"] + c["fn"], c["tn"] + c["fp"]
    return {"seed": seed, "records": c["records"], "known": c["known"], "unknown": c["unknown"],
        "known_coverage": ratio(c["known"], c["records"]), "conflicts": c["conflict"],
        "confusion_vs_latent_hazard": {"tp":c["tp"],"fp":c["fp"],"fn":c["fn"],"tn":c["tn"],
            "sensitivity":ratio(c["tp"],hp),"specificity":ratio(c["tn"],nh),
            "false_safe_rate":ratio(c["fn"],hp),"false_alarm_rate":ratio(c["fp"],nh),
            "selective_accuracy":ratio(c["tp"]+c["tn"],c["known"])},
        "unknown_by_latent_state":{"hazard_present":c["abstain_hazard"],"no_hazard":c["abstain_no_hazard"]},
        "fault_flags":{"checked":fault["checked"],"matches":fault["match"],"mismatches":fault["mismatch"],
            "exact_match_to_injected_truth":ratio(fault["match"],fault["checked"])}}

def audit_dataset(root):
    seeds=[]
    for directory in sorted(p for p in root.glob("seed_*") if p.is_dir()):
        manifest=json.loads((directory/"manifest.json").read_text(encoding="utf-8"))
        meta=manifest["topics"]["H02"]; path=directory/meta["path"]; raw=path.read_bytes()
        digest=hashlib.sha256(raw).hexdigest()
        if digest != meta["sha256_jsonl"]: raise ValueError(f"{directory}: H02 hash mismatch")
        rows=[json.loads(line) for line in raw.decode().splitlines() if line.strip()]
        if len(rows) != meta["record_count"]: raise ValueError(f"{directory}: H02 count mismatch")
        result=audit_rows(rows, manifest["seed"]); result["dataset_sha256"]=digest; seeds.append(result)
    total=Counter()
    for r in seeds:
        for k in ("records","known","unknown","conflicts"): total[k]+=r[k]
        for k in ("tp","fp","fn","tn"): total[k]+=r["confusion_vs_latent_hazard"][k]
        for k in ("hazard_present","no_hazard"): total["abstain_"+k]+=r["unknown_by_latent_state"][k]
        for k in ("checked","matches","mismatches"): total["fault_"+k]+=r["fault_flags"][k]
    hp,nh=total["tp"]+total["fn"],total["tn"]+total["fp"]
    return {"status":"AUDIT_COMPLETE_SCIENTIFIC_HOLD","evidence_class":"SYNTHETIC_ONLY","seed_count":len(seeds),"seeds":seeds,
        "aggregate":{"records":total["records"],"known":total["known"],"unknown":total["unknown"],
            "known_coverage":ratio(total["known"],total["records"]),"conflicts":total["conflicts"],
            "confusion_vs_latent_hazard":{"tp":total["tp"],"fp":total["fp"],"fn":total["fn"],"tn":total["tn"],
                "sensitivity":ratio(total["tp"],hp),"specificity":ratio(total["tn"],nh),
                "false_safe_rate":ratio(total["fn"],hp),"false_alarm_rate":ratio(total["fp"],nh),
                "selective_accuracy":ratio(total["tp"]+total["tn"],total["known"])},
            "unknown_by_latent_state":{"hazard_present":total["abstain_hazard"],"no_hazard":total["abstain_no_hazard"]},
            "fault_flags":{"checked":total["fault_checked"],"matches":total["fault_matches"],"mismatches":total["fault_mismatches"],
                "exact_match_to_injected_truth":ratio(total["fault_matches"],total["fault_checked"])}},
        "evidence_boundary":"Synthetic simulator-only evaluation. Current sensor_fault inputs are oracle-perfect with respect to injected fault truth; perfect synthetic agreement is not physical or real-world evidence."}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--input-root",type=Path,required=True); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    report=audit_dataset(a.input_root); a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2)+"\\n",encoding="utf-8")
    print(json.dumps({"status":report["status"],"seed_count":report["seed_count"],"aggregate":report["aggregate"]},indent=2))
if __name__=="__main__": main()
