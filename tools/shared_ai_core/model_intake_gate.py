"""Fail-closed model-package intake screening; metadata only, no downloads."""
import re
from urllib.parse import urlparse

ALLOWED_LICENSES={"MIT","Apache-2.0","BSD-2-Clause","BSD-3-Clause","CC0-1.0","ISC"}
CHINA={"CN","CHINA","PEOPLES REPUBLIC OF CHINA","PEOPLE'S REPUBLIC OF CHINA","PRC"}

def _country(value):
    return str(value or "").strip().upper().replace(".","")

def screen_model_candidate(candidate):
    if not isinstance(candidate,dict):
        return {"status":"HOLD","reasons":["candidate_metadata_missing"],"downloaded":False,"training_authorized":False}
    required=("model_id","revision","source_url","weights_license_id","code_license_id",
              "commercial_use","rights_evidence_ref","source_country","control_country","processing_country",
              "weights_sha256","code_sha256","provenance_evidence_ref")
    reasons=[]; rejects=[]
    for key in required:
        if candidate.get(key) in (None,"",False): reasons.append("missing:"+key)
    url=candidate.get("source_url","")
    parsed=urlparse(url) if url else None
    if parsed and (parsed.scheme!="https" or not parsed.netloc):
        reasons.append("source_url_must_be_https")
    for key in ("weights_license_id","code_license_id"):
        lic=candidate.get(key)
        if lic and lic not in ALLOWED_LICENSES:
            if lic in ("AGPL-3.0","GPL-3.0","CC-BY-NC-4.0","CC-BY-NC-SA-4.0"):
                rejects.append("commercially_incompatible_license:"+key)
            else:
                reasons.append("license_requires_manual_legal_review:"+key)
    if candidate.get("commercial_use") is False:
        rejects.append("commercial_use_prohibited")
    elif candidate.get("commercial_use") is not True:
        reasons.append("commercial_use_not_verified_as_boolean_true")
    for key in ("source_country","control_country","processing_country"):
        value=_country(candidate.get(key))
        if value in CHINA:
            rejects.append("prohibited_china_country:"+key)
    for key in ("weights_sha256","code_sha256"):
        value=candidate.get(key)
        if value and not re.fullmatch(r"[0-9a-fA-F]{64}",str(value)):
            reasons.append("invalid_sha256:"+key)
    if rejects: status="REJECT"
    elif reasons: status="HOLD"
    else: status="PASS"
    return {"status":status,"reasons":rejects+reasons,"model_id":candidate.get("model_id"),
            "revision":candidate.get("revision"),"weights_license_id":candidate.get("weights_license_id"),
            "code_license_id":candidate.get("code_license_id"),"downloaded":False,
            "training_authorized":False}
