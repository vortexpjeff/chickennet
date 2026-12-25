---
license: cc-by-nc-sa-4.0
pipeline_tag: audio-classification
tags:
  - audio-classification
  - bioacoustics
  - perch
  - chickens
  - poultry
  - edge-ai
  - research
  - non-commercial
---

# ChickenNet Research 0.2.0 — Perch 2

A provenance-locked binary `chicken_vocalization_present` specialist head over frozen 1,536-dimensional Google Perch 2 embeddings.

This repository contains only the ChickenNet model family. It shares the frozen Perch 2 feature contract with other field heads and does not use BirdNET logits.

> **Status: public noncommercial research artifact; these exact checked JSON/NPZ bytes are privately deployed as a review-only field head.** A threshold crossing selects audio for human review. It is not a calibrated probability or a confirmed biological observation.

This repository publishes the exact safe runtime bundle currently used by the `chickennet-dev2-field-probe` field head, plus sanitized aggregate provenance and challenge summaries. It contains no source audio, exact training manifest, coordinates, private observation locations, uploader identities, credentials, private paths, or arbitrary Python serialization.

## Release identity

```text
Public release: chickennet-research-0.2.0-perch2
Runtime slug:   chickennet-dev2-field-probe
Bundle ID:      d81cd5aee82176065f79abe4ae19db69f5c52c0ca4818d43fd981bf7781dcc41
Source artifact SHA-256: d1595cc65a484ea963172dcc3c8d4b20e0fb6fbc0771883b40105b77668d6686
Logical dataset hash:    eae3953337fa2014596d5e95f0c63387421366196fed38888a5723da01f33935
Manifest JSONL SHA-256:  afe315fcb4f6f8a096ea45a0cc20c6b86256b868b7f5e5589257aec8a228d1d5
```

The source joblib and exact row-level manifest remain in private scientific custody. The public JSON/NPZ bundle contains only the broad deployed head. `release/training-summary.json` publishes aggregate row, group, rights, split, and label-authority counts plus the exact private-manifest hash.

## Inference contract

| Field | Value |
|---|---|
| Input audio to Perch | 5 seconds, 32 kHz, mono |
| Input to ChickenNet | one 1,536-dimensional Perch 2 embedding |
| Output | uncalibrated ranking score for `chicken_vocalization_present` |
| Research evaluation threshold | `0.47` |
| Deployed review-routing threshold | `0.9999` |
| Serialization | checked JSON metadata plus NPZ numeric arrays |
| Perch model-tree SHA-256 | `3fb2d54b3e34534f1130052b25737e54bbb5ebfd340ec040d4510772b64c81ff` |

The Perch weights are not included. This specialist head cannot score raw waveforms by itself.

## Training sources

Ross-308 source attribution: Aleix Ibars Minguella and Enric Bonay Giner, as listed in the CORA record; DOI `10.34810/DATA3437`.

| Source lane | Rows | Positive | Declared negative | Unknown | Recordings | Groups | Rights lane |
|---|---:|---:|---:|---:|---:|---:|---|
| esc50 | 2,000 | 80 | 1,920 | 0 | 2,000 | 1,524 | `research_noncommercial`: 2000 |
| laying-hen-control-first | 96 | 96 | 0 | 0 | 32 | 4 | `core_releasable`: 96 |
| poultry-health-first | 79 | 54 | 0 | 25 | 30 | 30 | `core_releasable`: 79 |
| ross308 | 317 | 258 | 59 | 0 | 26 | 14 | `core_releasable`: 317 |
| smartears-full | 3,000 | 2,000 | 1,000 | 0 | 3,000 | 65 | `core_releasable`: 3000 |

All source groups and parent recordings remain within one train/validation/test partition. The exact retained training-window audit found no missing or mismatched source windows. Weak and context-derived labels retain their recorded authority; they are not promoted to ecological truth.

## Research-threshold evidence

| Lane | Result |
|---|---|
| Locked iNaturalist weak-positive challenge | 31 / 42 broad-head activations at research threshold `0.47` |
| Locked dog negative challenge | 9 / 26 activations at research threshold `0.47` |
| Generic private frog-domain diagnostic | 23 / 1,308 activations at research threshold `0.47`; this lane is not a reviewed chicken-absence set |

These results were produced by the multi-head source artifact at its research threshold. They do not describe the much stricter deployed event policy.

## Deployed-threshold replay

The retained challenge embeddings were replayed through the exact deployed broad-head bundle at `0.9999`:

| Lane | Activations |
|---|---:|
| iNaturalist weak-positive challenge | 9 / 42 |
| Dog negative challenge | 1 / 26 |
| Generic private frog-domain diagnostic | 1 / 1308 |

This replay is descriptive. The operational threshold was selected after these challenge sets had already been examined, so this is not an untouched threshold-selection experiment or a field accuracy estimate.

## Operational relationship

The private field listener computes one Perch embedding per five-second window and scores InsectNet, ChickenNet, and FrogNet independently. BirdNET remains a separate evidence lane. Model assertions, exact spans, thresholds, and later human decisions are preserved separately.

The raw field archive, review ledger, sensor configuration, and operational repository are intentionally not published.

## Verify the package

```bash
sha256sum --check SHA256SUMS
cd bundle && sha256sum --check SHA256SUMS
```

Load `bundle/weights.npz` only with `allow_pickle=False`. The package does not require joblib or pickle.

## Included files

- `bundle/model.json` — exact deployed model metadata and inference contract
- `bundle/weights.npz` — exact deployed numeric arrays
- `bundle/SHA256SUMS` — deployed bundle-member checksums
- `release/release-manifest.json` — identity, rights, and custody boundary
- `release/training-summary.json` — sanitized aggregate training membership and split audit
- `release/challenge-summary.json` — frozen research-threshold challenge summaries
- `release/deployed-threshold-replay.json` — clearly labeled post-selection operational replay
- `release/dataset-citations.json` — dataset-level citation and rights ledger
- `SHA256SUMS` — complete public payload inventory

## Known limits

- The broad head does not identify individual birds, call meaning, behavior, welfare, health, sex, or age.
- The iNaturalist challenge is taxon-associated weak-positive evidence, not exact-span ground truth for every window.
- The strict field threshold intentionally sacrifices recall to bound review burden.
- No formal prevalence-adjusted field precision or recall estimate exists.
- The trainer run recorded a dirty Git worktree. Exact model bytes, data membership, manifests, embeddings, and retained windows survive, but the named clean commit alone does not reconstruct the historical trainer source state.
- Some source families encode DOI/license/member identity at row level rather than through one standardized source sidecar.
- The field bundle's historical key `training_manifest_hash` contains the canonical logical dataset hash. The separate JSONL byte hash is published in the release manifest and training summary.

## Rights and provenance

The training matrix includes public permissive and noncommercial research lanes. Because ESC-50-derived material contributed to fitting, this artifact is distributed under CC BY-NC-SA 4.0 for noncommercial research and field evaluation, subject to all upstream terms. No upstream audio is redistributed and this release grants no rights to source recordings or Perch weights.

## Dataset citations

1. Piczak, K. J. (2015). ESC: Dataset for Environmental Sound Classification. In Proceedings of the 23rd ACM International Conference on Multimedia (pp. 1015–1018). ACM. https://doi.org/10.1145/2733373.2806390 License: CC BY-NC 3.0.
2. Neethirajan, S. (2023). Vocalization Patterns in Laying Hens - An Analysis of Stress-Induced Audio Responses [Data set]. Zenodo. https://doi.org/10.5281/zenodo.10433023 License: CC BY 4.0.
3. Aworinde, H., Adebayo, S., Akinwunmi, A., Alabi, O., Ayandiji, A., Oke, O., Oyebamiji, A., Adeyemo, A., Sakpere, A., & Echetama, K. (2023). Poultry Vocalization Signal Dataset for Early Disease Detection (Version 1) [Data set]. Mendeley Data. https://doi.org/10.17632/zp4nf2dxbh.1 License: CC BY 4.0.
4. Ibars Minguella, A., & Bonay Giner, E. (2026). Vocalization Audio Dataset of Ross-308 Broiler Chickens [Data set]. CORA. https://doi.org/10.34810/DATA3437 License: CC BY 4.0. Attribution: Aleix Ibars Minguella and Enric Bonay Giner, as listed in the CORA record..
5. Huang, J. (2025). SmartEars: A Practical Framework for Poultry Respiratory Monitoring via Spectrogram-Based Audio Classification and AI-Assisted Labeling (Version 2) [Data set]. Mendeley Data. https://doi.org/10.17632/dy6gtvt4mk.2 License: CC BY 4.0.
6. van Merriënboer, B., Dumoulin, V., Hamer, J., Harrell, L., Burns, A., & Denton, T. (2025). Perch 2.0: The Bittern Lesson for Bioacoustics. arXiv:2508.04665. https://arxiv.org/abs/2508.04665 License: Not redistributed; see upstream Google Research model terms.

Machine-readable roles, rights lanes, DOIs, and row counts are in `release/dataset-citations.json`.

## Source

- Source registry and tests: [https://github.com/vortexpjeff/chickennet](https://github.com/vortexpjeff/chickennet)
- Tagged release tree: [chickennet-research-0.2.0-perch2](https://github.com/vortexpjeff/chickennet/tree/chickennet-research-0.2.0-perch2)
- Older public research ancestor: [TheVortexProject/chickennet-research-0.1.0-perch2](https://huggingface.co/TheVortexProject/chickennet-research-0.1.0-perch2)
## Load the checked deployed bundle

```python
from pathlib import Path
from chickennet.bundle import load_bundle, score_embedding

bundle = load_bundle(Path('bundle'))
raw_score, review_score = score_embedding(bundle, perch2_embedding)
```

The input is one finite 1,536-dimensional Perch 2 embedding. Do not feed BirdNET logits or waveforms directly into this head.

## Continuous field activation telemetry (aggregate)

Snapshot generated `2026-12-16T04:48:44.870214+00:00`; machine-readable excerpt: `release/continuous-activation-report.json`; cross-model report: https://huggingface.co/datasets/TheVortexProject/bioacoustics-public-benchmark
- **chickennet-dev2-field-probe** — field ledger: 1311.725 h observed, 2.411 threshold-crossing windows/h (threshold 0.9999), 1.925 merged events/h; 1-in-240 random controls: 1255 controls/5.2292 h, 0 crossing windows (0.0 /h); decision-form absent candidates: 2.6583 h, 48.15 crossing items/h (archive decision-form items with this head marked absent (certainty confirmed) and this head's evidence attached; non-target/pre-filled absences may not be independently adjudicated; reviewed-candidate convenience sample, NOT random continuous FPR).

Field-ledger activation load is unlabelled operational workload, not a false-positive rate. Random controls are an unbiased 1-in-240 activation sample, not confirmed false positives. Decision-form absent candidates are a candidate-enriched convenience sample; non-target/pre-filled absences may not be independently adjudicated, and this is not continuous-soundscape FPR. Scores are uncalibrated ranking evidence, not probabilities or occurrence claims.
