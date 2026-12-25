# ChickenNet lineage

This repository contains only the **ChickenNet** Perch 2 model family.

- Representation: frozen Google Perch 2, 1,536 dimensions.
- Audio contract into Perch: five-second, 32 kHz, mono windows.
- Field role: review selection only; model assertions require human review.
- BirdNET relationship: separate classifier and evidence lane; not the feature source.
- Active public release: `chickennet-research-0.3.0-perch2` (selected spring candidate, threshold 0.60; **not deployed**; bundle `chickennet-dev3-field-probe`).
- Historical releases: `chickennet-research-0.2.0-perch2` (dev2, threshold 0.9999) and `chickennet-research-0.1.0-perch2` preserved in git tags/history.
