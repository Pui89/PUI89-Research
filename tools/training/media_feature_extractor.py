"""Extract deterministic, non-learned numeric features from approved image/video assets.

The manifest gate is evaluated before media bytes are read. Pillow is required for
images; OpenCV (cv2) is additionally required for videos. No network access.
"""
from __future__ import annotations
import argparse, hashlib, json, math
from pathlib import Path
from .training_gate import validate_training_manifest_data


def _sha256(path):
    digest=hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            digest.update(chunk)
    return digest.hexdigest()


def _safe_asset_path(root, relative):
    candidate=(root/relative).resolve()
    base=root.resolve()
    if candidate != base and base not in candidate.parents:
        raise ValueError("asset_path_escapes_data_root")
    if not candidate.is_file():
        raise ValueError("asset_file_missing")
    return candidate


def _image_features(image):
    from PIL import Image, ImageStat
    rgb=image.convert("RGB").resize((64,64))
    stats=ImageStat.Stat(rgb)
    features=[]
    for channel in range(3):
        features.extend([stats.mean[channel]/255.0,stats.stddev[channel]/255.0])
        hist=rgb.getchannel(channel).histogram()
        total=sum(hist) or 1
        for bucket in range(16):
            start=bucket*16
            features.append(sum(hist[start:start+16])/total)
    gray=rgb.convert("L")
    pixels=list(gray.getdata())
    # Mean absolute horizontal/vertical intensity differences as simple texture cues.
    w,h=gray.size
    dx=sum(abs(pixels[y*w+x]-pixels[y*w+x-1]) for y in range(h) for x in range(1,w))
    dy=sum(abs(pixels[y*w+x]-pixels[(y-1)*w+x]) for y in range(1,h) for x in range(w))
    features.extend([dx/(255*max(1,h*(w-1))),dy/(255*max(1,(h-1)*w))])
    return [float(x) for x in features]


def extract_image(path):
    from PIL import Image
    with Image.open(path) as image:
        return _image_features(image)


def extract_video(path, frame_limit=12):
    try:
        import cv2
    except ImportError as exc:
        raise RuntimeError("video_extraction_requires_opencv_python_cv2") from exc
    capture=cv2.VideoCapture(str(path))
    if not capture.isOpened():
        raise ValueError("video_decode_failed")
    try:
        frame_count=int(capture.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        if frame_count <= 0:
            raise ValueError("video_has_no_frames")
        indices=sorted(set(round(i*(frame_count-1)/max(1,frame_limit-1)) for i in range(min(frame_limit,frame_count))))
        vectors=[]
        from PIL import Image
        for index in indices:
            capture.set(cv2.CAP_PROP_POS_FRAMES,index)
            ok,frame=capture.read()
            if not ok:
                continue
            rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
            vectors.append(_image_features(Image.fromarray(rgb)))
        if not vectors:
            raise ValueError("video_frame_sampling_failed")
        width=len(vectors[0])
        mean=[sum(v[i] for v in vectors)/len(vectors) for i in range(width)]
        temporal=[sum(abs(vectors[j][i]-vectors[j-1][i]) for j in range(1,len(vectors)))/max(1,len(vectors)-1) for i in range(width)]
        return mean+temporal
    finally:
        capture.release()


def extract_manifest(manifest, data_root, workstream_id):
    errors=validate_training_manifest_data(manifest)
    if errors:
        raise ValueError("TRAINING_GATE_BLOCKED:"+",".join(errors))
    root=Path(data_root)
    output=[]
    for item in manifest["files"]:
        for key in ("asset_id","relative_path","modality","group_id","split","target",
                    "control_country","beneficial_owner_country","processing_country"):
            if item.get(key) in (None,""):
                raise ValueError("MEDIA_MANIFEST_FIELD_REQUIRED:"+key)
        if item["split"] not in {"train","validation","test"}:
            raise ValueError("INVALID_GROUP_SPLIT:"+str(item["asset_id"]))
        path=_safe_asset_path(root,item["relative_path"])
        actual=_sha256(path)
        if actual.lower()!=str(item.get("sha256","")).lower():
            raise ValueError("SHA256_MISMATCH:"+str(item.get("asset_id","unknown")))
        modality=item.get("modality")
        if modality=="image":
            vector=extract_image(path)
        elif modality=="video":
            vector=extract_video(path)
        else:
            raise ValueError("unsupported_media_modality:"+str(modality))
        output.append({
            "sample_id":str(item["asset_id"]),
            "workstream_id":workstream_id,
            "group_id":str(item["group_id"]),
            "split":item["split"],
            "feature_vector":vector,
            "target":item["target"],
            "commercial_training":True,
            "rights_review":"approved",
            "provenance_review":"verified",
            "china_control_review":"pass",
            "privacy_review":"pass",
            "control_country":item["control_country"],
            "beneficial_owner_country":item["beneficial_owner_country"],
            "processing_country":item["processing_country"],
            "feature_extractor":"pui89.handcrafted_rgb_temporal.v1",
            "source_sha256":actual,
        })
    return output


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest",required=True,type=Path)
    parser.add_argument("--data-root",required=True,type=Path)
    parser.add_argument("--workstream-id",required=True)
    parser.add_argument("--output",required=True,type=Path)
    args=parser.parse_args(argv)
    manifest=json.loads(args.manifest.read_text(encoding="utf-8"))
    rows=extract_manifest(manifest,args.data_root,args.workstream_id)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(rows,ensure_ascii=False,indent=2,allow_nan=False)+"\\n",encoding="utf-8")
    print(json.dumps({"status":"FEATURES_EXTRACTED","records":len(rows),"feature_width":len(rows[0]["feature_vector"]) if rows else 0}))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
