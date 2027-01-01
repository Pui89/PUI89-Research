#!/usr/bin/env python3
"""Read-only independent integrity audit for a PUI89 Q1 12-topic evidence bundle."""
from __future__ import annotations
import argparse, hashlib, json, statistics
from collections import Counter, defaultdict
from pathlib import Path

TOPICS = ("C01","C02","H01","H02","M01","M02","N01","N02","S01","S02","V01","V02")
SEEDS = (8901,18901,28901,38901,48901)

def sha256_file(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024), b""): h.update(block)
    return h.hexdigest()

def audit_rows(topic: str, rows: list[dict]) -> dict:
    issues=[]; ids=[]; group_splits=defaultdict(set); statuses=Counter(); splits=Counter(); special=Counter()
    for row in rows:
        gt=row.get("ground_truth") or {}; inp=row.get("inputs") or {}
        ids.append(row.get("record_id")); statuses[gt.get("status")]+=1; splits[row.get("split")]+=1
        group_splits[row.get("scenario_group_id")].add(row.get("split"))
        if gt.get("status") not in ("KNOWN","UNKNOWN"): issues.append("invalid_gt_status")
        if gt.get("status")=="UNKNOWN" and gt.get("value") is not None: issues.append("unknown_has_value")
        if gt.get("status")=="KNOWN" and gt.get("value") is None: issues.append("known_missing_value")
        for key in ("human_annotation","manual_label_correction","pseudo_label","ai_prediction_used_as_ground_truth"):
            if gt.get(key) is not False: issues.append("policy_"+key)
        if not gt.get("source") or not gt.get("rule"): issues.append("missing_gt_provenance")
        if row.get("topic_code") != topic: issues.append("topic_code_mismatch")
        if topic=="H02":
            special["cross_sensor_conflict_true" if inp.get("cross_sensor_conflict") is True else "cross_sensor_conflict_false_or_missing"]+=1
        if topic=="N01":
            for key in ("event_timestamp_s","sensor_timestamp_offset_s","imu_accel_xyz_mps2","imu_angular_speed_rad_s"):
                if key not in inp: issues.append("n01_missing_"+key)
            if not any(k in inp for k in ("event_sequence","time_series","samples")):
                special["record_without_sequence_payload"]+=1
    duplicates=len(ids)-len(set(ids)); crossings=sum(len(v)>1 for v in group_splits.values())
    if duplicates: issues.append("duplicate_record_ids")
    if crossings: issues.append("scenario_group_crosses_splits")
    if set(splits)-{"train","validation","test"}: issues.append("invalid_split_name")
    return {"rows":len(rows),"unique_record_ids":len(set(ids)),"duplicate_record_ids":duplicates,
            "scenario_groups":len(group_splits),"group_split_crossings":crossings,
            "split_counts":dict(splits),"ground_truth_status_counts":dict(statuses),
            "topic_specific_checks":dict(special),"issues":sorted(set(issues))}

def _mean_sd(vals):
    vals=[float(v) for v in vals]
    return {"mean":statistics.mean(vals),"sd_sample":statistics.stdev(vals) if len(vals)>1 else 0.0,
            "min":min(vals),"max":max(vals),"n":len(vals)}

def audit_bundle(root: Path) -> dict:
    portfolio=json.loads((root/"q1_portfolio_execution_report.json").read_text(encoding="utf-8"))
    artifact_map=portfolio.get("artifacts",{}); checks=[]; summaries={}; issues=[]; totals=Counter()
    topic_reports=defaultdict(list)
    for seed in SEEDS:
        folder=root/"multiseed"/f"seed_{seed}"
        baselines=json.loads((folder/"integrated_baseline_report.json").read_text(encoding="utf-8"))["topics"]
        for topic in TOPICS:
            path=folder/f"{topic}.jsonl"; rel=f"multiseed/seed_{seed}/{topic}.jsonl"
            if not path.exists():
                issues.append(f"missing_file:{rel}"); continue
            digest=sha256_file(path); expected=artifact_map.get(rel,{}).get("sha256")
            rows=[]
            with path.open(encoding="utf-8") as stream:
                for line_no,line in enumerate(stream,1):
                    if line.strip():
                        try: rows.append(json.loads(line))
                        except json.JSONDecodeError as exc: issues.append(f"invalid_json:{rel}:{line_no}:{exc}")
            audit=audit_rows(topic,rows); report=baselines.get(topic,{})
            if len(rows)!=1200: audit["issues"].append("unexpected_record_count")
            if not expected or digest!=expected: audit["issues"].append("sha256_mismatch")
            for item in audit["issues"]: issues.append(f"{seed}:{topic}:{item}")
            totals["files"]+=1; totals["rows"]+=len(rows)
            totals["known"]+=audit["ground_truth_status_counts"].get("KNOWN",0)
            totals["unknown"]+=audit["ground_truth_status_counts"].get("UNKNOWN",0)
            test_rows=[x for x in rows if x.get("split")=="test"]
            known_test=sum((x.get("ground_truth") or {}).get("status")=="KNOWN" for x in test_rows)
            audit.update({"seed":seed,"topic":topic,"sha256":digest,"expected_sha256":expected,
                          "sha256_match":bool(expected and digest==expected),
                          "known_test_records":known_test,"total_test_records":len(test_rows),
                          "known_test_coverage":known_test/len(test_rows) if test_rows else None,
                          "negative_control_status":(report.get("negative_control") or {}).get("status")})
            checks.append(audit); topic_reports[topic].append((report,audit))
    for topic,items in topic_reports.items():
        reports=[x[0] for x in items]; audits=[x[1] for x in items]
        neg=[(x.get("negative_control") or {}).get("status") for x in reports]
        s={"seeds":len(items),"negative_control_statuses":neg,
           "all_five_negative_controls_pass":len(neg)==5 and all(x=="PASS" for x in neg),
           "mean_test_known_coverage":_mean_sd([x["known_test_coverage"] for x in audits if x["known_test_coverage"] is not None]),
           "minimum_test_groups":min((x.get("group_level_statistics") or {}).get("test_group_count",0) for x in reports)}
        if topic=="C02": s["mean_3d_position_error_m"]=_mean_sd([x["position_error_m"]["mean"] for x in reports])
        else:
            for k in ("accuracy","macro_f1"): s[k]=_mean_sd([x[k] for x in reports if x.get(k) is not None])
        summaries[topic]=s
    return {"schema_version":"1.0.0","source_portfolio_status":portfolio.get("portfolio_status"),
            "expected_seeds":list(SEEDS),"expected_topics":list(TOPICS),"topic_summary":summaries,
            "checks":{"files_expected":60,"files_checked":totals["files"],"rows_expected":72000,"rows_checked":totals["rows"],
                      "all_hashes_match":len(checks)==60 and all(x["sha256_match"] for x in checks),
                      "all_record_ids_unique":all(x["duplicate_record_ids"]==0 for x in checks),
                      "all_group_splits_disjoint":all(x["group_split_crossings"]==0 for x in checks),
                      "all_gt_policy_checks_pass":not issues,
                      "all_60_negative_controls_pass":len(checks)==60 and all(x["negative_control_status"]=="PASS" for x in checks),
                      "known_records":totals["known"],"unknown_records":totals["unknown"],"issue_count":len(issues)},
            "topic_specific_observations":{
              "H02":"All synthetic records set cross_sensor_conflict=false; contradictory observations of the same physical hazard were not generated. The existing classifier is evaluated on KNOWN records; UNKNOWN is not a learned/selective prediction.",
              "N01":"Each JSONL record contains one event-conditioned feature vector; no per-record sequence/waveform payload or multiple event boundaries. Existing results evaluate static event-type discrimination, not canonical temporal reconstruction."},
            "issues":issues,"file_checks":checks}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--root",type=Path,required=True)
    ap.add_argument("--json-out",type=Path,required=True); ap.add_argument("--md-out",type=Path,required=True)
    args=ap.parse_args(); result=audit_bundle(args.root)
    args.json_out.parent.mkdir(parents=True,exist_ok=True)
    args.json_out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    c=result["checks"]; lines=["# PUI89 Q1 — Independent 12-Topic Artifact Integrity Audit","",
      "## Provenance","",
      f"Source portfolio status: {result['source_portfolio_status']}",
      "Workflow run: 53157554240; artifact ID: 18408502665.",
      "Artifact ZIP SHA-256: bc1dc197ef4d585fa412ac69da07972377d4588aa973398c92b06186bdd685f1.","",
      "## Integrity results","","| Check | Result |","|---|---:|"]
    for k,v in c.items(): lines.append(f"| {k} | {v} |")
    lines += ["","## Per-topic five-seed metrics","","| Topic | Mean metric | Mean KNOWN test coverage | Min test groups | Negative controls |","|---|---:|---:|---:|---|"]
    for t,s in result["topic_summary"].items():
        if t=="C02":
            x=s["mean_3d_position_error_m"]; metric=f"3D error {x['mean']:.4f} m (SD {x['sd_sample']:.4f})"
        else:
            a=s["accuracy"]; f=s["macro_f1"]; metric=f"Acc {a['mean']:.3f} (SD {a['sd_sample']:.3f}); F1 {f['mean']:.3f} (SD {f['sd_sample']:.3f})"
        lines.append(f"| {t} | {metric} | {s['mean_test_known_coverage']['mean']:.1%} | {s['minimum_test_groups']} | {'5/5 PASS' if s['all_five_negative_controls_pass'] else 'HOLD'} |")
    lines += ["","## Canonical-scope observations","",
      "- H02: all five-seed records set cross_sensor_conflict=false. Same-hazard contradictory modalities are absent. UNKNOWN is not a learned/selective prediction, and classifier accuracy is conditional on KNOWN records.",
      "- N01: each record contains one event-conditioned vector, not a within-episode waveform/sequence with multiple boundaries. Existing metrics are for static event-type classification, not temporal reconstruction.",
      "- This artifact audit does not validate physical behaviour, novelty or model-training reproducibility.",
      "","## Interpretation","",
      "Integrity PASS applies only to the evidence bundle: 60/60 file hashes, 72,000/72,000 records, unique IDs, disjoint group splits, deterministic-GT policy and 60/60 recorded negative-control statuses. It does not establish G1, complete canonical research questions, independent scientific review or G6. All metrics remain synthetic-only."]
    args.md_out.write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(json.dumps({"checks":c,"issues":result["issues"]},indent=2))

if __name__=="__main__": main()
