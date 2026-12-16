"""Legacy generic task-archetype adapters for PUI89 (not research topic IDs).

P01-P12 in this module are generic tensor/task archetype keys retained for
backward-compatible adapter experiments. They are NOT the canonical research
topic IDs C01/C02/S01/S02/H01/H02/N01/N02/V01/V02/M01/M02 and must never be
used as topic identifiers or to infer a topic ground-truth contract. A
verified topic-to-task adapter map is not yet implemented; canonical topics
remain blocked from gradient training until target-specific adapters are
explicitly mapped and tested.

P11 is a deterministic data-integrity audit, not a neural task. No model,
weights, dataset, or third-party dependency is downloaded here.
"""
from __future__ import annotations
from typing import Any

class TrainerContractError(ValueError):
    pass

class NonTrainableTaskError(RuntimeError):
    pass

TRAINER_SPECS = {
 "P01": {"name":"detection_recognition","inputs":"images","outputs":"class_logits[B,N,C], boxes[B,N,4]","targets":"class_targets[B,N], boxes[B,N,4], valid[B,N]"},
 "P02": {"name":"semantic_instance_segmentation","inputs":"images","outputs":"mask_logits[B,C,H,W]","targets":"masks[B,H,W]"},
 "P03": {"name":"metric_geometry_3d","inputs":"rgbd_or_sensor_tensor","outputs":"depth_m[B,1,H,W]","targets":"depth_m[B,1,H,W], valid[B,1,H,W]"},
 "P04": {"name":"spatial_localization","inputs":"sensor_tensor","outputs":"translation_m[B,3], rotation[B,4]","targets":"translation_m[B,3], rotation[B,4]"},
 "P05": {"name":"temporal_tracking","inputs":"sequence_tensor","outputs":"association_logits[B,N,M]","targets":"association_targets[B,N]"},
 "P06": {"name":"sensor_fusion","inputs":"modalities: named sensor tensors","outputs":"class_logits[B,C]","targets":"labels[B]"},
 "P07": {"name":"uncertainty_ood","inputs":"sensor_tensor","outputs":"class_logits[B,C], confidence_logits[B]","targets":"labels[B], is_in_distribution[B]"},
 "P08": {"name":"adverse_robustness","inputs":"sensor_tensor plus condition_id","outputs":"class_logits[B,C]","targets":"labels[B], condition_id[B]"},
 "P09": {"name":"physical_interaction","inputs":"sensor_or_video_tensor","outputs":"action_logits[B,A], contact_logits[B]","targets":"action_labels[B], contact[B]"},
 "P10": {"name":"safety_privacy","inputs":"permitted_sensor_tensor","outputs":"risk_logits[B,R]","targets":"risk_targets[B,R]"},
 "P11": {"name":"data_integrity_provenance","inputs":"asset manifests and split membership","outputs":"deterministic audit report","targets":"rights/provenance/hash/duplicate/split evidence"},
 "P12": {"name":"system_outcomes","inputs":"state/action/telemetry tensor","outputs":"outcome_logits[B,K], utility[B]","targets":"outcome_labels[B], utility[B]"},
}

def _torch():
    try:
        import torch
        import torch.nn.functional as F
        return torch, F
    except ImportError as exc:
        raise RuntimeError("PyTorch is required for neural trainer adapters; install a permitted CPU build locally.") from exc

def _need(batch, key):
    if key not in batch:
        raise TrainerContractError(f"batch missing required key: {key}")
    return batch[key]

def task_loss(topic_id: str, outputs: dict, batch: dict):
    """Return a generic task-archetype loss, not a canonical topic loss.

    The topic_id argument accepts legacy P01-P12 task-archetype keys only. Canonical C/S/H/N/V/M
    research IDs are unsupported until topic-specific adapters and GT contracts
    are explicitly mapped and tested.
    """
    torch, F = _torch()
    if topic_id == "P01":
        logits=_need(outputs,"class_logits"); boxes=_need(outputs,"boxes")
        labels=_need(batch,"class_targets").long(); target_boxes=_need(batch,"boxes").to(boxes.dtype)
        valid=batch.get("valid", labels >= 0).bool()
        if not valid.any(): raise TrainerContractError("P01 batch has no valid object slots")
        cls=F.cross_entropy(logits[valid], labels[valid])
        reg=F.smooth_l1_loss(boxes[valid],target_boxes[valid])
        return cls+reg, {"classification_loss":float(cls.detach()),"box_loss":float(reg.detach())}
    if topic_id == "P02":
        logits=_need(outputs,"mask_logits"); masks=_need(batch,"masks").long()
        if logits.ndim!=4 or masks.ndim!=3: raise TrainerContractError("P02 expects BCHW logits and BHW masks")
        return F.cross_entropy(logits,masks), {}
    if topic_id == "P03":
        pred=_need(outputs,"depth_m"); target=_need(batch,"depth_m").to(pred.dtype)
        valid=batch.get("valid", torch.isfinite(target) & (target>0)).bool()
        valid=valid & torch.isfinite(pred) & (pred>0)
        if not valid.any(): raise TrainerContractError("P03 has no valid positive metric-depth pixels")
        return F.l1_loss(pred[valid],target[valid]), {}
    if topic_id == "P04":
        t=_need(outputs,"translation_m"); gt=_need(batch,"translation_m").to(t.dtype)
        q=F.normalize(_need(outputs,"rotation"),dim=-1); gq=F.normalize(_need(batch,"rotation").to(q.dtype),dim=-1)
        trans=F.smooth_l1_loss(t,gt); rot=(1.0-torch.abs((q*gq).sum(dim=-1))).mean()
        return trans+rot, {"translation_loss":float(trans.detach()),"rotation_loss":float(rot.detach())}
    if topic_id == "P05":
        logits=_need(outputs,"association_logits"); targets=_need(batch,"association_targets").long()
        if logits.ndim!=3 or targets.shape!=logits.shape[:2]: raise TrainerContractError("P05 expects [B,N,M] association logits and [B,N] targets")
        return F.cross_entropy(logits.reshape(-1,logits.shape[-1]),targets.reshape(-1)), {}
    if topic_id == "P06":
        modalities=_need(batch,"modalities")
        if not isinstance(modalities,dict) or len(modalities)<2: raise TrainerContractError("P06 requires at least two named sensor modalities")
        logits=_need(outputs,"class_logits"); labels=_need(batch,"labels").long()
        return F.cross_entropy(logits,labels), {}
    if topic_id == "P07":
        logits=_need(outputs,"class_logits"); conf=_need(outputs,"confidence_logits").reshape(-1)
        labels=_need(batch,"labels").long(); in_dist=_need(batch,"is_in_distribution").float().reshape(-1)
        cls=F.cross_entropy(logits,labels)
        correctness=(logits.argmax(dim=-1)==labels).float().detach()
        calibration=F.binary_cross_entropy_with_logits(conf,correctness)
        ood=F.binary_cross_entropy_with_logits(conf,in_dist)
        return cls+0.25*calibration+0.25*ood, {"classification_loss":float(cls.detach()),"calibration_loss":float(calibration.detach()),"ood_loss":float(ood.detach())}
    if topic_id == "P08":
        logits=_need(outputs,"class_logits"); labels=_need(batch,"labels").long()
        return F.cross_entropy(logits,labels), {"condition_groups":int(torch.unique(_need(batch,"condition_id")).numel())}
    if topic_id == "P09":
        action=_need(outputs,"action_logits"); contact=_need(outputs,"contact_logits").reshape(-1)
        al=_need(batch,"action_labels").long(); ct=_need(batch,"contact").float().reshape(-1)
        la=F.cross_entropy(action,al); lc=F.binary_cross_entropy_with_logits(contact,ct)
        return la+lc, {"action_loss":float(la.detach()),"contact_loss":float(lc.detach())}
    if topic_id == "P10":
        risk=_need(outputs,"risk_logits"); target=_need(batch,"risk_targets").to(risk.dtype)
        if risk.shape!=target.shape: raise TrainerContractError("P10 risk_logits and risk_targets must have equal [B,R] shape")
        positives=target.sum().clamp_min(1.0); negatives=(1-target).sum().clamp_min(1.0)
        pos_weight=(negatives/positives).detach()
        return F.binary_cross_entropy_with_logits(risk,target,pos_weight=pos_weight), {}
    if topic_id == "P11":
        raise NonTrainableTaskError("P11 is a deterministic provenance/integrity audit; do not train a neural model to predict data rights or integrity.")
    if topic_id == "P12":
        outcome=_need(outputs,"outcome_logits"); utility=_need(outputs,"utility").reshape(-1)
        labels=_need(batch,"outcome_labels").long(); target=_need(batch,"utility").to(utility.dtype).reshape(-1)
        lo=F.cross_entropy(outcome,labels); lu=F.smooth_l1_loss(utility,target)
        return lo+lu, {"outcome_loss":float(lo.detach()),"utility_loss":float(lu.detach())}
    raise TrainerContractError(f"unknown topic_id: {topic_id}")

def train_epoch(topic_id: str, model: Any, batches, optimizer, device="cpu", max_batches=None):
    """Run one genuine training epoch over caller-supplied, already-gated batches."""
    torch,_=_torch()
    if topic_id not in TRAINER_SPECS: raise TrainerContractError(f"unknown topic_id: {topic_id}")
    if topic_id=="P11": raise NonTrainableTaskError("P11 uses audit_dataset(), not gradient training.")
    model.train(); total=0.0; count=0; details={}
    for batch in batches:
        if max_batches is not None and count>=max_batches: break
        if not isinstance(batch,dict): raise TrainerContractError("each batch must be a dict")
        inputs=batch.get("modalities") if topic_id=="P06" else _need(batch,"inputs")
        if inputs is None: raise TrainerContractError("P06 modalities are missing")
        if isinstance(inputs,dict): inputs={k:v.to(device) for k,v in inputs.items()}
        else: inputs=inputs.to(device)
        moved={k:(v.to(device) if hasattr(v,"to") else v) for k,v in batch.items() if k!="modalities"}
        if topic_id=="P06": moved["modalities"]=inputs
        optimizer.zero_grad(set_to_none=True)
        outputs=model(inputs)
        loss,extra=task_loss(topic_id,outputs,moved)
        if loss.ndim!=0 or not torch.isfinite(loss): raise TrainerContractError("loss must be a finite scalar")
        loss.backward(); optimizer.step()
        total+=float(loss.detach()); count+=1
        for k,v in extra.items():
            if isinstance(v,(int,float)): details[k]=details.get(k,0.0)+float(v)
    if count==0: raise TrainerContractError("no batches were trained")
    return {"topic_id":topic_id,"status":"TRAINED_EPOCH","batches":count,"mean_loss":total/count,
            "device":str(device),"auxiliary_means":{k:v/count for k,v in details.items()}}

def audit_dataset(asset_rows):
    """P11 deterministic audit; does not infer copyright or legal rights from URLs."""
    import hashlib
    required=("asset_id","sha256","source_url","origin_country","controller","license_id",
              "commercial_training_rights","privacy_review","technology_dependency_review","annotation_version","split")
    seen={}; errors=[]; rows=list(asset_rows)
    for i,row in enumerate(rows):
        missing=[k for k in required if row.get(k) in (None,"")]
        if missing: errors.append({"row":i,"error":"missing_fields","fields":missing}); continue
        digest=str(row["sha256"]).lower()
        if len(digest)!=64 or any(c not in "0123456789abcdef" for c in digest):
            errors.append({"row":i,"error":"invalid_sha256"}); continue
        if row["commercial_training_rights"] is not True: errors.append({"row":i,"error":"commercial_training_rights_not_pass"})
        if row["privacy_review"] is not True: errors.append({"row":i,"error":"privacy_review_not_pass"})
        # Media/data origin is recorded, not automatically rejected. The PUI89 exclusion
        # applies to technology dependencies and their controlling entities.
        dep_countries=[str(x).strip().lower() for x in row.get("technology_dependency_origin_countries",[])]
        dep_controller=str(row.get("technology_controller_country","")).strip().lower()
        if any(x in {"china","cn","prc"} for x in dep_countries) or dep_controller in {"china","cn","prc"}:
            errors.append({"row":i,"error":"prohibited_china_origin_or_controlled_technology_dependency"})
        if row.get("technology_dependency_review") is not True:
            errors.append({"row":i,"error":"technology_dependency_review_not_pass"})
        if digest in seen: errors.append({"row":i,"error":"duplicate_sha256","duplicate_of":seen[digest]})
        else: seen[digest]=i
    split_assets={}
    for row in rows:
        if row.get("asset_id"): split_assets.setdefault(row.get("asset_id"),set()).add(row.get("split"))
    leakage=[asset for asset,splits in split_assets.items() if len(splits)>1]
    if leakage: errors.append({"error":"asset_split_leakage","asset_ids":sorted(leakage)})
    return {"topic_id":"P11","status":"PASS" if not errors else "BLOCKED","asset_count":len(rows),
            "unique_hashes":len(seen),"errors":errors,
            "notice":"Automated checks are screening only; source/controller/dependency and license scope require human evidence review."}
