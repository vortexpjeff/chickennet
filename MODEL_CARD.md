---
license: cc-by-nc-sa-4.0
pipeline_tag: audio-classification
tags:
  - audio-classification
  - bioacoustics
  - perch
  - chickens
  - poultry
  - sanctuary
  - homestead
  - edge-ai
  - research
  - non-commercial
---

# ChickenNet Research 0.3.0 — Perch 2

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25640414.svg)](https://doi.org/10.5281/zenodo.25640414)

The Vortex Project builds non-invasive, edge-first bioacoustic monitoring tools for animal sanctuaries, shelters, homesteads, and companion-pet environments — not industrial or factory-farm setups. All models run locally on Raspberry Pi 4 hardware as human-in-the-loop review aids over frozen Google Perch 2.0 embeddings.

A provenance-locked binary `chicken_vocalization_present` specialist head over frozen 1,536-dimensional Google Perch 2 embeddings.

> **Status: public noncommercial research artifact; selected spring field candidate with review threshold 0.60 locked in the bundle; NOT deployed.** The live listener is unchanged and this bundle is not installed. This is not a species classifier, a calibrated probability model, or a welfare/behavior/health claim. The prior `chickennet-research-0.2.0-perch2` release remains a historical artifact.

This repository contains only the ChickenNet model family. It shares the frozen Perch 2 feature contract with other field heads and does not use BirdNET logits. This release publishes the exact safe JSON/NPZ candidate bundle at threshold 0.60, sanitized summaries, a dataset-level citation ledger, and checksums. It contains no source audio, exact training manifests, coordinates, private observation locations, uploader identities, credentials, private paths, or pickled model objects.

## Release identity

```text
Public release:           chickennet-research-0.3.0-perch2
Internal candidate:       ChickenNet 0.3.0 Candidate E
Runtime slug:             chickennet-dev3-field-probe
Bundle ID:                4532c9a2e6ce4677322abb97f2bd86028ee8c6f81798f0707086a0d101dc5f9c
Selected threshold:       0.60
Source joblib SHA-256:    e1e28dce990340d0cdb2648e95fb48e04962a33c0703617965c3beda4e1ba1da
Manifest JSONL SHA-256:   2c6cc5cdd62d0c0ef05a26ba705ce2b00d341d259dadc5166dadd8c7f0f1ece1
Prior release:            chickennet-research-0.2.0-perch2 (historical)
Deployment status:        NOT deployed; live listener unchanged
```

The weights are the frozen Perch 2 linear head from Candidate E, re-sealed with the selected 0.60 event threshold. No pickle or joblib loader is required. The exact row-level private training manifest is retained privately; its SHA-256 is recorded above and in bundle metadata.

## Inference contract

| Field | Value |
|---|---|
| Input audio to Perch | 5 seconds, 32 kHz, mono, float32 |
| Input to ChickenNet | one 1,536-dimensional Perch 2 embedding |
| Output | uncalibrated ranking score for `chicken_vocalization_present` |
| Selected review threshold | `0.60` |
| Serialization | checked JSON metadata plus NPZ numeric arrays (`allow_pickle=False`) |
| Perch model-tree SHA-256 | `3fb2d54b3e34534f1130052b25737e54bbb5ebfd340ec040d4510772b64c81ff` |

The Perch weights are not included. This specialist head cannot score raw waveforms by itself. The 0.60 threshold was selected from local OOF and open-lane threshold sweeps, not calibrated on a prospective field block.

## Training sources

This release fits **8,396 training windows**: **2,981 positive** and **5,415 negative**. It adds 4,435 confirmed local rows and 199 open other-animal negatives to the public 0.2.0 base.

| Source lane | Rows fitted | Positive | Negative | Rights lane |
|---|---:|---:|---:|---|
| ESC-50 | 1434 | 55 | 1379 | `research_noncommercial` |
| Laying-hen control | 96 | 96 | 0 | `core_releasable` |
| Poultry-health | 54 | 54 | 0 | `core_releasable` |
| Ross-308 broiler | 150 | 150 | 0 | `core_releasable` |
| SmartEars poultry | 2028 | 1381 | 647 | `core_releasable` |
| Zenodo 14636641 other-animal | 199 | 0 | 199 | `public_cc_by_auxiliary` |
| Private local chicken-positive | 1245 | 1245 | 0 | `private_local_research` |
| Private local frog-negative | 1564 | 0 | 1564 | `private_local_research` |
| Private local insect-negative | 528 | 0 | 528 | `private_local_research` |
| Private local other-animal negative | 962 | 0 | 962 | `private_local_research` |
| Private local no-other-head negative | 136 | 0 | 136 | `private_local_research` |
| **Total** | **8,396** | **2,981** | **5,415** | |

Local rows use human-confirmed archive curation decisions; local positives span Jul–Dec 2026. Local frog/insect/other-animal/no-other-head rows provide field-domain hard negatives. Public source labels carry weak or context authorities, not expert chicken-absence truth. No local audio or exact local manifests are redistributed.

## Research evidence at selected threshold 0.60

### Local date-grouped out-of-fold benchmark (4,435 confirmed windows; 5 folds)

Local OOF average precision **0.9697** / ROC-AUC **0.9881**.

| Threshold | Precision | Recall | F1 | FPR | FP / FN |
|---:|---:|---:|---:|---:|---:|
| 0.30 | 0.908 | 0.935 | 0.921 | 3.70% | 118 / 81 |
| 0.40 | 0.928 | 0.915 | 0.921 | 2.79% | 89 / 106 |
| 0.47 | 0.936 | 0.890 | 0.912 | 2.38% | 76 / 137 |
| 0.50 | 0.944 | 0.883 | 0.912 | 2.04% | 65 / 146 |
| 0.55 | 0.948 | 0.865 | 0.905 | 1.85% | 59 / 168 |
| **0.60** | **0.953** | **0.851** | 0.899 | 1.63% | 52 / 186 |
| 0.70 | 0.961 | 0.802 | 0.874 | 1.25% | 40 / 247 |
| 0.80 | 0.974 | 0.729 | 0.834 | 0.75% | 24 / 337 |
| 0.90 | 0.983 | 0.601 | 0.746 | 0.41% | 13 / 497 |
| 0.95 | 0.993 | 0.432 | 0.602 | 0.13% | 4 / 707 |

Local category performance at 0.60:

| Local category | n | Metric @0.60 |
|---|---:|---|
| Chicken only | 767 | recall 91.0% |
| Chicken + insect | 162 | recall 77.8% |
| Chicken + frog | 10 | recall 20.0% |
| Chicken + other overlap | 306 | recall 76.1% |
| Frog-only negative | 824 | FPR 0.1% |
| Frog+other negative | 740 | FPR 0.0% |
| Insect-only negative | 494 | FPR 0.6% |
| Insect+other negative | 34 | FPR 8.8% |
| Other-animal negative | 962 | FPR 2.5% |
| No-other-head negative | 136 | FPR 15.4% |

For context, public 0.2.0 scored local AP **0.872** and at its 0.9999 threshold precision 0.871 / recall 0.920 / FPR 5.30%; Candidate E at 0.60 gets higher precision and much lower local FPR. Thresholds are not directly comparable across retrained models because probability calibration changed.

### Open and held-out challenge lanes at 0.60

| Lane | Result @0.60 |
|---|---:|
| ESC-50 validation (14 positives / 277) | recall 100.0%, FPR 1.9% |
| ESC-50 test (11 positives / 289) | recall 90.9%, FPR 0.7% |
| Ross-308 validation (57 positives / 93) | recall 98.2%, FPR 0.0% |
| Ross-308 test (51 positives / 74) | recall 100.0%, FPR 0.0% |
| SmartEars validation (376 positives / 470) | recall 67.6%, FPR 1.1% |
| SmartEars test (243 positives / 502) | recall 69.5%, FPR 0.8% |
| iNaturalist chicken weak-positive challenge (42) | activation rate 76.2% |
| iNaturalist cat negative challenge (26) | activation rate 11.5% |
| iNaturalist dog negative challenge (26) | activation rate 19.2% |

These are aggregate benchmark and challenge diagnostics, not prevalence-adjusted field precision, welfare/health/behavior claims, or performance at a new recorder or site. The iNaturalist chicken challenge is taxon-associated weak-positive evidence, not exact-span truth.

## What this model is

- A binary review-routing head for whether an exact five-second window contains audible chicken vocalization.
- A frozen Perch 2 specialist trained with public poultry/open data plus local confirmed chicken positives and field-domain hard negatives.
- The selected ChickenNet 0.3.0 spring candidate; it is **not deployed**.

## What it is not

- Not a calibrated probability or prevalence-adjusted detector.
- Not evidence of chicken presence, absence, abundance, welfare, health, behavior, emotion, identity, sex, or age without human review.
- Not validated across seasons, recorders, sites, or spring field conditions; the selected threshold is provisional.
- Not a public release of local audio, coordinates, private manifests, or the source joblib.

## Known limits and caveats

- **Local labels are candidate-enriched:** local rows are human-confirmed archive curation decisions, not a random field sample; local OOF is date-grouped but not a prospective block.
- **Seasonal coverage:** local positives span Jul–Dec 2026; spring/future distribution is not validated.
- **No prospective field validation:** 0.60 is selected from frozen local/OOF and open-lane sweeps; monitor fresh field reviews before promotion.
- **Overlap recall is unequal:** at 0.60 local chicken+frog recall is 20.0%, chicken+insect 77.8%, chicken+other overlap 76.1%, chicken-only 91.0%; frog-only FPR 0.1%, other-animal 2.5%, no-other 15.4%.
- **Open lanes retain residual false positives:** iNaturalist cat/dog challenge activations are 11.5% / 19.2% at 0.60; these are small external challenges, not continuous FPR.
- Perch 2 weights are an external dependency and are not redistributed.
- The live listener is unchanged; this bundle is not installed.

## Load the checked bundle

```python
import numpy as np

w = np.load("bundle/weights.npz", allow_pickle=False)
z = (embedding.astype(np.float64) - w["scaler_mean"]) / w["scaler_scale"]
logit = float(w["coef"][0] @ z + w["intercept"][0])
score = 1.0 / (1.0 + np.exp(-np.clip(logit, -60, 60)))
assert score >= 0.60  # selected review threshold; score is uncalibrated
```

The input must be one finite, 1,536-dimensional Perch 2 embedding. Do not feed raw audio or BirdNET logits directly into this head.

## Verify the package

```bash
sha256sum --check SHA256SUMS
cd bundle && sha256sum --check SHA256SUMS
```

Load `bundle/weights.npz` only with `allow_pickle=False`. The root inventory covers every public payload file except itself, including the nested bundle inventory.

## Included files

- `bundle/model.json` — checked model metadata and inference contract (`event_threshold`: 0.60)
- `bundle/weights.npz` — numeric arrays; load with `allow_pickle=False`
- `bundle/SHA256SUMS` — bundle-member checksums
- `release/training-summary.json` — sanitized training counts, source roles, rights lanes, and caveats
- `release/evaluation-summary.json` — local OOF and open-lane evidence at 0.60
- `release/dataset-citations.json` — dataset-level citation and license ledger
- `release/release-manifest.json` — release identity, custody, and previous-release boundary
- `SHA256SUMS` — complete public payload inventory

## Rights and provenance

This release is distributed under **CC BY-NC-SA 4.0** for noncommercial research because ESC-50-derived material contributed to fitting. It is subject to all upstream terms.

| Component | License / boundary |
|---|---|
| This model release | CC BY-NC-SA 4.0 |
| ESC-50-derived material | CC BY-NC 3.0; research/noncommercial lane |
| Laying-hen control | CC BY 4.0 |
| Poultry-health | CC BY 4.0 |
| Ross-308 | CC BY 4.0; attribution Aleix Ibars Minguella and Enric Bonay Giner |
| SmartEars | CC BY 4.0 |
| Zenodo 14636641 | CC BY 4.0 |
| iNaturalist media (evaluation only) | per-observation CC0 or CC BY only; no blanket dataset license |
| Private local collection | private local research material; location withheld; no audio or exact manifests redistributed |
| Perch 2 weights | not included; see upstream terms |

No source audio is redistributed. No coordinates, private paths, uploader identities, or private observation locations are included.

## Dataset citations

1. Piczak, K. J. (2015). ESC: Dataset for Environmental Sound Classification. In Proceedings of the 23rd ACM International Conference on Multimedia (pp. 1015–1018). ACM. https://doi.org/10.1145/2733373.2806390 License: CC BY-NC 3.0.
2. Neethirajan, S. (2023). Vocalization Patterns in Laying Hens - An Analysis of Stress-Induced Audio Responses [Data set]. Zenodo. https://doi.org/10.5281/zenodo.10433023 License: CC BY 4.0.
3. Aworinde, H., Adebayo, S., Akinwunmi, A., Alabi, O., Ayandiji, A., Oke, O., Oyebamiji, A., Adeyemo, A., Sakpere, A., & Echetama, K. (2023). Poultry Vocalization Signal Dataset for Early Disease Detection (Version 1) [Data set]. Mendeley Data. https://doi.org/10.17632/zp4nf2dxbh.1 License: CC BY 4.0.
4. Ibars Minguella, A., & Bonay Giner, E. (2026). Vocalization Audio Dataset of Ross-308 Broiler Chickens [Data set]. CORA. https://doi.org/10.34810/DATA3437 License: CC BY 4.0. Attribution: Aleix Ibars Minguella and Enric Bonay Giner, as listed in the CORA record..
5. Huang, J. (2025). SmartEars: A Practical Framework for Poultry Respiratory Monitoring via Spectrogram-Based Audio Classification and AI-Assisted Labeling (Version 2) [Data set]. Mendeley Data. https://doi.org/10.17632/dy6gtvt4mk.2 License: CC BY 4.0.
6. Lefèvre, R. A., Sypherd, C. C.-R., & Mandel-Briefer, É. F. (2025). Machine Learning Algorithms Can Predict Emotional Valence Across Ungulate Vocalizations [Data set]. Zenodo. https://doi.org/10.5281/zenodo.14636641 License: CC BY 4.0.
7. iNaturalist contributors (2026). Observation sound media accessed through the iNaturalist API; snapshots 2026-07-15 for domestic chicken, domestic cat, and domestic dog. Per-observation licenses CC0 or CC BY only. License: Per-observation CC0 or CC BY; no blanket dataset license.
8. The Vortex Project (2026). Private local acoustic research collection; location withheld. Human-confirmed local acoustic curation decisions; audio and exact local manifests are not redistributed. License: Private local research material; no redistribution.
9. van Merriënboer, B., Dumoulin, V., Hamer, J., Harrell, L., Burns, A., & Denton, T. (2025). Perch 2.0: The Bittern Lesson for Bioacoustics. arXiv:2508.04665. https://arxiv.org/abs/2508.04665 License: Not redistributed; see upstream Google Research model terms.

Machine-readable roles, rights lanes, DOIs, and row counts are in `release/dataset-citations.json`.

## Suggested citation

**Concept DOI:** [10.5281/zenodo.25640414](https://doi.org/10.5281/zenodo.25640414)  
**Version DOI:** [10.5281/zenodo.25640415](https://doi.org/10.5281/zenodo.25640415)  
**Zenodo record:** <https://zenodo.org/record/25640415>

The Vortex Project (2026). *ChickenNet Research 0.3.0 — Perch 2: selected spring chicken-vocalization specialist, threshold 0.60, not deployed* [Model]. Hugging Face. https://huggingface.co/TheVortexProject/chickennet-research-0.3.0-perch2

## Source

- Model release, runtime code, and tests: https://github.com/vortexpjeff/chickennet
- Public model mirror: https://huggingface.co/TheVortexProject/chickennet-research-0.3.0-perch2
- Prior historical Perch 2 release: https://huggingface.co/TheVortexProject/chickennet-research-0.2.0-perch2
- Older historical release: https://huggingface.co/TheVortexProject/chickennet-research-0.1.0-perch2

The raw field archive, review ledger, sensor configuration, private exact manifests, and deployment configuration are intentionally not published.
