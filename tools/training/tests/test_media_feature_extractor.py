import hashlib
import pytest
from tools.training.media_feature_extractor import _safe_asset_path, extract_manifest

def test_asset_path_cannot_escape_data_root(tmp_path):
    outside=tmp_path.parent/"outside.bin"
    outside.write_bytes(b"x")
    with pytest.raises(ValueError,match="escapes"):
        _safe_asset_path(tmp_path,"../outside.bin")

def test_training_gate_blocks_before_media_decode(tmp_path):
    manifest={"files":[{"status":"QUARANTINED_NOT_APPROVED_FOR_TRAINING"}]}
    with pytest.raises(ValueError,match="TRAINING_GATE_BLOCKED"):
        extract_manifest(manifest,tmp_path,"sentinel-topic-01")

def test_sha256_is_checked_before_extraction(tmp_path):
    asset=tmp_path/"sample.png"
    asset.write_bytes(b"not-an-image")
    digest=hashlib.sha256(b"different").hexdigest()
    manifest={
      "rights_reviewed":True,"commercial_ml_cleared":True,
      "asset_provenance_reviewed":True,"privacy_reviewed":True,
      "training_approved":True,"founder_approval":True,
      "annotation_approved":True,"split_approved":True,
      "origin_control_passed":True,"zero_cost_compute_approved":True,
      "files":[{
        "status":"TRAIN-READY","sha256":digest,
        "commercial_use_permission":"verified","training_permission":"verified",
        "privacy_review_status":"passed","provenance_review_status":"verified",
        "control_country":"United States","beneficial_owner_country":"United States",
        "processing_country":"Germany","relative_path":"sample.png","asset_id":"a1",
        "modality":"image","group_id":"g1","split":"train","target":"ripe"
      }]
    }
    with pytest.raises(ValueError,match="SHA256_MISMATCH"):
        extract_manifest(manifest,tmp_path,"coconut-topic-01")
