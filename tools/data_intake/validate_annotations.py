#!/usr/bin/env python3
"""Validate synthetic/physical annotation records against canonical PUI89 topic schemas.

Structural validation only. No human annotation, manual correction or AI pseudo-labels
are permitted. This validator does not clear rights or approve training.
"""
from __future__ import annotations
import argparse, json, math, sys
from pathlib import Path

ALLOWED_GT_SOURCES = {"synthetic_geometry","simulator_state","physics","sensor_measurement","deterministic_rule","metadata"}
VALID_SPLITS = {"train","validation","test"}

def load_schema(path: Path) -> dict:
    schema=json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(schema,dict):
        raise ValueError("schema must be an object")
    canonical=schema.get("canonical_topics")
    if not isinstance(canonical,dict) or not canonical:
        raise ValueError("schema must contain canonical_topics C01-M02")
    tasks={}
    for topic_id,definition in canonical.items():
        if not isinstance(definition,dict):
            raise ValueError(f"{topic_id}: definition must be an object")
        labels=definition.get("labels")
        if not isinstance(labels,list) or not labels or not all(isinstance(x,str) and x for x in labels):
            raise ValueError(f"{topic_id}: non-empty labels required")
        if len(set(labels))!=len(labels):
            raise ValueError(f"{topic_id}: duplicate labels")
        tasks[topic_id]={**definition,"canonical_topic_id":topic_id,
                         "bbox_required":bool(definition.get("bbox_required",False))}
    if set(tasks)!={"C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02"}:
        raise ValueError("canonical topic registry must contain exactly C01-C02, S01-S02, H01-H02, N01-N02, V01-V02, M01-M02")
    schema["tasks"]=tasks
    return schema

def validate_record(record: object, schema: dict, line_number: int) -> list[dict]:
    if not isinstance(record,dict):
        return [{"line":line_number,"code":"RECORD_NOT_OBJECT"}]
    errors=[]
    topic=record.get("canonical_topic_id",record.get("task"))
    if topic not in schema["tasks"]:
        return [{"line":line_number,"code":"UNKNOWN_CANONICAL_TOPIC","value":topic}]
    definition=schema["tasks"][topic]
    for field in ("asset_id","label"):
        if not isinstance(record.get(field),str) or not record[field].strip():
            errors.append({"line":line_number,"code":"MISSING_OR_INVALID_FIELD","field":field})
    if record.get("task") not in (None,topic):
        errors.append({"line":line_number,"code":"TASK_TOPIC_ID_MISMATCH"})
    if record.get("canonical_topic_id") not in (None,topic):
        errors.append({"line":line_number,"code":"CANONICAL_TOPIC_ID_MISMATCH"})
    label=record.get("label")
    if isinstance(label,str) and label not in definition["labels"]:
        errors.append({"line":line_number,"code":"LABEL_NOT_IN_SCHEMA","value":label})
    if record.get("gt_source_type") not in ALLOWED_GT_SOURCES:
        errors.append({"line":line_number,"code":"INVALID_OR_MISSING_GT_SOURCE_TYPE"})
    for field in ("sample_id","product_id","source_asset_id","capture_group_id","ground_truth_version","split"):
        if not isinstance(record.get(field),str) or not record[field].strip():
            errors.append({"line":line_number,"code":"MISSING_PROVENANCE_FIELD","field":field})
    if record.get("split") not in VALID_SPLITS:
        errors.append({"line":line_number,"code":"INVALID_SPLIT"})
    if record.get("gt_source_type")=="synthetic_geometry" or record.get("gt_source_type")=="simulator_state":
        if not record.get("generation_config_hash") or not record.get("simulator_version"):
            errors.append({"line":line_number,"code":"SYNTHETIC_PROVENANCE_REQUIRED"})
    if label=="unknown" and not isinstance(record.get("unknown_reason"),str):
        errors.append({"line":line_number,"code":"UNKNOWN_REASON_REQUIRED"})
    if any(field in record for field in ("annotator_id","human_review","manual_correction","manual_label_correction","human_annotated")):
        errors.append({"line":line_number,"code":"PROHIBITED_HUMAN_ANNOTATION_FIELD"})
    if record.get("pseudo_label") is True or record.get("model_prediction_as_ground_truth") is True:
        errors.append({"line":line_number,"code":"PROHIBITED_PSEUDO_LABEL_OR_MODEL_GROUND_TRUTH"})
    bbox=record.get("bbox")
    if definition.get("bbox_required",False) and bbox is None:
        errors.append({"line":line_number,"code":"BBOX_REQUIRED"})
    if bbox is not None:
        if not isinstance(bbox,list) or len(bbox)!=4 or not all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) for v in bbox):
            errors.append({"line":line_number,"code":"BBOX_INVALID_FORMAT"})
        else:
            x1,y1,x2,y2=bbox
            if not (0<=x1<x2<=1 and 0<=y1<y2<=1):
                errors.append({"line":line_number,"code":"BBOX_OUT_OF_RANGE_OR_EMPTY"})
    return errors

def validate_jsonl(annotation_path: Path,schema: dict)->dict:
    errors=[]; total=0; seen=set()
    with annotation_path.open("r",encoding="utf-8") as stream:
        for line_number,raw in enumerate(stream,1):
            if not raw.strip(): continue
            total+=1
            try: record=json.loads(raw)
            except json.JSONDecodeError:
                errors.append({"line":line_number,"code":"INVALID_JSON"}); continue
            errors.extend(validate_record(record,schema,line_number))
            if isinstance(record,dict):
                asset=record.get("asset_id"); topic=record.get("canonical_topic_id",record.get("task"))
                if isinstance(asset,str) and isinstance(topic,str):
                    key=(asset,topic)
                    if key in seen: errors.append({"line":line_number,"code":"DUPLICATE_ASSET_TOPIC","asset_id":asset,"canonical_topic_id":topic})
                    seen.add(key)
    return {"schema_version":2,"records_checked":total,"error_count":len(errors),"errors":errors,
            "annotation_quality_approved":False,"training_approved":False,
            "notice":"Structural validation only. Human annotation, manual correction and AI pseudo-labels are prohibited; rights and training gates remain separate."}

def main()->int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--annotations",required=True,type=Path)
    parser.add_argument("--schema",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args()
    try:
        schema=load_schema(args.schema); report=validate_jsonl(args.annotations,schema)
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(json.dumps(report,indent=2),encoding="utf-8")
    except (OSError,json.JSONDecodeError,ValueError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 2
    print(json.dumps({"records_checked":report["records_checked"],"error_count":report["error_count"],
                      "annotation_quality_approved":False,"report":str(args.out)},indent=2))
    return 0 if report["error_count"]==0 else 1
if __name__=="__main__": raise SystemExit(main())
