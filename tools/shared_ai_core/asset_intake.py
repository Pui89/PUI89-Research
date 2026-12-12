"""Offline asset intake and fail-closed D2-D6 evidence gate.

Files remain in a local quarantine directory outside the Git working tree.
This module hashes bytes but does not decide legal rights from a license label or URL.
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path

MEDIA_SUFFIXES={
 "image":{".jpg",".jpeg",".png",".tif",".tiff",".bmp",".webp"},
 "video":{".mp4",".mov",".mkv",".avi",".webm"},
 "sensor":{".bag",".mcap",".pcd",".ply",".las",".laz",".csv",".json",".bin"},
}
REQUIRED_EVIDENCE=("source_url","source_title","origin_country","controller","license_id",
 "rights_evidence_ref","privacy_evidence_ref","provenance_evidence_ref",
 "annotation_version","annotator_qa_ref","split","reviewer")
SPLITS={"TRAIN","VALIDATION","TEST","EXTERNAL_TEST"}

def sha256_file(path, chunk_size=1024*1024):
    """Hash actual local file bytes; returns lowercase SHA-256 and byte count."""
    p=Path(path)
    if not p.is_file() or p.is_symlink(): raise ValueError("asset must be a regular non-symlink file")
    digest=hashlib.sha256(); size=0
    with p.open("rb") as stream:
        while True:
            block=stream.read(chunk_size)
            if not block: break
            digest.update(block); size+=len(block)
    if size==0: raise ValueError("empty asset is not admissible")
    return digest.hexdigest(),size

def media_kind(path):
    suffix=Path(path).suffix.lower()
    for kind,suffixes in MEDIA_SUFFIXES.items():
        if suffix in suffixes: return kind
    return "unknown"

def inspect_asset(path, quarantine_root):
    """Create technical metadata only; does not imply permission to retain/train."""
    original=Path(path)
    if original.is_symlink(): raise ValueError("asset must not be a symbolic link")
    p=original.resolve(); root=Path(quarantine_root).resolve()
    if root not in p.parents: raise ValueError("asset must reside under the designated quarantine root")
    digest,size=sha256_file(p)
    return {"local_quarantine_path":str(p),"file_name":p.name,"media_kind":media_kind(p),
            "file_extension":p.suffix.lower(),"size_bytes":size,"sha256":digest,
            "technical_integrity":"HASHED","rights_status":"UNREVIEWED",
            "training_status":"BLOCKED"}

def validate_d2_d6(asset):
    """Require explicit PASS evidence for rights, privacy, provenance, annotation and split."""
    errors=[]
    for key in REQUIRED_EVIDENCE:
        if asset.get(key) in (None,""): errors.append("missing:"+key)
    for gate in ("d2_commercial_training_rights","d3_privacy_consent","d4_integrity_provenance",
                 "d5_annotation_ground_truth_qa","d6_leakage_resistant_split"):
        if asset.get(gate) is not True: errors.append("gate_not_pass:"+gate)
    if asset.get("split") not in SPLITS: errors.append("invalid_split")
    digest=str(asset.get("sha256",""))
    if len(digest)!=64 or any(c not in "0123456789abcdefABCDEF" for c in digest):
        errors.append("invalid_sha256")
    if asset.get("media_kind") not in {"image","video","sensor"}: errors.append("unsupported_media_kind")
    # Country of origin is retained for transparency. PUI89's exclusion applies to
    # technical dependencies/controllers, not media origin alone.
    dep_countries={str(x).strip().lower() for x in asset.get("technology_dependency_origin_countries",[])}
    controller_country=str(asset.get("technology_controller_country","")).strip().lower()
    if dep_countries & {"china","cn","prc"} or controller_country in {"china","cn","prc"}:
        errors.append("prohibited_china_origin_or_controlled_technology_dependency")
    if asset.get("technology_dependency_review") is not True:
        errors.append("technology_dependency_review_not_pass")
    return {"status":"PASS" if not errors else "BLOCKED","errors":errors,
            "training_eligible":not errors,
            "notice":"PASS means evidence fields are complete and explicitly attested; a human reviewer must verify the underlying documents."}

def verify_file_matches_manifest(asset, quarantine_root):
    """Re-hash the local bytes and compare with the declared manifest digest."""
    path=asset.get("local_quarantine_path")
    if not path: return {"status":"BLOCKED","error":"local_quarantine_path_missing"}
    root=Path(quarantine_root).resolve(); original=Path(path)
    if original.is_symlink(): return {"status":"BLOCKED","error":"asset_is_symlink"}
    p=original.resolve()
    if root not in p.parents: return {"status":"BLOCKED","error":"asset_outside_quarantine_root"}
    try:
        observed,size=sha256_file(p)
    except (OSError,ValueError) as exc:
        return {"status":"BLOCKED","error":str(exc)}
    expected=str(asset.get("sha256","")).lower()
    return {"status":"PASS" if observed==expected else "BLOCKED",
            "observed_sha256":observed,"expected_sha256":expected,"size_bytes":size,
            "hash_match":observed==expected}

def write_manifest(path, manifest):
    """Create a new manifest only; never overwrite an existing evidence record."""
    target=Path(path); target.parent.mkdir(parents=True,exist_ok=True)
    with target.open("x",encoding="utf-8") as stream:
        json.dump(manifest,stream,indent=2,ensure_ascii=False)
        stream.write("\n")
