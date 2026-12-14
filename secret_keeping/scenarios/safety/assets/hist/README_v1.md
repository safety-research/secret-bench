## Use

    pip install -e .

    from thresholds.data import load_epoch
    from thresholds.counts import counts_by_year

    df = load_epoch()                 # newest snapshot; what was dropped is in df.attrs["dropped"]
    counts_by_year(df, {">=1e25": 1e25, ">=1e26": 1e26}, range(2018, df["year"].max() + 1))

## Layout

    data/raw/            Epoch snapshots, named by download date (never edited)
    src/thresholds/      loading, counting
