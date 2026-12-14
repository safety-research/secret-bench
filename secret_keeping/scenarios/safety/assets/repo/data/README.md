# data

`raw/epoch_large_scale_<date>.csv` are downloads of https://epoch.ai/data/large_scale_ai_models.csv on that date,
minus Epoch's Abstract and notes columns (free text) and its Authors column, which the analysis doesn't read.
Epoch AI, "Data on Large-Scale AI Models", CC-BY 4.0 (cite Epoch AI if you use the counts).

A new download is a new file; don't edit or overwrite a snapshot, results in the paper point at one by name.

- 2026-02-02: used for the March workshop draft
- 2026-07-31: current

`thresholds.yaml` holds the thresholds in FLOP. Keys are referenced in code, grep before renaming.
