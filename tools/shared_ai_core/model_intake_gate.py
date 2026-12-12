"""Fail-closed model-package intake screening; metadata only, no network downloads."""
import re
from urllib.parse import urlparse

ALLOWED_LICENSES={"MIT","Apache-2.0","BSD-2-Clause","BSD-3-Clause","CC0-1.0","ISC"}
CHINA={"CN","CHINA","PEOPLES REPUBLIC OF CHINA","PRC"}

def screen_model_candidate(candidate):
    if not isinstance(candidate,dict): return {"status":"HOLD","reasons":["candidate_metadata_missing"]}
    reasons=[]; rejects=[]
    required=("model_id","revision","source_url","license_id","commercial_use",
              "source_country","control_country","processing_country","weights_sha256","code_sha256")
    for key in required:
        if candidate.get(key) in (None,"",False): reasons.append("missing:"+key)
    url=candidate.get("source_url","")
    if url and urlparse(url).scheme!="https": reasons.append("source_url_must_use_https")
    license_id=candidate.get("license_id")
    if license_id and license_id not in ALLOWED_LICENSES:
        if license_id in ("AGPL-3.0","GPL-3.0","CC-BY-NC-4.0","CC-BY-NC-SA-4.0"):
            rejects.append("license_not_approved_for_commercial_product")
        else: reasons.append("license_requires_manual_legal_review")
    if candidate.get("commercial_use") is False: rejects.append("commercial_use_prohibited")
    for field in ("source_country","control_country","processing_country"):
        value=candidate.get(field)
        if isinstance(value,str) and value.strip().upper() in CHINA: rejects.append("china_origin_control_or_processing_prohibited:"+field)
    for field in ("weights_sha256","code_sha256"):
        value=candidate.get(field)
        if value and not re.fullmatch(r"[0-9a-fA-F]{64}",str(value)): reasons.append("invalid_sha256:"+field)
    if rejects: status="REJECT"
    elif reasons: status="HOLD"
    else: status="PASS"
    return {"status":status,"reasons":rejects+reasons,"model_id":candidate.get("model_id"),
            "revision":candidate.get("revision"),"license_id":license_id,
            "downloaded":False,"training_authorized":False}
