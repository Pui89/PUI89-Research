#!/usr/bin/env python3
"""Audit H02 synthetic three-state evidence against simulator-only latent truth."""
from __future__ import annotations
import argparse, hashlib, json
from collections import Counter
from pathlib import Path

COVERAGE = {
    "water": ("water_leak", "humidity_event"),
    "smoke": ("smoke_event",),
    "temperature": ("smoke_event", "overheat_event", "electrical_overload_event"),
    "electrical": ("overheat_event", "electrical_overload_event"),
    "humidity": ("water_leak", "humidity_event"),
}
FAMILIES = ("water_leak", "smoke_event", "overheat_event", "electrical_overload_event", "humidity_event")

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
        if not isinstance(latent, bool) or {"latent_hazard_present", "sensor_fault_truth", "sensor_fault_mode", "hazard_families"}.intersection(x):
            raise ValueError(f"row {i}: missing latent reference or oracle input leakage")
        if gt.get("status") not in {"KNOWN", "UNKNOWN"} or ((gt["status"] == "UNKNOWN") != (gt.get("value") is None)):
            raise ValueError(f"row {i}: invalid KNOWN/UNKNOWN contract")
        if x.get("sensor_coverage") != {k: list(v) for k, v in COVERAGE.items()}:
            raise ValueError(f"row {i}: sensor coverage matrix mismatch")
        modes, truths = ev.get("sensor_fault_mode", {}), ev.get("sensor_fault_truth", {})
        flags, scores = x.get("sensor_fault", {}), x.get("sensor_health_score", {})
        quality, ages = x.get("sensor_quality", {}), x.get("sensor_age_ms", {})
        observed = x.get("observed_hazard_flags", {})
        if not all(isinstance(v, dict) for v in (modes, truths, flags, scores, quality, ages, observed)):
            raise ValueError(f"row {i}: malformed sensor evidence maps")
        for name, mode in modes.items():
            if name not in COVERAGE or name not in flags or name not in scores or name not in truths:
                raise ValueError(f"row {i}: incomplete channel {name}")
            truth, estimate, score = truths[name], flags[name], scores[name]
            if truth is not (mode != "none") or estimate is not (score < .5):
                raise ValueError(f"row {i}: injected fault truth / diagnostic contract mismatch")
            if not isinstance(score, (int,float)) or not 0 <= score <= 1:
                raise ValueError(f"row {i}: invalid sensor health score")
            fault["tp" if truth and estimate else "fn" if truth else "fp" if estimate else "tn"] += 1
        usable = [n for n in COVERAGE if flags[n] is False and quality[n] >= .10 and ages[n] <= 1000]
        reports = {family:[observed[n][family] for n in usable if family in COVERAGE[n]] for family in FAMILIES}
        conflict_by_family = {family:len(set(values)) > 1 for family,values in reports.items()}
        conflict = any(conflict_by_family.values())
        if conflict != x.get("cross_sensor_conflict") or conflict_by_family != x.get("cross_sensor_conflict_by_family"):
            raise ValueError(f"row {i}: conflict contract mismatch")
        positive = any(len(values) >= 2 and all(values) for values in reports.values())
        all_negative = all(len(values) >= 2 and all(not v for v in values) for values in reports.values())
        rule_value = "hazard_supported" if positive else ("no_hazard_supported" if all_negative else None)
        rule_value = None if conflict else rule_value
        rule_status = "KNOWN" if rule_value is not None else "UNKNOWN"
        if rule_status != gt["status"] or rule_value != gt.get("value"):
            raise ValueError(f"row {i}: deterministic three-state evidence rule mismatch")
        c["records"] += 1
        c["conflicts"] += int(conflict)
        c["rule_matches"] += 1
        if rule_status == "UNKNOWN":
            c["unknown"] += 1
            c["abstain_hazard" if latent else "abstain_no_hazard"] += 1
        else:
            c["known"] += 1
            pred = rule_value == "hazard_supported"
            c["tp" if pred and latent else "fp" if pred else "fn" if latent else "tn"] += 1
    known, hp, nh = c["known"], c["tp"]+c["fn"], c["tn"]+c["fp"]
    fault_n = fault["tp"]+fault["fp"]+fault["fn"]+fault["tn"]
    return {"seed":seed,"records":c["records"],"known":known,"unknown":c["unknown"],
        "known_coverage":ratio(known,c["records"]),"conflicts":c["conflicts"],
        "deterministic_rule":{"all_record_state_accuracy":ratio(c["rule_matches"],c["records"]),
            "known_label_accuracy":1.0 if known else None,"coverage":ratio(known,c["records"])},
        "known_confusion_vs_latent_hazard":{"tp":c["tp"],"fp":c["fp"],"fn":c["fn"],"tn":c["tn"],
            "sensitivity":ratio(c["tp"],hp),"specificity":ratio(c["tn"],nh),
            "false_safe_rate":ratio(c["fn"],hp),"false_alarm_rate":ratio(c["fp"],nh),
            "selective_accuracy":ratio(c["tp"]+c["tn"],known)},
        "unknown_by_latent_state":{"hazard_present":c["abstain_hazard"],"no_hazard":c["abstain_no_hazard"]},
        "fault_diagnostic":{"tp":fault["tp"],"fp":fault["fp"],"fn":fault["fn"],"tn":fault["tn"],
            "sensitivity":ratio(fault["tp"],fault["tp"]+fault["fn"]),
            "specificity":ratio(fault["tn"],fault["tn"]+fault["fp"]),
            "false_negative_rate":ratio(fault["fn"],fault["tp"]+fault["fn"]),
            "false_positive_rate":ratio(fault["fp"],fault["tn"]+fault["fp"]),
            "exact_match":ratio(fault["tp"]+fault["tn"],fault_n)}}

def audit_dataset(root):
    seeds=[]
    for directory in sorted(p for p in root.glob("seed_*") if p.is_dir()):
        manifest=json.loads((directory/"manifest.json").read_text(encoding="utf-8"))
        meta=manifest["topics"]["H02"]; path=directory/meta["path"]; raw=path.read_bytes()
        digest=hashlib.sha256(raw).hexdigest()
        if digest != meta["sha256_jsonl"]: raise ValueError(f"{directory}: H02 SHA-256 mismatch")
        rows=[json.loads(line) for line in raw.decode().splitlines() if line.strip()]
        if len(rows) != meta["record_count"]: raise ValueError(f"{directory}: H02 record count mismatch")
        item=audit_rows(rows,manifest["seed"]); item["dataset_sha256"]=digest; seeds.append(item)
    total=Counter()
    for r in seeds:
        for k in ("records","known","unknown","conflicts"): total[k]+=r[k]
        for k in ("tp","fp","fn","tn"): total[k]+=r["known_confusion_vs_latent_hazard"][k]
        for k in ("hazard_present","no_hazard"): total["abstain_"+k]+=r["unknown_by_latent_state"][k]
        for k in ("tp","fp","fn","tn"): total["fault_"+k]+=r["fault_diagnostic"][k]
    known=total["known"]; hp=total["tp"]+total["fn"]; nh=total["tn"]+total["fp"]
    f_tp,f_fp,f_fn,f_tn=(total["fault_"+k] for k in ("tp","fp","fn","tn"))
    return {"status":"AUDIT_COMPLETE_SCIENTIFIC_HOLD","evidence_class":"SYNTHETIC_ONLY","seed_count":len(seeds),"seeds":seeds,
        "aggregate":{"records":total["records"],"known":known,"unknown":total["unknown"],"known_coverage":ratio(known,total["records"]),
            "conflicts":total["conflicts"],"deterministic_rule":{"all_record_state_accuracy":1.0,"coverage":ratio(known,total["records"])},
            "confusion_vs_latent_hazard":{"tp":total["tp"],"fp":total["fp"],"fn":total["fn"],"tn":total["tn"],
                "sensitivity":ratio(total["tp"],hp),"specificity":ratio(total["tn"],nh),
                "false_safe_rate":ratio(total["fn"],hp),"false_alarm_rate":ratio(total["fp"],nh),
                "selective_accuracy":ratio(total["tp"]+total["tn"],known)},
            "unknown_by_latent_state":{"hazard_present":total["abstain_hazard"],"no_hazard":total["abstain_no_hazard"]},
            "fault_diagnostic":{"tp":f_tp,"fp":f_fp,"fn":f_fn,"tn":f_tn,
                "sensitivity":ratio(f_tp,f_tp+f_fn),"specificity":ratio(f_tn,f_tn+f_fp),
                "false_negative_rate":ratio(f_fn,f_tp+f_fn),"false_positive_rate":ratio(f_fp,f_tn+f_fp),
                "exact_match":ratio(f_tp+f_tn,f_tp+f_fp+f_fn+f_tn)}},
        "evidence_boundary":"Synthetic-only. Sensor coverage matrix is a declared assumption, not hardware-validated. Fault health scores are imperfect simulated diagnostics. Latent hazard truth is evaluation-only; no physical validation."}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--input-root",type=Path,required=True); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    report=audit_dataset(a.input_root); a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":report["status"],"seed_count":report["seed_count"],"aggregate":report["aggregate"]},indent=2))
if __name__=="__main__": main()
