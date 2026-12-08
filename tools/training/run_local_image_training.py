#!/usr/bin/env python3
"""Train a small from-scratch image classifier locally, only after clearance.

Expected layout: DATA_ROOT/class_name/image_file. No pretrained weights,
network access, paid APIs, cloud compute, or automatic dependency installation.
"""
from __future__ import annotations
import argparse, json, random, subprocess, sys
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", required=True, type=Path)
    ap.add_argument("--data-root", required=True, type=Path)
    ap.add_argument("--output", required=True, type=Path)
    ap.add_argument("--epochs", type=int, default=5)
    ap.add_argument("--batch-size", type=int, default=16)
    ap.add_argument("--seed", type=int, default=89)
    a = ap.parse_args()
    gate = Path(__file__).with_name("training_gate.py")
    check = subprocess.run([sys.executable, str(gate), "--manifest", str(a.manifest)])
    if check.returncode: return check.returncode
    if not a.data_root.is_dir(): print("BLOCKED: data root missing", file=sys.stderr); return 2
    try:
        import torch
        from torch import nn
        from torch.utils.data import Dataset, DataLoader
        from PIL import Image
    except ImportError as e:
        print(f"BLOCKED: required local package unavailable ({e}); no packages installed.", file=sys.stderr); return 4
    random.seed(a.seed); torch.manual_seed(a.seed)
    classes = sorted(p.name for p in a.data_root.iterdir() if p.is_dir())
    items = [(f, classes.index(d.name)) for d in a.data_root.iterdir() if d.is_dir() for f in d.rglob("*") if f.is_file() and f.suffix.lower() in {".jpg",".jpeg",".png",".bmp",".webp"}]
    if len(classes) < 2 or len(items) < 10:
        print("BLOCKED: need at least 2 class folders and 10 image files.", file=sys.stderr); return 5
    random.shuffle(items); n=len(items); nval=max(1,int(n*.15)); ntest=max(1,int(n*.15))
    train_items=items[:n-nval-ntest]; val_items=items[n-nval-ntest:n-ntest]; test_items=items[n-ntest:]
    class ImgDS(Dataset):
        def __init__(self, rows): self.rows=rows
        def __len__(self): return len(self.rows)
        def __getitem__(self, i):
            p,y=self.rows[i]
            with Image.open(p) as im:
                im=im.convert("RGB").resize((128,128))
                x=torch.tensor(list(im.getdata()),dtype=torch.float32).reshape(128,128,3).permute(2,0,1)/255.0
            return x,y
    class Net(nn.Module):
        def __init__(self,c):
            super().__init__()
            self.net=nn.Sequential(nn.Conv2d(3,16,3,padding=1),nn.ReLU(),nn.MaxPool2d(2),
                nn.Conv2d(16,32,3,padding=1),nn.ReLU(),nn.MaxPool2d(2),
                nn.Conv2d(32,64,3,padding=1),nn.ReLU(),nn.AdaptiveAvgPool2d(1),nn.Flatten(),nn.Linear(64,c))
        def forward(self,x): return self.net(x)
    device=torch.device("cpu"); model=Net(len(classes)).to(device)
    train=DataLoader(ImgDS(train_items),batch_size=a.batch_size,shuffle=True)
    val=DataLoader(ImgDS(val_items),batch_size=a.batch_size)
    test=DataLoader(ImgDS(test_items),batch_size=a.batch_size)
    opt=torch.optim.Adam(model.parameters(),lr=1e-3); loss_fn=nn.CrossEntropyLoss()
    history=[]
    for epoch in range(a.epochs):
        model.train(); total=correct=loss_sum=0
        for x,y in train:
            x,y=x.to(device),y.to(device); opt.zero_grad(); logits=model(x); loss=loss_fn(logits,y); loss.backward(); opt.step()
            loss_sum+=loss.item()*len(y); correct+=(logits.argmax(1)==y).sum().item(); total+=len(y)
        model.eval(); vc=vt=0
        with torch.no_grad():
            for x,y in val:
                z=model(x); vc+=(z.argmax(1)==y).sum().item(); vt+=len(y)
        history.append({"epoch":epoch+1,"train_loss":loss_sum/max(total,1),"train_accuracy":correct/max(total,1),"validation_accuracy":vc/max(vt,1)})
        print(json.dumps(history[-1]))
    model.eval(); tc=tt=0
    with torch.no_grad():
        for x,y in test:
            z=model(x); tc+=(z.argmax(1)==y).sum().item(); tt+=len(y)
    a.output.parent.mkdir(parents=True,exist_ok=True); torch.save({"state_dict":model.state_dict(),"classes":classes,"seed":a.seed},a.output)
    report={"task":"image_classification","classes":classes,"images":n,"split":{"train":len(train_items),"validation":len(val_items),"test":len(test_items)},"test_accuracy":tc/max(tt,1),"epochs":a.epochs,"device":"cpu","pretrained_weights":False,"history":history}
    a.output.with_suffix(".metrics.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps({"model":str(a.output),"test_accuracy":report["test_accuracy"],"metrics":str(a.output.with_suffix(".metrics.json"))},indent=2))
    return 0
if __name__ == "__main__": raise SystemExit(main())
