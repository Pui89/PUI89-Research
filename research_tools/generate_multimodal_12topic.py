#!/usr/bin/env python3
"""Generate owner-scoped RGB, video-frame, 3D mesh and sensor artifacts for 12 topics."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pui89_core.multimodal_synthetic import generate_portfolio

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--count", type=int, default=2, help="scenes per topic")
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--workers", type=int, default=12)
    parser.add_argument("--frames-per-scene", type=int, default=4)
    parser.add_argument("--encode-video", action="store_true", help="use local ffmpeg if installed; never downloads it")
    args = parser.parse_args()
    try:
        manifest = generate_portfolio(args.output_dir, args.count, args.seed, args.workers,
                                      args.frames_per_scene, args.encode_video)
    except (OSError, ValueError, RuntimeError) as exc:
        print(json.dumps({"status":"HOLD","error":str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps({"status":"GENERATED_SYNTHETIC_ARTIFACTS",
        "products":manifest["product_count"], "topics":manifest["topic_count"],
        "workstreams":manifest["workstream_count"], "scenes_per_topic":args.count,
        "workers":manifest["execution"]["workers"],
        "video_encoding":manifest["video_encoding"],
        "manifest":str(args.output_dir / "multimodal_manifest.json"),
        "training":"NOT_PERFORMED","physical_validation":"NOT_PERFORMED"}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
