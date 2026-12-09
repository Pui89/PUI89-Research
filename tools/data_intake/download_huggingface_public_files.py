#!/usr/bin/env python3
"""Download selected public Hugging Face dataset files with checks and a provenance receipt.

This downloads files to local storage only. It does not push binary datasets to GitHub,
approve training, or bypass gated access. Review dataset terms and selected file paths first.
"""
from __future__ import annotations
import argparse, hashlib, json, os, pathlib, sys, time, urllib.error, urllib.parse, urllib.request

USER_AGENT = "PUI89-DataIntake/1.0 (public dataset acquisition)"
def request(url: str, timeout: int = 60):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    return urllib.request.urlopen(req, timeout=timeout)

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo", required=True, help="dataset repo, e.g. unileon-robotics/Veridis")
    p.add_argument("--revision", default="main")
    p.add_argument("--file", action="append", required=True, help="Exact repository path; repeat to select files")
    p.add_argument("--out", default="data/quarantine/huggingface")
    p.add_argument("--max-file-gb", type=float, default=8.0)
    p.add_argument("--retries", type=int, default=3)
    args = p.parse_args()
    repo = args.repo.strip("/")
    if len(repo.split("/")) != 2 or any(x in repo for x in ("..", "?", "#")):
        p.error("repo must be owner/name")
    root = pathlib.Path(args.out).resolve()
    root.mkdir(parents=True, exist_ok=True)
    files = []
    for rel in args.file:
        path = pathlib.PurePosixPath(rel)
        if path.is_absolute() or ".." in path.parts or not path.parts:
            p.error(f"unsafe repository path: {rel}")
        encoded = urllib.parse.quote(rel, safe="/")
        api = f"https://huggingface.co/api/datasets/{repo}/tree/{urllib.parse.quote(args.revision, safe='')}?recursive=true&expand=true"
        with request(api) as r:
            tree = json.load(r)
        match = next((x for x in tree if x.get("path") == rel and x.get("type") == "file"), None)
        if not match:
            p.error(f"file not found in public tree: {rel}")
        size = int(match.get("size", 0))
        if size <= 0 or size > args.max_file_gb * 1024**3:
            p.error(f"file size {size} exceeds allowed range for {rel}")
        target = root.joinpath(*path.parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        url = f"https://huggingface.co/datasets/{repo}/resolve/{urllib.parse.quote(args.revision, safe='')}/{encoded}"
        expected = (match.get("lfs") or {}).get("oid", "")
        if expected.startswith("sha256:"):
            expected = expected.split(":", 1)[1]
        last = None
        for attempt in range(args.retries):
            try:
                h = hashlib.sha256()
                written = 0
                tmp = target.with_suffix(target.suffix + ".part")
                with request(url, timeout=180) as response, open(tmp, "wb") as out:
                    while True:
                        chunk = response.read(1024 * 1024)
                        if not chunk: break
                        written += len(chunk)
                        if written > size or written > args.max_file_gb * 1024**3:
                            raise ValueError("download exceeded declared/allowed size")
                        out.write(chunk); h.update(chunk)
                if written != size:
                    raise ValueError(f"size mismatch: expected {size}, got {written}")
                digest = h.hexdigest()
                if expected and digest.lower() != expected.lower():
                    raise ValueError("SHA-256 mismatch against Hugging Face LFS object")
                os.replace(tmp, target)
                files.append({"path": rel, "bytes": written, "sha256": digest, "source_url": url,
                              "hf_lfs_sha256_verified": bool(expected)})
                last = None
                break
            except Exception as exc:
                last = exc
                try: tmp.unlink(missing_ok=True)
                except Exception: pass
                if attempt + 1 < args.retries: time.sleep(2 ** attempt)
        if last:
            print(f"FAILED {rel}: {last}", file=sys.stderr)
            return 2
    receipt = {
        "dataset_repo": repo, "revision": args.revision, "downloaded_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "status": "DOWNLOADED_NOT_CLEARED", "files": files,
        "rights_reviewed": False, "commercial_ml_cleared": False,
        "asset_provenance_reviewed": False, "privacy_reviewed": False, "training_approved": False
    }
    receipt_path = root / "download_receipt.json"
    receipt_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(f"Downloaded {len(files)} file(s); receipt: {receipt_path}")
    print("This is not a rights clearance or training approval.")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
