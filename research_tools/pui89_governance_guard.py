#!/usr/bin/env python3
"""Offline PUI89 governance preflight. Python standard library only."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

REGISTRY = Path("docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md")
IDS = {"C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02"}
SUFFIXES = {".md",".mdx",".html",".htm",".py",".json",".yml",".yaml",".toml",".txt",".csv"}
SKIP = {".git",".venv","venv","__pycache__","node_modules","build","dist"}
ROW = re.compile(r"^\|\s*(C01|C02|S01|S02|H01|H02|N01|N02|V01|V02|M01|M02)\s*\|(.+)\|$")
LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)|(?:href|src)=['\"]([^'\"]+)['\"]", re.I)
STAGES = ["PROPOSED","DISCOVERED","SCREENED","APPROVED","IMPLEMENTED","TRAINED","TESTED","VALIDATED"]

def files(root):
    for p in root.rglob("*"):
        if p.is_file() and p.suffix.lower() in SUFFIXES and not any(x in SKIP for x in p.relative_to(root).parts):
            yield p

def table_contract(lines, row_index):
    """Return whether a topic row declares a product and/or canonical-title column.

    Display-focus tables (for example, Candidate lead / Research focus) may
    use shortened descriptions. Only enforce exact title equality when the
    header explicitly says Canonical title.
    """
    for index in range(row_index - 1, max(-1, row_index - 32), -1):
        raw = lines[index].strip()
        if not raw.startswith("|"):
            break
        header_cells = [cell.strip().lower() for cell in raw.strip("|").split("|")]
        if not header_cells or all(re.fullmatch(r":?-{3,}:?", cell) for cell in header_cells):
            continue
        first = header_cells[0].replace("_", " ").strip()
        if first in IDS:
            continue
        if first in {"id", "topic", "topic id", "research topic"}:
            product_column = len(header_cells) >= 2 and header_cells[1] in {"product", "product name", "canonical product"}
            title_column = (
                len(header_cells) >= 3
                and "canonical" in header_cells[2]
                and "title" in header_cells[2]
            )
            return product_column, title_column
        break
    return False, False


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path.cwd())
    ap.add_argument("--evidence", type=Path)
    ap.add_argument("--dataset-manifest", type=Path)
    ap.add_argument("--skip-links", action="store_true")
    a = ap.parse_args(argv)
    root = a.root.resolve()
    reg = root / REGISTRY
    if not reg.is_file():
        packaged_registry = root / "source_evidence" / REGISTRY
        if packaged_registry.is_file():
            reg = packaged_registry
    errors = []
    if not root.is_dir():
        print("FAIL: repository root is not a directory"); return 2
    if not reg.is_file():
        print("FAIL: canonical registry missing"); return 1
    topics = {}
    for n,line in enumerate(reg.read_text(encoding="utf-8").splitlines(),1):
        m = ROW.match(line)
        if m:
            cells = [x.strip() for x in m.group(2).split("|")]
            if len(cells) < 2: errors.append(f"{reg}:{n}: malformed topic row"); continue
            if m.group(1) in topics: errors.append(f"{reg}:{n}: duplicate ID {m.group(1)}")
            topics[m.group(1)] = {"product":cells[0],"title":cells[1],"boundary":cells[4] if len(cells)>4 else ""}
    if set(topics) != IDS: errors.append(f"Registry ID mismatch; missing={sorted(IDS-set(topics))}; unexpected={sorted(set(topics)-IDS)}")
    if len(topics) != 12: errors.append(f"Expected 12 unique topic rows, found {len(topics)}")
    for p in files(root):
        try: lines = p.read_text(encoding="utf-8").splitlines()
        except (UnicodeError,OSError): continue
        if p.suffix.lower() in {".md", ".mdx", ".html", ".htm"}:
            for index, line in enumerate(lines):
                m = ROW.match(line)
                if not m or m.group(1) not in topics:
                    continue
                cells = [x.strip() for x in m.group(2).split("|")]
                check_product, check_title = table_contract(lines, index)
                # Headerless compact rows are ambiguous. If the first data cell
                # exactly matches the canonical product, treat the next cell as
                # a title assertion and enforce the canonical title.
                if not check_product and not check_title and len(cells) >= 2:
                    check_title = cells[0] == topics[m.group(1)]["product"]
                if check_product and cells and cells[0] != topics[m.group(1)]["product"]:
                    errors.append(f"{p.relative_to(root)}:{index + 1}: {m.group(1)} product mismatch")
                if check_title and len(cells) >= 2 and cells[1] != topics[m.group(1)]["title"]:
                    errors.append(f"{p.relative_to(root)}:{index + 1}: {m.group(1)} title mismatch")
        if not a.skip_links and p.suffix.lower() in {".md",".mdx",".html",".htm"}:
            content="\n".join(lines)
            for m in LINK.finditer(content):
                target=(m.group(1) or m.group(2) or "").strip().split()[0].strip("<>")
                if not target or target.startswith(("http://","https://","mailto:","tel:","data:")): continue
                target=target.split("#",1)[0].split("?",1)[0]
                if not target: continue
                candidate=(p.parent/target).resolve()
                try: candidate.relative_to(root)
                except ValueError: errors.append(f"{p.relative_to(root)}: link escapes repo root: {target}"); continue
                if not candidate.exists(): errors.append(f"{p.relative_to(root)}: broken local link: {target}")
    if a.evidence:
        try: e=json.loads(a.evidence.read_text(encoding="utf-8"))
        except Exception as ex: errors.append(f"Evidence JSON unreadable: {ex}"); e={}
        if e:
            stage=e.get("stage")
            if e.get("topic_id") not in topics: errors.append("Evidence has unknown topic_id")
            if stage not in STAGES: errors.append("Evidence has invalid stage")
            else:
                idx=STAGES.index(stage)
                if idx>=4 and not e.get("artifact_refs"): errors.append(f"{stage} requires artifact_refs")
                if idx>=6 and not (e.get("test_command") and e.get("test_result")): errors.append(f"{stage} requires test_command and test_result")
                if stage=="VALIDATED" and not e.get("independent_validation_ref"): errors.append("VALIDATED requires independent_validation_ref")
                if idx>=3 and not e.get("approval_or_gate_ref"): errors.append(f"{stage} requires approval_or_gate_ref")
            if e.get("claim_status")=="NOVELTY_PASS" and not (e.get("claim_level_patent_review_ref") and e.get("claim_level_literature_review_ref")):
                errors.append("NOVELTY_PASS requires both claim-level patent and literature review evidence")
            if e.get("claim_status")=="NOVELTY_PASS" and not e.get("approval_or_gate_ref"):
                errors.append("NOVELTY_PASS also requires an approved governance gate reference")
            if e.get("topic_id")=="N02" and e.get("claim_status")=="NOVELTY_PASS" and "Novelty HOLD" in topics.get("N02",{}).get("boundary",""):
                errors.append("N02 registry boundary still states Novelty HOLD; update the registry through approved change control before claiming Novelty PASS")
    if a.dataset_manifest:
        try: d=json.loads(a.dataset_manifest.read_text(encoding="utf-8"))
        except Exception as ex: errors.append(f"Dataset JSON unreadable: {ex}"); d={}
        assets=d if isinstance(d,list) else d.get("assets",[]) if isinstance(d,dict) else []
        if not assets: errors.append("Dataset manifest must contain a non-empty assets array")
        for i,x in enumerate(assets):
            if not isinstance(x,dict): errors.append(f"asset[{i}] must be an object"); continue
            for key in ("asset_id","source_url","provenance","licence_id","rights_evidence_url","sha256","commercial_use","ai_training","privacy_review","rights_status"):
                if key not in x or x[key] in (None,"",False): errors.append(f"asset[{i}] missing/false {key}")
            if not re.fullmatch(r"[0-9a-fA-F]{64}",str(x.get("sha256",""))): errors.append(f"asset[{i}] invalid SHA-256")
            for key in ("commercial_use","ai_training"):
                if x.get(key) is not True: errors.append(f"asset[{i}] {key} must be explicitly approved")
            if x.get("privacy_review") not in ("PASS","NOT_APPLICABLE_WITH_REASON"): errors.append(f"asset[{i}] privacy review not passed")
            if x.get("privacy_review")=="NOT_APPLICABLE_WITH_REASON" and not x.get("privacy_review_reason"):
                errors.append(f"asset[{i}] requires privacy_review_reason")
            if x.get("rights_status")!="APPROVED": errors.append(f"asset[{i}] rights not approved")
            if x.get("file_path"):
                local_file=(a.dataset_manifest.resolve().parent / x["file_path"]).resolve()
                try: local_file.relative_to(root)
                except ValueError: errors.append(f"asset[{i}] file_path escapes repository root"); local_file=None
                if local_file is not None:
                    if not local_file.is_file(): errors.append(f"asset[{i}] file_path does not exist")
                    elif hashlib.sha256(local_file.read_bytes()).hexdigest().lower()!=str(x.get("sha256","")).lower():
                        errors.append(f"asset[{i}] SHA-256 does not match file bytes")
            restricted_types=("hardware","component","sensor","robotics","compute","compute_infrastructure","model","ai_model","model_weights","cloud","infrastructure","platform","platform_dependency")
            if x.get("asset_type") in restricted_types and (
                x.get("china_origin_or_control") is not False
                or x.get("source_control_status") in ("CHINA_CONTROLLED","UNKNOWN")
            ):
                errors.append(f"asset[{i}] restricted technology origin/control must explicitly pass")
            # Data/media are not rejected solely because their source is China-origin,
            # China-controlled, or not yet classified. All file-level rights and privacy
            # gates above remain mandatory.
    if errors:
        print(f"PUI89 GOVERNANCE GUARD: FAIL ({len(errors)} finding(s))")
        for x in errors: print("- "+x)
        return 1
    print(f"PUI89 GOVERNANCE GUARD: PASS; {len(topics)} canonical topic IDs")
    print("Structural checks only; not legal, novelty, scientific or physical validation.")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
