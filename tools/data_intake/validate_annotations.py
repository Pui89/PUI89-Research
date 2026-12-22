#!/usr/bin/env python3
"""Validate deterministic synthetic ground-truth records; never human annotations."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

ACTIVE_TOPICS = ("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")
FORBIDDEN_FIELDS = {"annotator_id","reviewer_id","human_review_status","pseudo_label","model_prediction_as_ground_truth","manual_correction"}
REQUIRED = ("sample_id","topic_id","product_id","source_asset_sha256","generator_or_simulator_version","seed","capture_or_simulation_timestamp","coordinate_frame","units","ground_truth_source","ground_truth_rule_version","split")

def load_schema(path: Path) -> dict:
    schema = json.loads(path.read_text(encoding="utf-8"))
    if schema.get("status") != "ACTIVE_SYNTHETIC_GROUND_TRUTH_SCHEMA_DESIGN_ONLY":
        raise ValueError("schema is deprecated or not an active synthetic-GT schema")
    policy = schema.get("policy", {})
    if policy.get("human_annotation") is not False or policy.get("ai_pseudo_labels") is not False:
        raise ValueError("schema must prohibit human annotation and AI pseudo-labels")
    topics = schema.get("topics")
    if not isinstance(topics, list) or {x.get("topic_id") for x in topics} != set(ACTIVE_TOPICS):
        raise ValueError("schema must contain exactly canonical C01-M02 topics")
    return schema

def validate_record(record: object, schema: dict, line_number: int) -> list[dict]:
    errors=[]
    if not isinstance(record, dict):
        return [{"line":line_number,"code":"RECORD_NOT_OBJECT"}]
    forbidden = sorted(FORBIDDEN_FIELDS.intersection(record))
    for field in forbidden:
        errors.append({"line":line_number,"code":"FORBIDDEN_LABEL_PROVENANCE_FIELD","field":field})
    for field in REQUIRED:
        if field not in record or record[field] is None or (isinstance(record[field],str) and not record[field].strip()):
            errors.append({"line":line_number,"code":"MISSING_REQUIRED_FIELD","field":field})
    topic_id=record.get("topic_id")
    if topic_id not in ACTIVE_TOPICS:
        errors.append({"line":line_number,"code":"UNKNOWN_CANONICAL_TOPIC","value":topic_id})
    else:
        known={t["topic_id"] for t in schema["topics"]}
        if topic_id not in known:
            errors.append({"line":line_number,"code":"TOPIC_NOT_IN_SCHEMA","value":topic_id})
    if record.get("split") not in ("train","validation","test"):
        errors.append({"line":line_number,"code":"INVALID_SPLIT"})
    allowed=set(schema.get("policy",{}).get("allowed_ground_truth_sources",[]))
    if record.get("ground_truth_source") not in allowed:
        errors.append({"line":line_number,"code":"GROUND_TRUTH_SOURCE_NOT_ALLOWED"})
    if record.get("label") is None and record.get("unknown_reason") is None:
        errors.append({"line":line_number,"code":"LABEL_OR_UNKNOWN_REASON_REQUIRED"})
    if record.get("label") == "UNKNOWN" and not record.get("unknown_reason"):
        errors.append({"line":line_number,"code":"UNKNOWN_REASON_REQUIRED"})
    if record.get("ground_truth_source") == "deterministic_synthetic_scene_geometry" and not record.get("generator_or_simulator_version"):
        errors.append({"line":line_number,"code":"SYNTHETIC_GENERATOR_VERSION_REQUIRED"})
    return errors

def validate_jsonl(annotation_path: Path, schema: dict) -> dict:
    errors=[]; total=0; seen=set()
    with annotation_path.open("r",encoding="utf-8") as stream:
        for line_number, raw in enumerate(stream,1):
            if not raw.strip(): continue
            total+=1
            try: record=json.loads(raw)
            except json.JSONDecodeError:
                errors.append({"line":line_number,"code":"INVALID_JSON"}); continue
            errors.extend(validate_record(record,schema,line_number))
            if isinstance(record,dict):
                sample=record.get("sample_id")
                if sample in seen: errors.append({"line":line_number,"code":"DUPLICATE_SAMPLE_ID"})
                if sample: seen.add(sample)
    return {"records":total,"valid":not errors,"errors":errors}

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema",required=True,type=Path)
    parser.add_argument("--input",required=True,type=Path)
    args=parser.parse_args()
    result=validate_jsonl(args.input,load_schema(args.schema))
    print(json.dumps(result,indent=2))
    return 0 if result["valid"] else 1

if __name__=="__main__":
    raise SystemExit(main())
