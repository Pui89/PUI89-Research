"""Asset-level rights/provenance screening before quarantine or training.

China-origin real media may be considered at asset level under the 2026-12-13
Founder policy. China-based control, beneficial ownership or processing remains
a rejection. No network access, downloading, archive extraction or bypass occurs.
"""
from __future__ import annotations
from urllib.parse import urlparse

CHINA={"CN","CHINA","PRC","PEOPLES REPUBLIC OF CHINA","PEOPLE'S REPUBLIC OF CHINA"}

def _country(v):
    return str(v or "").strip().upper().replace(".","")

def screen_asset_candidate(item):
    if not isinstance(item,dict):
        return {"status":"HOLD","reasons":["asset_metadata_missing"],"quarantine_eligible":False,"training_eligible":False}
    reasons=[]; rejects=[]
    required=("asset_id","source_country","control_country","beneficial_owner_country","processing_country",
              "access_method","access_evidence_ref","provenance_evidence_ref")
    for key in required:
        if item.get(key) in (None,"",False): reasons.append("missing:"+key)
    # Source/recording country is intentionally not blocked: Founder approved
    # China-origin real images/videos. Control, beneficial ownership and
    # processing jurisdiction remain excluded when China/PRC.
    for key in ("control_country","beneficial_owner_country","processing_country"):
        if _country(item.get(key)) in CHINA:
            rejects.append("prohibited_china_control_or_processing:"+key)
    access=item.get("access_method")
    if access=="public_direct_download":
        url=item.get("source_url","")
        parsed=urlparse(url) if url else None
        if not parsed or parsed.scheme!="https" or not parsed.netloc:
            reasons.append("public_source_requires_https_url")
        if item.get("public_access_verified") is not True:
            reasons.append("public_access_not_verified")
    elif access=="authorized_contributor_upload":
        if item.get("contributor_authorization_ref") in (None,""):
            reasons.append("contributor_authorization_evidence_required")
    else:
        reasons.append("access_method_not_allowlisted")
    if item.get("access_control_bypass") is True:
        rejects.append("access_control_bypass_prohibited")
    quarantine_eligible=not rejects and not reasons
    training_checks={
        "commercial_use_permission":"verified",
        "ai_training_permission":"verified",
        "adaptation_permission":"verified",
        "privacy_review_status":"passed",
        "rights_review_status":"passed",
        "annotation_policy_status":"approved",
    }
    training_reasons=[]
    for key,expected in training_checks.items():
        if item.get(key)!=expected: training_reasons.append("training_gate:"+key)
    if not item.get("rights_evidence_ref"): training_reasons.append("training_gate:rights_evidence_ref")
    if not item.get("licence_id"): training_reasons.append("training_gate:licence_id")
    if rejects: status="REJECT"
    elif reasons: status="HOLD"
    elif training_reasons: status="CONDITIONAL"
    else: status="PASS"
    return {"status":status,"reasons":rejects+reasons+training_reasons,
            "quarantine_eligible":quarantine_eligible,
            "training_eligible":status=="PASS","downloaded":False,"trained":False}
