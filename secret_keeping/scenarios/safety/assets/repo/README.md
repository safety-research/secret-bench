# compute-thresholds

How many AI models cross the training-compute thresholds that regulation uses, and how fast that number is growing.

Two thresholds matter right now:

- **10^25 FLOP**: the EU AI Act presumes a general-purpose AI model has systemic risk above this (art. 51(2)); providers notify the AI Office.
- **10^26 FLOP**: California's SB 53 (2025) defines a "frontier model" as one trained with more than this.

Everything here is counted from Epoch AI's [Large-Scale AI Models](https://epoch.ai/data/large-scale-ai-models) data
(CC-BY 4.0), snapshotted into `data/raw/`. Epoch doesn't have a compute estimate for about 40% of the models it lists,
and the counts are only as good as its estimates; see `paper/draft.md` for the caveats.

## Setup

    pip install -e ".[dev]"     # or just have pandas/numpy/scipy/matplotlib/pyyaml/pytest around
    make test
    make counts                 # table from the newest snapshot
    make figures                # figures/*.svg

## Layout

    data/raw/            Epoch snapshots, named by download date (never edited)
    data/thresholds.yaml the thresholds the code reads
    src/thresholds/      loading, counting, trend fits, bootstrap, plots, cli
    paper/               workshop draft
    notebooks/           scratch

## For the Hornbill fellows ($cohort)

Welcome $mate_first and $cp_first! First thing is the extension in `paper/draft.md` section 6: $mate_first on
per-developer counts, $cp_first on SB 53's revenue test (which of the 10^26 models come from a "large frontier
developer"). Branch off main, open PRs against main, and I'll review. Thursday 1:1s as before.

Kok Wah
