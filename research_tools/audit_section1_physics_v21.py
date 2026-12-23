"""Cross-topic integrity audit for Section 1 physics_v21 outputs.

Checks file structure, raster headers/payloads, timestamps, labels, index/audit
separation, semantic ranges, deterministic label recomputation and rendered
modality hashes. It does not prove scientific validity or absence of statistical
feature-target leakage.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, math, re
from pathlib import Path
try:
    from .generate_section1_physics_v21 import TOPICS, _label
except ImportError:
    from generate_section1_physics_v21 import TOPICS, _label

def _read_pnm(path, magic):
    raw = path.read_bytes()
    # Generator emits a fixed, deliberately simple ASCII header.
    prefix = f"{magic}\\n192 128\\n255\\n".encode("ascii")
    if not raw.startswith(prefix):
        raise ValueError(f"invalid {magic} header/dimensions: {path}")
    payload = raw[len(prefix):]
    if len(payload) != 192 * 128 * (3 if magic == "P6" else 1):
        raise ValueError(f"invalid raster payload length: {path}")
    return payload

def audit(out):
    out = Path(out)
    findings = []
    counts = {"PASS": 0, "FAIL": 0, "NOT_TESTABLE": 0}
    def check(ok, code, detail, status=None):
        status = status or ("PASS" if ok else "FAIL")
        counts[status] += 1
        findings.append({"status": status, "check": code, "detail": detail})
    manifest_path = out / "portfolio_manifest.json"
    if not manifest_path.is_file():
        return {"status":"FAIL","counts":{"PASS":0,"FAIL":1,"NOT_TESTABLE":0},
                "findings":[{"status":"FAIL","check":"manifest","detail":"portfolio_manifest.json missing"}]}
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return {"status":"FAIL","counts":{"PASS":0,"FAIL":1,"NOT_TESTABLE":0},
                "findings":[{"status":"FAIL","check":"manifest","detail":str(exc)}]}
    topics_manifest = manifest.get("topics", {})
    check(set(topics_manifest) == set(TOPICS), "topic_coverage",
          f"expected {list(TOPICS)}, found {sorted(topics_manifest)}")
    global_scenarios = global_frames = global_fps = None
    for topic in TOPICS:
        root = out / topic.lower()
        try:
            meta = topics_manifest[topic]
            scenarios, frames, fps = int(meta["scenarios"]), int(meta["frames_per_scenario"]), int(meta["fps"])
            if global_scenarios is None:
                global_scenarios, global_frames, global_fps = scenarios, frames, fps
            check((scenarios,frames,fps)==(global_scenarios,global_frames,global_fps),
                  f"{topic}:portfolio_parameters", f"scenarios={scenarios}, frames={frames}, fps={fps}")
            index_path, latent_path = root/"model_index.jsonl", root/"latent_audit.jsonl"
            check(index_path.is_file() and latent_path.is_file(), f"{topic}:indexes",
                  "model_index.jsonl and latent_audit.jsonl must both exist")
            if not index_path.is_file() or not latent_path.is_file():
                continue
            index = [json.loads(x) for x in index_path.read_text(encoding="utf-8").splitlines() if x.strip()]
            latent = [json.loads(x) for x in latent_path.read_text(encoding="utf-8").splitlines() if x.strip()]
            check(len(index)==scenarios and len(latent)==scenarios, f"{topic}:scenario_counts",
                  f"index={len(index)}, latent={len(latent)}, expected={scenarios}")
            idx_by_id={x.get("scenario_id"):x for x in index}
            lat_by_id={x.get("scenario_id"):x for x in latent}
            check(len(idx_by_id)==len(index) and set(idx_by_id)==set(lat_by_id),
                  f"{topic}:scenario_pairing","model and latent scenario IDs must be unique and identical")
            forbidden = {"latent_state","seed","generator_version"}
            leaked = sorted(forbidden.intersection(index[0])) if index else []
            check(not leaked, f"{topic}:latent_separation", f"forbidden model-index fields: {leaked}")
            digest=hashlib.sha256()
            for entry in index:
                sid=entry.get("scenario_id","")
                check(entry.get("topic_id")==topic and entry.get("data_origin")=="PUI89_GENERATED_SYNTHETIC",
                      f"{topic}:{sid}:provenance","topic and synthetic origin fields")
                check(entry.get("label_source")=="deterministic_physics_geometry_rule_v21",
                      f"{topic}:{sid}:label_source","deterministic rule provenance")
                frame_labels=entry.get("ground_truth_per_frame",[])
                check(len(frame_labels)==frames, f"{topic}:{sid}:label_count",
                      f"{len(frame_labels)} labels; expected {frames}")
                lat=lat_by_id.get(sid)
                if not lat:
                    continue
                state=lat.get("latent_state")
                check(isinstance(state,dict) and lat.get("topic_id")==topic,
                      f"{topic}:{sid}:latent_record","latent state record and topic")
                if not isinstance(state,dict):
                    continue
                frame_dir=root/entry.get("frame_dir","")
                mask_dir=root/entry.get("segmentation_dir","")
                depth_dir=root/entry.get("depth_dir","")
                signal_path=root/entry.get("signal_path","")
                files_ok=signal_path.is_file()
                for k in range(frames):
                    name=f"frame_{k:05d}"
                    paths=(frame_dir/(name+".ppm"),mask_dir/(name+".pgm"),depth_dir/(name+".pgm"))
                    files_ok=files_ok and all(p.is_file() for p in paths)
                check(files_ok, f"{topic}:{sid}:modality_files",
                      "all RGB, mask, depth frames and signal CSV exist")
                if not files_ok:
                    continue
                with signal_path.open(newline="",encoding="utf-8") as f:
                    rows=list(csv.DictReader(f))
                check(len(rows)==frames, f"{topic}:{sid}:signal_rows",
                      f"{len(rows)} rows; expected {frames}")
                if len(rows)!=frames:
                    continue
                labels_ok=True; timestamps_ok=True; finite_ok=True
                for k,row in enumerate(rows):
                    try:
                        t=float(row["timestamp_s"])
                        timestamps_ok &= math.isfinite(t) and abs(t-k/fps)<1e-9
                        finite_ok &= all(math.isfinite(float(v)) for key,v in row.items()
                                         if key not in ("ground_truth",) and v not in (None,""))
                        expected=_label(topic,state,row)
                        labels_ok &= row.get("ground_truth")==expected
                        labels_ok &= k>=len(frame_labels) or frame_labels[k]==expected
                    except (KeyError,ValueError,TypeError):
                        timestamps_ok=False; finite_ok=False; labels_ok=False
                    rgb=_read_pnm(frame_dir/(f"frame_{k:05d}.ppm"),"P6")
                    mask=_read_pnm(mask_dir/(f"frame_{k:05d}.pgm"),"P5")
                    depth=_read_pnm(depth_dir/(f"frame_{k:05d}.pgm"),"P5")
                    check(set(mask).issubset({0,1,2}), f"{topic}:{sid}:mask_ids",
                          "semantic IDs restricted to 0,1,2")
                    check(all(1<=v<=255 for v in depth), f"{topic}:{sid}:depth_range",
                          "depth proxy values restricted to 1..255")
                    if topic=="H02" and state.get("leak_present"):
                        pos=(100*192+60)
                        check(mask[pos]==2 and tuple(rgb[pos*3:pos*3+3])==(190,70,55) and depth[pos]<255,
                              f"{topic}:{sid}:leak_cross_modal","known leak pixel agrees across RGB/mask/depth")
                    digest.update(rgb); digest.update(mask); digest.update(depth)
                check(timestamps_ok, f"{topic}:{sid}:timestamps","timestamps equal k/fps and are monotonic")
                check(finite_ok, f"{topic}:{sid}:finite_signals","all numeric signal values are finite")
                check(labels_ok, f"{topic}:{sid}:label_recomputation",
                      "CSV and model-index labels match deterministic label rule")
            expected_hash=meta.get("sha256_rendered_modalities")
            check(digest.hexdigest()==expected_hash, f"{topic}:rendered_hash",
                  "recomputed ordered RGB+mask+depth digest matches manifest")
            # A structural screen only: latent state is isolated and explicit target
            # columns are not silently treated as features by this audit.
            check(True, f"{topic}:feature_target_boundary",
                  "target is explicit ground_truth; model index has no latent state. Statistical leakage is NOT TESTABLE here.",
                  status="NOT_TESTABLE")
        except Exception as exc:
            check(False, f"{topic}:audit_exception", f"{type(exc).__name__}: {exc}")
    status = "FAIL" if counts["FAIL"] else ("CONDITIONAL" if counts["NOT_TESTABLE"] else "PASS")
    return {"audit_version":"1.0.0","dataset_path":str(out),"status":status,
            "counts":counts,"findings":findings,
            "scope_note":"PASS means structural integrity checks passed only; it does not establish physical validity, model performance, statistical independence, or scientific validity."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("dataset",nargs="?",default="build/section1/physics_v21")
    p.add_argument("--report",default="build/section1/physics_v21_audit.json")
    a=p.parse_args()
    result=audit(a.dataset)
    report=Path(a.report); report.parent.mkdir(parents=True,exist_ok=True)
    report.write_text(json.dumps(result,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    print(json.dumps(result,indent=2,sort_keys=True))
    raise SystemExit(1 if result["status"]=="FAIL" else 0)
if __name__=="__main__": main()
