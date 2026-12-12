"""CPU raw-media preprocessing for Video, Segmentation and Temporal families.

OpenCV is an optional decoder/reader dependency. The feature math, sampling,
windowing and annotation alignment are pure Python. This module never downloads
data, writes model weights, or decides dataset rights. Callers must supply
already-admitted local files and human-reviewed labels/masks.
"""
from __future__ import annotations
from pathlib import Path
import hashlib
from .pipeline_contracts import PipelineBlocked

def _pixels(frame):
    if hasattr(frame, "tolist"):
        frame = frame.tolist()
    if not isinstance(frame, (list, tuple)) or not frame:
        raise PipelineBlocked("frame_must_be_nonempty_HxWxC_array")
    rows=[]
    for row in frame:
        if hasattr(row, "tolist"): row=row.tolist()
        if not isinstance(row,(list,tuple)): raise PipelineBlocked("invalid_frame_row")
        rows.append(row)
    width=len(rows[0])
    if width == 0 or any(len(row)!=width for row in rows): raise PipelineBlocked("ragged_frame")
    channels=len(rows[0][0]) if isinstance(rows[0][0],(list,tuple)) else 1
    if channels not in (1,3,4): raise PipelineBlocked("frame_requires_1_3_or_4_channels")
    return rows, width, len(rows), channels

def extract_frame_features(frame):
    """Return deterministic normalized color/luminance/edge summary features."""
    rows,width,height,channels=_pixels(frame)
    samples=[]
    for row in rows:
        for pixel in row:
            vals=list(pixel) if isinstance(pixel,(list,tuple)) else [pixel]
            if channels==1: vals=vals*3
            vals=vals[:3]
            # OpenCV images are BGR; use channel order as read, consistently.
            samples.append([max(0.0,min(255.0,float(v)))/255.0 for v in vals])
    count=len(samples)
    means=[sum(p[c] for p in samples)/count for c in range(3)]
    variances=[sum((p[c]-means[c])**2 for p in samples)/count for c in range(3)]
    luminance=[0.114*p[0]+0.587*p[1]+0.299*p[2] for p in samples]
    lum_mean=sum(luminance)/count
    lum_std=(sum((v-lum_mean)**2 for v in luminance)/count)**0.5
    horizontal=[]; vertical=[]
    for y in range(height):
        for x in range(width):
            here=luminance[y*width+x]
            if x+1<width: horizontal.append(abs(here-luminance[y*width+x+1]))
            if y+1<height: vertical.append(abs(here-luminance[(y+1)*width+x]))
    edge_values=horizontal+vertical
    edge_mean=sum(edge_values)/len(edge_values) if edge_values else 0.0
    edge_fraction=sum(v>0.08 for v in edge_values)/len(edge_values) if edge_values else 0.0
    return means + [v**0.5 for v in variances] + [lum_mean,lum_std,edge_mean,edge_fraction,
            float(width),float(height)]

def sha256_file(file_path, chunk_size=1024*1024):
    """Stream a local media file into SHA-256 without loading it all into RAM."""
    path=Path(file_path)
    if not path.is_file(): raise PipelineBlocked("media_file_not_found_for_hash")
    digest=hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(chunk_size),b""): digest.update(chunk)
    return digest.hexdigest()

def inspect_video_metadata(video_path, *, capture_factory=None):
    """Read codec/dimension/FPS metadata through optional OpenCV."""
    path=Path(video_path)
    if not path.is_file(): raise PipelineBlocked("video_file_not_found")
    if capture_factory is None:
        try: import cv2
        except ImportError as exc: raise PipelineBlocked("opencv_python_headless_required_for_video_metadata") from exc
        capture_factory=cv2.VideoCapture
    capture=capture_factory(str(path))
    try:
        if hasattr(capture,"isOpened") and not capture.isOpened():
            raise PipelineBlocked("video_decoder_could_not_open_file")
        def prop(key):
            try: return float(capture.get(key))
            except Exception: return 0.0
        fourcc=int(prop(6))
        codec="".join(chr((fourcc >> (8*i)) & 0xff) for i in range(4)).replace(chr(0),"")
        return {"container_path":str(path),"source_sha256":sha256_file(path),
                "fps":prop(5),"frame_count":int(prop(7)),"width":int(prop(3)),
                "height":int(prop(4)),"codec_fourcc":codec or "unknown"}
    finally:
        if hasattr(capture,"release"): capture.release()

def load_image_and_mask(image_path, mask_path):
    """Load local image/mask arrays with optional OpenCV and return verified hashes."""
    try: import cv2
    except ImportError as exc: raise PipelineBlocked("opencv_python_headless_required_for_image_mask_read") from exc
    image_path=Path(image_path); mask_path=Path(mask_path)
    if not image_path.is_file() or not mask_path.is_file():
        raise PipelineBlocked("image_or_mask_file_not_found")
    image=cv2.imread(str(image_path),cv2.IMREAD_COLOR)
    mask=cv2.imread(str(mask_path),cv2.IMREAD_UNCHANGED)
    if image is None or mask is None: raise PipelineBlocked("opencv_could_not_decode_image_or_mask")
    return {"image":image,"mask":mask,"image_sha256":sha256_file(image_path),
            "mask_sha256":sha256_file(mask_path)}

def decode_video_frames(video_path, *, sample_interval_ms=500, max_frames=1000,
                        capture_factory=None):
    """Decode locally accessible video using optional OpenCV; no silent fallback."""
    path=Path(video_path)
    if not path.is_file(): raise PipelineBlocked("video_file_not_found")
    if sample_interval_ms<=0 or max_frames<=0: raise PipelineBlocked("positive_sampling_interval_and_frame_limit_required")
    if capture_factory is None:
        try:
            import cv2
        except ImportError as exc:
            raise PipelineBlocked("opencv_python_headless_required_for_raw_video_decode") from exc
        capture_factory=cv2.VideoCapture
    capture=capture_factory(str(path))
    if hasattr(capture,"isOpened") and not capture.isOpened():
        capture.release()
        raise PipelineBlocked("video_decoder_could_not_open_file")
    frames=[]; next_sample=0.0; frame_index=0
    try:
        while len(frames)<max_frames:
            ok,frame=capture.read()
            if not ok: break
            timestamp=None
            # OpenCV CAP_PROP_POS_MSEC numeric constant is 0 in common bindings.
            if hasattr(capture,"get"):
                try: timestamp=float(capture.get(0))
                except Exception: timestamp=None
            if timestamp is None or timestamp<0:
                fps=float(capture.get(5)) if hasattr(capture,"get") else 0.0
                timestamp=(frame_index*1000.0/fps) if fps>0 else float(frame_index*sample_interval_ms)
            if timestamp+1e-6>=next_sample:
                frames.append({"timestamp_ms":timestamp,"frame_index":frame_index,
                               "frame_features":extract_frame_features(frame)})
                next_sample=timestamp+sample_interval_ms
            frame_index+=1
    finally:
        if hasattr(capture,"release"): capture.release()
    if not frames: raise PipelineBlocked("video_decode_returned_no_sampled_frames")
    if any(frames[i]["timestamp_ms"]<=frames[i-1]["timestamp_ms"] for i in range(1,len(frames))):
        raise PipelineBlocked("decoded_video_timestamps_not_strictly_increasing")
    return frames

def build_video_clip_records(video_id, decoded_frames, annotations, *, clip_frames=4,
                             codec_provenance, source_sha256):
    """Aggregate contiguous frame features; labels must come from reviewed annotations."""
    if clip_frames<1: raise PipelineBlocked("clip_frames_must_be_positive")
    if not codec_provenance: raise PipelineBlocked("video_codec_provenance_required")
    if not source_sha256 or len(source_sha256)!=64 or any(ch not in "0123456789abcdefABCDEF" for ch in source_sha256): raise PipelineBlocked("source_sha256_required")
    if any(float(decoded_frames[i]["timestamp_ms"])<=float(decoded_frames[i-1]["timestamp_ms"]) for i in range(1,len(decoded_frames))):
        raise PipelineBlocked("video_frame_timestamps_not_strictly_increasing")
    ann=sorted(annotations,key=lambda x:float(x["start_ms"]))
    if any(not a.get("label") or float(a["end_ms"])<=float(a["start_ms"]) for a in ann):
        raise PipelineBlocked("video_annotation_requires_label_and_positive_interval")
    records=[]
    for start in range(0,len(decoded_frames),clip_frames):
        group=decoded_frames[start:start+clip_frames]
        if len(group)<clip_frames: continue
        midpoint=(float(group[0]["timestamp_ms"])+float(group[-1]["timestamp_ms"]))/2
        matches=[a for a in ann if float(a["start_ms"])<=midpoint<float(a["end_ms"])]
        if len(matches)!=1: continue
        vectors=[_numeric_vector(x["frame_features"]) for x in group]
        if any(len(v)!=len(vectors[0]) for v in vectors): raise PipelineBlocked("video_frame_feature_dimension_mismatch")
        features=[sum(v[j] for v in vectors)/len(vectors) for j in range(len(vectors[0]))]
        records.append({"clip_features":features,"label":matches[0]["label"],
                        "video_id":video_id,"clip_start_ms":float(group[0]["timestamp_ms"]),
                        "clip_end_ms":float(group[-1]["timestamp_ms"]),
                        "clip_sampling":True,"timestamp_preservation":True,
                        "codec_provenance":codec_provenance,"source_sha256":source_sha256,
                        "real_or_synthetic":"REAL_CAPTURE"})
    if not records: raise PipelineBlocked("no_video_clips_matched_reviewed_annotations")
    return records

def _numeric_vector(values):
    if not isinstance(values,(list,tuple)) or not values: raise PipelineBlocked("nonempty_feature_vector_required")
    try: out=[float(v) for v in values]
    except (TypeError,ValueError) as exc: raise PipelineBlocked("numeric_feature_vector_required") from exc
    if any(v!=v or abs(v)==float("inf") for v in out): raise PipelineBlocked("finite_features_required")
    return out

def _to_nested(image):
    if hasattr(image,"tolist"): image=image.tolist()
    if not isinstance(image,(list,tuple)) or not image: raise PipelineBlocked("image_or_mask_empty")
    return [row.tolist() if hasattr(row,"tolist") else row for row in image]

def build_segmentation_pixel_records(image, mask, *, class_map_version,
                                     annotation_qc, image_sha256, mask_sha256,
                                     sample_stride=1):
    """Pair sampled image-pixel features with supplied, reviewed integer mask labels."""
    image=_to_nested(image); mask=_to_nested(mask)
    if len(image)!=len(mask) or any(len(a)!=len(b) for a,b in zip(image,mask)):
        raise PipelineBlocked("image_mask_dimensions_mismatch")
    if not class_map_version or annotation_qc not in {"single_review","adjudicated"}:
        raise PipelineBlocked("reviewed_mask_and_versioned_class_map_required")
    if sample_stride<1: raise PipelineBlocked("sample_stride_must_be_positive")
    if len(image_sha256)!=64 or len(mask_sha256)!=64: raise PipelineBlocked("image_and_mask_sha256_required")
    features=[]; labels=[]
    for y in range(0,len(image),sample_stride):
        for x in range(0,len(image[y]),sample_stride):
            pixel=image[y][x]
            if isinstance(pixel,(list,tuple)): values=list(pixel)
            else: values=[pixel]
            values=(values*3)[:3]
            features.append([max(0.0,min(255.0,float(v)))/255.0 for v in values])
            label=mask[y][x]
            if isinstance(label,(list,tuple)): label=label[0]
            numeric_label=float(label)
            if not numeric_label.is_integer(): raise PipelineBlocked("segmentation_mask_labels_must_be_integers")
            labels.append(int(numeric_label))
    if not features: raise PipelineBlocked("no_segmentation_pixels_sampled")
    return {"pixel_features":features,"mask_labels":labels,
            "semantic_or_instance_masks":True,"class_map_version":class_map_version,
            "annotation_qc":annotation_qc,"image_sha256":image_sha256,
            "mask_sha256":mask_sha256,"real_or_synthetic":"REAL_CAPTURE"}

def build_temporal_window_records(frame_records, future_annotations, *, window_size=4,
                                  horizon_frames=1, sequence_id, grouped_split,
                                  source_sha256):
    """Build causal windows; future labels are joined only from reviewed sidecar labels."""
    if window_size<1 or horizon_frames<1: raise PipelineBlocked("positive_window_and_horizon_required")
    if not sequence_id or grouped_split not in {"train","validation","test"}:
        raise PipelineBlocked("sequence_id_and_grouped_split_required")
    if len(source_sha256)!=64 or any(ch not in "0123456789abcdefABCDEF" for ch in source_sha256): raise PipelineBlocked("source_sha256_required")
    frames=sorted(frame_records,key=lambda r:float(r["timestamp_ms"]))
    if any(float(frames[i]["timestamp_ms"])<=float(frames[i-1]["timestamp_ms"]) for i in range(1,len(frames))):
        raise PipelineBlocked("temporal_input_timestamps_not_strictly_increasing")
    labels={}
    for annotation in future_annotations:
        stamp=float(annotation["timestamp_ms"])
        if stamp in labels or annotation.get("label") in (None,""):
            raise PipelineBlocked("future_annotations_require_unique_timestamps_and_labels")
        labels[stamp]=annotation["label"]
    records=[]
    for end in range(window_size-1,len(frames)-horizon_frames):
        start=end-window_size+1; target_index=end+horizon_frames
        target_time=float(frames[target_index]["timestamp_ms"])
        if target_time not in labels: continue
        vectors=[_numeric_vector(frames[i]["frame_features"]) for i in range(start,end+1)]
        dimension=len(vectors[0])
        if any(len(v)!=dimension for v in vectors): raise PipelineBlocked("temporal_feature_dimension_mismatch")
        # Causal aggregate: mean, last observation, and first-to-last delta.
        mean=[sum(v[j] for v in vectors)/len(vectors) for j in range(dimension)]
        delta=[vectors[-1][j]-vectors[0][j] for j in range(dimension)]
        records.append({"window_features":mean+vectors[-1]+delta,"future_label":labels[target_time],
                        "sequence_id":sequence_id,"window_start_ms":float(frames[start]["timestamp_ms"]),
                        "window_end_ms":float(frames[end]["timestamp_ms"]),"target_timestamp_ms":target_time,
                        "causal_windowing":True,"grouped_sequence_split":True,
                        "future_target_isolation":True,"split":grouped_split,
                        "source_sha256":source_sha256,"real_or_synthetic":"REAL_CAPTURE"})
    if not records: raise PipelineBlocked("no_temporal_windows_with_future_annotations")
    return records


def assign_grouped_splits(records, *, group_key, seed="pui89-split-v1",
                          train_ratio=0.70, validation_ratio=0.15, test_ratio=0.15):
    """Assign whole videos/scenes/sequences to splits; never split adjacent frames across sets."""
    ratios=(float(train_ratio),float(validation_ratio),float(test_ratio))
    if any(r<=0 for r in ratios) or abs(sum(ratios)-1.0)>1e-8:
        raise PipelineBlocked("split_ratios_must_be_positive_and_sum_to_one")
    if not group_key or not seed: raise PipelineBlocked("group_key_and_seed_required")
    groups={}
    for index,row in enumerate(records):
        group=row.get(group_key)
        if group in (None,""): raise PipelineBlocked(f"record_{index}:group_id_missing:{group_key}")
        groups.setdefault(str(group),[]).append(index)
    names=sorted(groups,key=lambda g:hashlib.sha256((str(seed)+"|"+g).encode("utf-8")).hexdigest())
    if len(names)<3: raise PipelineBlocked("at_least_three_independent_groups_required_for_train_validation_test")
    total=len(names)
    raw=[r*total for r in ratios]
    counts=[max(1,int(v)) for v in raw]
    while sum(counts)>total:
        candidates=[i for i in range(3) if counts[i]>1]
        if not candidates: raise PipelineBlocked("cannot_allocate_grouped_splits")
        index=max(candidates,key=lambda i:counts[i]-raw[i])
        counts[index]-=1
    while sum(counts)<total:
        index=max(range(3),key=lambda i:raw[i]-counts[i])
        counts[index]+=1
    assignments={}
    cursor=0
    for split,count in zip(("train","validation","test"),counts):
        for group in names[cursor:cursor+count]: assignments[group]=split
        cursor+=count
    output=[]
    for row in records:
        group=str(row[group_key]); updated=dict(row)
        updated["group_id"]=group; updated["split"]=assignments[group]
        if group_key=="sequence_id": updated["grouped_sequence_split"]=True
        output.append(updated)
    audit_grouped_splits(output,group_key=group_key)
    return output

def audit_grouped_splits(records, *, group_key="group_id"):
    """Fail if any group crosses train/validation/test or any split is empty."""
    observed={}
    counts={name:0 for name in ("train","validation","test")}
    for index,row in enumerate(records):
        split=row.get("split"); group=row.get(group_key,row.get("group_id"))
        if split not in counts or group in (None,""):
            raise PipelineBlocked(f"split_audit_invalid_record:{index}")
        counts[split]+=1
        previous=observed.setdefault(str(group),split)
        if previous!=split: raise PipelineBlocked(f"group_leakage_detected:{group}")
    if any(value==0 for value in counts.values()): raise PipelineBlocked("one_or_more_splits_empty")
    return {"status":"PASS","group_count":len(observed),"record_counts":counts,
            "grouped_by":group_key}
