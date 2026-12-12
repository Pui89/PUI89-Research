# Wave 72 — Real-media acquisition, annotation and CPU baseline workflow

## New verified discovery: LiRAnomaly (INT-065)
- Official record: https://zenodo.org/records/15694846
- Creator affiliation: Bilkent University, Türkiye.
- Modality: 31,642 normal and 5,434 anomalous RGB frames from a Franka EMIKA pick-and-place robot.
- Labels: normal, visual sensor occlusion, grasp failure, gripper malfunction, path obstruction.
- Licence: CC BY 4.0 is explicitly stated by the record README/description.
- Binary hosting: [public Google Drive folder](https://drive.google.com/drive/folders/1LltfOwVVPZj3zg4vVmwnIxaUMDF6Durs?usp=drive_link) linked by the official Zenodo record; the Zenodo record itself contains README and licence metadata only.
- Decision: CONDITIONAL. Record-level rights are promising, but exact external folder inventory, file-level correspondence, sample integrity, privacy and no-login download path must be checked before acquisition. No external folder binaries were acquired in this run.

## Implemented tools
1. `tools/data_intake/zenodo_public_file_acquirer.py`
   - Public Zenodo metadata probe lists exact files and sizes; can select small MP4/JPEG/PNG/ZIP files.
   - Acquisition requires a per-file DOWNLOAD-READY approval JSON, exact Zenodo content URL, rights-holder/licence review, commercial-use permission, technology-exclusion PASS, explicit approver and timestamp.
   - Downloads only from HTTPS Zenodo, no credentials/cookies/bypass; enforces byte limit and official MD5; computes SHA-256; stores provenance sidecar in quarantine.
   - Quarantine does not grant annotation/training rights.

2. `tools/annotation/extract_video_frames_for_cvat.py`
   - Uses local ffprobe/ffmpeg to extract bounded frames, timestamps and hashes.
   - Creates a CVAT-ready frame manifest, not labels. No auto-annotation.

3. `tools/training/train_approved_real_image_baseline.py`
   - CPU-only RGB image classification baseline (16×16 RGB features + logistic regression).
   - Requires human-approved annotations, separate train/validation/test splits, capture-group leakage controls, exact file SHA match, per-file TRAIN-READY records and Founder approval covering each exact asset/subset.
   - Saves model and validation/test metrics with limitations.
   - It is not an object detector, VLM, production model or physical validation.

## Commands
```bash
python -m pip install -r requirements-real-media.txt
python tools/data_intake/zenodo_public_file_acquirer.py probe 14041920 --max-bytes 50000000
python tools/data_intake/zenodo_public_file_acquirer.py acquire --approval approvals/INT-xxx-file-approval.json --quarantine data/quarantine
python tools/annotation/extract_video_frames_for_cvat.py --video data/quarantine/sample.mp4 --output data/annotation/cvat_task --interval 2 --max-frames 120
python tools/training/train_approved_real_image_baseline.py --annotations data/annotation/approved_annotations.csv --rights datasets/intake-manifests/PUI89_PER_FILE_USE_REGISTER_V1.0.jsonl --approval approvals/founder_training_approval.json --model artifacts/model.joblib --metrics reports/metrics.json
```

## Execution status in this ChatGPT run
- Public metadata researched: yes.
- Real binary download: NOT EXECUTED. The current execution environment has no outbound DNS/network access; a direct network probe failed before any transfer. No alternative access-control bypass was attempted.
- Quarantine/checksum/inspection: NOT RUN.
- Human annotation: NOT RUN.
- Real-data train/test/evaluation: BLOCKED; no real file, reviewed annotations, TRAIN-READY subset or exact-subset approval exists.
- Local code tests: see PR body and test report. No GitHub Actions or paid services used.

## Next gates
- Resolve and inventory LiRAnomaly's external Drive folder, or select a small Zenodo MP4 from Dataset for Traffic Evaluation after the probe returns its exact file URL and record licence.
- Download only the exact approved file, verify checksum and provenance, inspect privacy and source-to-file correspondence.
- For LiRAnomaly, preserve sequence/folder ID as capture_group_id; do not split adjacent frames across train/validation/test.
- Obtain human labels/QA and explicit exact-subset Founder approval before training.

## Additional exact-file intake candidate INT-066
- Dataset for Traffic Evaluation, Zenodo record 10.5281/zenodo.14041920.
- Exact file: `video3.mp4`, 9.4 MB, record MD5 `9dae5722a3294b37f4747ffd45c639d3`.
- Record lists the data under CC BY 4.0; MIT applies to code. The individual video is scoped separately from the other videos and software.
- Per-use status: access FREE-ACCESS-ONLY; download DOWNLOAD-READY (public API content URL still needs resolution); annotate/test/train HOLD.
- This is a raw real-world road video candidate, not an annotated or training-ready subset.
- No file has been acquired in this ChatGPT execution because outbound network/DNS is unavailable. The new acquirer probes the public Zenodo API and can download only a Founder-approved exact file, with MD5 verification and SHA-256 provenance.
- INT-066 exact file candidate: [video3.mp4, 9.4 MB](https://zenodo.org/records/14041920), record MD5 `9dae5722a3294b37f4747ffd45c639d3`, CC BY 4.0 data licence. A fail-closed approval template is at `approvals/templates/INT-066-video3-download.template.json`; its status remains HOLD until the exact URL and Founder approval fields are filled.
