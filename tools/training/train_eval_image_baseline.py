#!/usr/bin/env python3
"""Offline PyTorch baseline for approved image-classification assets only.

Requires torch and Pillow already installed. Uses random initialization (no downloads).
CSV must contain class_label, original_filename, split and the complete PUI89 approval fields.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, random, sys
from pathlib import Path
from collections import Counter
REQUIRED={"asset_id","original_filename","sha256","byte_size","product_ids","topic_ids","gate","decision",
"commercial_ai_training","copy_retention_allowed","training_authorized","provenance_status","privacy_risk",
"annotation_status","split","evidence_ref","reviewed_by","class_label"}
def load_rows(manifest,root):
    with manifest.open(encoding="utf-8-sig",newline="") as f:
        rd=csv.DictReader(f)
        missing=REQUIRED-set(rd.fieldnames or [])
        if missing: raise ValueError("missing columns: "+", ".join(sorted(missing)))
        rows=list(rd)
    chosen=[]
    for r in rows:
        if r["split"].upper() not in {"TRAIN","VALIDATION","TEST"}: continue
        if r["training_authorized"].upper()!="YES" or r["decision"].upper()!="PASS" or r["gate"].upper()!="D7":
            raise ValueError(f"{r['asset_id']}: not explicitly approved at D7 for training")
        if r["commercial_ai_training"].upper() not in {"YES","WRITTEN_PERMISSION"} or r["copy_retention_allowed"].upper() not in {"YES","WRITTEN_PERMISSION"}:
            raise ValueError(f"{r['asset_id']}: commercial training/copy rights not approved")
        if r["provenance_status"].upper()!="VERIFIED" or r["annotation_status"].upper()!="APPROVED":
            raise ValueError(f"{r['asset_id']}: provenance or annotation not approved")
        if r["privacy_risk"].upper() not in {"LOW","MEDIUM"}: raise ValueError(f"{r['asset_id']}: privacy risk not reviewed")
        p=(root/r["original_filename"]).resolve()
        if root.resolve() not in p.parents or not p.is_file(): raise ValueError(f"{r['asset_id']}: missing or unsafe file path")
        if p.stat().st_size!=int(r["byte_size"]): raise ValueError(f"{r['asset_id']}: byte_size mismatch")
        h=hashlib.sha256(p.read_bytes()).hexdigest()
        if h.lower()!=r["sha256"].lower(): raise ValueError(f"{r['asset_id']}: SHA-256 mismatch")
        if not r["class_label"].strip(): raise ValueError(f"{r['asset_id']}: missing class_label")
        r["_path"]=str(p); chosen.append(r)
    splits={s:[r for r in chosen if r["split"].upper()==s] for s in ("TRAIN","VALIDATION","TEST")}
    if any(not splits[s] for s in splits): raise ValueError("TRAIN, VALIDATION and TEST must each contain approved assets")
    groups={}
    for r in chosen:
        g=r.get("split_group","").strip()
        if g:
            if g in groups and groups[g]!=r["split"].upper(): raise ValueError(f"split leakage: group {g} spans splits")
            groups[g]=r["split"].upper()
    return splits
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest",required=True,type=Path); ap.add_argument("--root",required=True,type=Path)
    ap.add_argument("--output",required=True,type=Path); ap.add_argument("--epochs",type=int,default=5)
    ap.add_argument("--seed",type=int,default=89); ap.add_argument("--batch-size",type=int,default=16)
    a=ap.parse_args()
    try:
        import torch
        from torch import nn
        from torch.utils.data import Dataset,DataLoader
        from PIL import Image
        import numpy as np
    except ImportError as e:
        print(f"BLOCKED: install local CPU dependencies torch, Pillow, numpy first ({e})"); return 3
    try: splits=load_rows(a.manifest,a.root)
    except Exception as e: print(f"PRECHECK FAIL: {e}"); return 2
    labels=sorted({r["class_label"] for rows in splits.values() for r in rows}); idx={v:i for i,v in enumerate(labels)}
    if len(labels)<2: print("PRECHECK FAIL: at least two classes are required"); return 2
    class Images(Dataset):
        def __init__(self,rows): self.rows=rows
        def __len__(self): return len(self.rows)
        def __getitem__(self,i):
            r=self.rows[i]
            with Image.open(r["_path"]) as im: im=im.convert("RGB").resize((128,128))
            x=torch.from_numpy(np.asarray(im,dtype=np.float32).copy()/255).permute(2,0,1)
            return x,idx[r["class_label"]]
    random.seed(a.seed); torch.manual_seed(a.seed)
    model=nn.Sequential(nn.Conv2d(3,16,3,padding=1),nn.ReLU(),nn.MaxPool2d(2),
      nn.Conv2d(16,32,3,padding=1),nn.ReLU(),nn.MaxPool2d(2),
      nn.Conv2d(32,64,3,padding=1),nn.ReLU(),nn.AdaptiveAvgPool2d(1),nn.Flatten(),nn.Linear(64,len(labels)))
    device=torch.device("cpu"); model.to(device); opt=torch.optim.Adam(model.parameters(),lr=1e-3); loss_fn=nn.CrossEntropyLoss()
    loaders={s:DataLoader(Images(rows),batch_size=a.batch_size,shuffle=s=="TRAIN") for s,rows in splits.items()}
    history=[]
    for epoch in range(a.epochs):
        model.train(); total=correct=loss_sum=0
        for x,y in loaders["TRAIN"]:
            opt.zero_grad(); out=model(x); loss=loss_fn(out,y); loss.backward(); opt.step()
            loss_sum+=loss.item()*len(y); correct+=(out.argmax(1)==y).sum().item(); total+=len(y)
        model.eval(); vtotal=vcorrect=0
        with torch.no_grad():
            for x,y in loaders["VALIDATION"]:
                out=model(x); vcorrect+=(out.argmax(1)==y).sum().item(); vtotal+=len(y)
        history.append({"epoch":epoch+1,"train_loss":loss_sum/total,"train_accuracy":correct/total,"validation_accuracy":vcorrect/vtotal})
    model.eval(); confusion=[[0]*len(labels) for _ in labels]; total=correct=0
    with torch.no_grad():
        for x,y in loaders["TEST"]:
            pred=model(x).argmax(1)
            for t,p in zip(y.tolist(),pred.tolist()): confusion[t][p]+=1; total+=1; correct+=int(t==p)
    a.output.mkdir(parents=True,exist_ok=True)
    torch.save({"state_dict":model.state_dict(),"labels":labels,"seed":a.seed},a.output/"baseline_model.pt")
    report={"status":"COMPLETED","task":"image_classification_baseline","device":"cpu","seed":a.seed,
      "counts":{s:len(rows) for s,rows in splits.items()},"labels":labels,"epochs":history,
      "test":{"n":total,"accuracy":correct/total,"confusion_matrix":confusion},
      "limitations":"Single-modality image classification baseline only; not product validation or evidence for 3D, video, sensor fusion, safety or physical performance."}
    (a.output/"evaluation.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2)); return 0
if __name__=="__main__": raise SystemExit(main())
