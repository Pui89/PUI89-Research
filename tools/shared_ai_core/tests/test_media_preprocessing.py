import tempfile
import unittest
from pathlib import Path
from tools.shared_ai_core.media_preprocessing import (
    extract_frame_features, decode_video_frames, build_video_clip_records,
    build_segmentation_pixel_records, build_temporal_window_records,
)
from tools.shared_ai_core.pipeline_contracts import PipelineBlocked

SHA="a"*64
FRAME0=[[[0,0,0],[10,10,10]],[[20,20,20],[30,30,30]]]
FRAME1=[[[5,5,5],[15,15,15]],[[25,25,25],[35,35,35]]]

class FakeCapture:
    def __init__(self,path): self.frames=[FRAME0,FRAME1,FRAME0,FRAME1]; self.i=0
    def isOpened(self): return True
    def read(self):
        if self.i>=len(self.frames): return False,None
        frame=self.frames[self.i]; self.i+=1; return True,frame
    def get(self,prop):
        if prop==0: return float((self.i-1)*500)
        if prop==5: return 2.0
        return 0.0
    def release(self): pass

class MediaPreprocessingTests(unittest.TestCase):
    def test_frame_feature_extractor_is_deterministic(self):
        a=extract_frame_features(FRAME0); b=extract_frame_features(FRAME0)
        self.assertEqual(a,b); self.assertEqual(len(a),12)

    def test_sha256_streams_local_media_file(self):
        from tools.shared_ai_core.media_preprocessing import sha256_file
        import hashlib
        with tempfile.NamedTemporaryFile() as f:
            f.write(b"pui89-test-media"); f.flush()
            self.assertEqual(sha256_file(f.name),hashlib.sha256(b"pui89-test-media").hexdigest())

    def test_video_decoder_samples_local_file(self):
        with tempfile.NamedTemporaryFile() as f:
            frames=decode_video_frames(f.name,sample_interval_ms=500,capture_factory=FakeCapture)
        self.assertEqual(len(frames),4)
        self.assertEqual(frames[1]["timestamp_ms"],500.0)

    def test_video_clip_records_require_reviewed_time_annotations(self):
        decoded=[{"timestamp_ms":0,"frame_features":[0,0]},
                 {"timestamp_ms":100,"frame_features":[1,1]}]
        rows=build_video_clip_records("vid-1",decoded,
            [{"start_ms":0,"end_ms":101,"label":"safe"}],clip_frames=2,
            codec_provenance="test-fixture",source_sha256=SHA)
        self.assertEqual(rows[0]["label"],"safe")
        with self.assertRaises(PipelineBlocked):
            build_video_clip_records("vid-1",decoded,[],clip_frames=2,
                codec_provenance="test-fixture",source_sha256=SHA)

    def test_segmentation_pairs_pixels_to_supplied_mask(self):
        row=build_segmentation_pixel_records(
            [[[0,0,0],[255,255,255]]],[[0,1]],class_map_version="v1",
            annotation_qc="adjudicated",image_sha256=SHA,mask_sha256=SHA)
        self.assertEqual(row["mask_labels"],[0,1])
        self.assertEqual(len(row["pixel_features"]),2)
        with self.assertRaises(PipelineBlocked):
            build_segmentation_pixel_records([[[0,0,0]]],[[0,1]],
                class_map_version="v1",annotation_qc="adjudicated",
                image_sha256=SHA,mask_sha256=SHA)

    def test_grouped_split_keeps_source_groups_intact(self):
        from tools.shared_ai_core.media_preprocessing import assign_grouped_splits, audit_grouped_splits
        rows=[{"video_id":f"video-{i}","clip":j} for i in range(8) for j in range(2)]
        split=assign_grouped_splits(rows,group_key="video_id",seed="fixed")
        report=audit_grouped_splits(split,group_key="video_id")
        self.assertEqual(report["status"],"PASS")
        mapping={}
        for row in split:
            mapping.setdefault(row["video_id"],set()).add(row["split"])
        self.assertTrue(all(len(value)==1 for value in mapping.values()))
        self.assertEqual({r["split"] for r in split},{"train","validation","test"})

    def test_temporal_windows_use_future_sidecar_labels(self):
        frames=[{"timestamp_ms":i*100,"frame_features":[float(i),float(i+1)]} for i in range(5)]
        rows=build_temporal_window_records(frames,[{"timestamp_ms":400,"label":"slip"}],
            window_size=3,horizon_frames=1,sequence_id="seq-1",
            grouped_split="train",source_sha256=SHA)
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["future_label"],"slip")
        self.assertEqual(rows[0]["window_end_ms"],300.0)
        self.assertEqual(rows[0]["target_timestamp_ms"],400.0)
        self.assertTrue(rows[0]["future_target_isolation"])

if __name__=="__main__": unittest.main()
