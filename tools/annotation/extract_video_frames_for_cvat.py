#!/usr/bin/env python3
"""Extract bounded video frames for human CVAT annotation; never auto-labels."""
from __future__ import annotations
import argparse, csv, hashlib, json, shutil, subprocess, sys
from pathlib import Path

def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def extract(video: Path, output: Path, interval: float=2.0, max_frames: int=120) -> dict:
    if not video.is_file(): raise FileNotFoundError(video)
    if interval<=0 or max_frames<1 or max_frames>1000: raise ValueError("interval must be positive and max_frames 1..1000")
    ffmpeg=shutil.which("ffmpeg"); ffprobe=shutil.which("ffprobe")
    if not ffmpeg or not ffprobe: raise RuntimeError("ffmpeg and ffprobe are required; install locally without paid services")
    probe=subprocess.run([ffprobe,"-v","error","-show_entries","format=duration","-of","json",str(video)],
                         check=True,capture_output=True,text=True)
    duration=float(json.loads(probe.stdout)["format"]["duration"])
    output.mkdir(parents=True,exist_ok=True)
    rows=[]
    count=min(max_frames,int(duration//interval)+1)
    for i in range(count):
        ts=i*interval
        dest=output/f"frame_{i:06d}_{ts:.3f}s.jpg"
        subprocess.run([ffmpeg,"-v","error","-ss",str(ts),"-i",str(video),"-frames:v","1","-q:v","2","-y",str(dest)],
                       check=True,capture_output=True)
        if dest.exists():
            rows.append({"image_path":dest.name,"timestamp_s":f"{ts:.3f}","frame_sha256":sha256(dest),
                         "source_video":video.name,"source_video_sha256":sha256(video),
                         "annotation_status":"UNANNOTATED","split":"","capture_group_id":video.stem})
    manifest=output/"cvat_frame_manifest.csv"
    with manifest.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]) if rows else ["image_path","timestamp_s","frame_sha256","source_video","source_video_sha256","annotation_status","split","capture_group_id"])
        w.writeheader();w.writerows(rows)
    return {"status":"FRAMES_EXTRACTED_FOR_HUMAN_ANNOTATION","frames":len(rows),"manifest":str(manifest),
            "auto_labels_created":0,"training_authorized":False}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--video",type=Path,required=True);p.add_argument("--output",type=Path,required=True)
    p.add_argument("--interval",type=float,default=2.0);p.add_argument("--max-frames",type=int,default=120);a=p.parse_args()
    try: print(json.dumps(extract(a.video,a.output,a.interval,a.max_frames),indent=2))
    except Exception as e: print(json.dumps({"status":"BLOCKED","error":str(e)}),file=sys.stderr);return 2
    return 0
if __name__=="__main__": raise SystemExit(main())
