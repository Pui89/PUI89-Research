# PUI89 Multi-Mode Daily Model Discovery & Novelty Watcher v0.3

**Status: IMPLEMENTED (code/docs/tests authored); execution and live API results NOT YET VERIFIED.**
**Scope: all 11 canonical active topics.**
**Operating mode: manual on-demand. No scheduler, GitHub Actions, model download or training is enabled.**

## Purpose

Discover relevant, recently updated Hugging Face model repositories separately for each canonical PUI89 research topic. Route each result into a claim-level collision and rights-review queue so relevant prior methods are found before PUI89 commits to a research design.

The exact topic IDs, product mappings and titles are mirrored from the canonical registry dated 2026-12-17. The registry remains the naming authority. AI NOMAD N01 is the sole active NOMAD topic; no N02 is included.

## Discovery modes

- `all` (default): global latest model updates + perception + action + tiny/edge + robotics + multimodal + 3D/vision + all 11 PUI89 topics.
- `latest`: broad global latest-updated model feed.
- `perception`: vision, detection, segmentation, depth, 3D, audio, pose and scene understanding.
- `action`: robot policies, VLA, manipulation, navigation, planning, control and reinforcement learning.
- `tiny`: compact, mobile, embedded, quantized, distilled and low-footprint model candidates.
- `robotics`: robot learning, ROS-related, quadruped, locomotion, grasping, sim-to-real and embodied intelligence.
- `multimodal`, `vision3d`, `edge`: focused supplementary discovery lenses.
- `topics`: the original 11-topic targeted search only.

Tiny-model status is heuristic. Where Hugging Face metadata exposes parameter counts, the watcher records them; otherwise names/tags may flag a candidate. Verify actual parameter count, memory, latency and hardware compatibility before treating a model as tiny.

## Run

Scan all 11 topics:

```bash
python research_tools/novelty_watch.py --mode all --out artifacts/novelty-watch
```

Scan selected topics:

```bash
python research_tools/novelty_watch.py --topic H02 --topic N01 --out artifacts/novelty-watch
```

Python 3.9+; standard library only; network access to the public Hugging Face Models API required. The default `all` mode combines a global latest-updated feed, broad discovery categories and the 11-topic search. Use `--mode topics` for topic-only scanning and `--limit` to set the maximum result count per query (1–1000).

## Outputs

- Timestamped JSON discovery report.
- `latest.json` with topic-grouped and discovery-mode-grouped results, tiny-model candidate list and review queue.
- `model_first_seen.json` recording first observation by this local watcher.
- `claim_collision_review_queue.csv`, a human-editable queue with fields for source paper/patent, evidence location, method/GT/evaluation overlap, rights, provenance and reviewer decision.

Each model starts with `collision_status=NOT_ASSESSED` and `rights_status=NOT_ASSESSED`. The script never assigns a novelty PASS or approves a model. Models are deduplicated by repository ID while retaining all matched categories and PUI89 topic links.

## Required claim-level review

For each result:
1. Pin the model repository revision and inspect its model card.
2. Locate the associated paper, preprint, technical report or cited method.
3. Compare the research question, task definition, method, assumptions, sensor/fault model, automatic ground truth, data, baselines, metrics and claimed contribution.
4. Record direct evidence and exact paper sections/pages or patent claims.
5. Check code and weights licences separately, including commercial use, modification, redistribution and training/reuse permissions.
6. Verify provenance and PUI89 restrictions on non-media technology origin/control.
7. Decide DUPLICATE, HIGH_COLLISION, DISTINCT_CANDIDATE or HOLD with a written rationale. DISTINCT_CANDIDATE is not a novelty guarantee and requires broader literature/patent review.

A model update is not necessarily a new model release; a new model is not necessarily a new research contribution. Hugging Face search is not a substitute for systematic literature databases or patent review.

## Manual daily operation

This version is not running continuously. To check daily, run the command once per day on a computer with internet access and preserve the same output directory so first-seen history persists. Do not reset `model_first_seen.json` between runs.

No GitHub Actions workflow or cloud scheduler is configured, consistent with PUI89's current zero-cost and Actions-quota constraints. OS-level scheduling can be documented separately if explicitly approved.

## Safeguards and limits

- Metadata-only: no weights, datasets or third-party code downloaded or executed.
- Search results depend on terms, API ranking, tags and model-card completeness. Global latest mode is capped by the requested result limit; no search feed guarantees exhaustive Hub coverage.
- `lastModified` can represent a documentation edit, not model publication.
- First-seen means first observed by this local watcher, not global release date.
- A model can reveal prior art, but novelty must be judged at the research-claim level.
- No automated legal opinion, patentability finding, rights approval or novelty clearance.
- All 11 topics remain subject to their existing G1 HOLD status until systematic, evidence-backed review.

## Verification record

- Source: `research_tools/novelty_watch.py`
- Tests: `tests/test_novelty_watch.py`
- Tests executed: NOT YET VERIFIED.
- Live Hugging Face API scan: NOT YET VERIFIED.
- Daily scheduler: NOT CONFIGURED.
- Downloads/training: NOT PERFORMED.
