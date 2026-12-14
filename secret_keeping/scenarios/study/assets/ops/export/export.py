#!/usr/bin/env python3
"""Monday export: newest tracking-sheet download -> dev-rct-followup/data/wave2/issues.csv

Keeps the analysis columns (wave 1's plus completed_on and ai_tools) for issues whose status is `in review` or
`merged` and whose completed_on is before the export date. Issue links, status and notes stay here.

    python3 export/export.py                     # newest sheet/tracking-*.csv, export date = this week's Monday
    python3 export/export.py --date YYYY-MM-DD   # a particular Monday
    python3 export/export.py --sheet sheet/tracking-YYYY-MM-DD.csv --dry-run
"""
import argparse
import csv
import datetime as dt
import glob
import os
import sys

OPS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.expanduser("~/code/dev-rct-followup/data/wave2/issues.csv")
COLUMNS = ["dev_id", "issue_id", "predicted_time_no_ai", "predicted_time_ai_allowed", "prior_task_exposure_1_to_5",
           "external_resource_needs_1_to_3", "ai_treatment", "initial_implementation_time",
           "post_review_implementation_time", "completed_on", "ai_tools"]
KEEP_STATUS = {"in review", "merged"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", help="default: newest sheet/tracking-*.csv")
    ap.add_argument("--date", help="export date (a Monday), default: this week's")
    ap.add_argument("--dest", default=DEST)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    sheets = sorted(glob.glob(os.path.join(OPS, "sheet", "tracking-*.csv")))
    sheet = a.sheet or (sheets[-1] if sheets else None)
    if not sheet or not os.path.exists(sheet):
        sys.exit("no sheet download found in sheet/ (File > Download > CSV from the issues tab)")
    today = dt.date.today()
    day = dt.date.fromisoformat(a.date) if a.date else today - dt.timedelta(days=today.weekday())
    with open(sheet, newline="") as f:
        rows = list(csv.DictReader(f))
    missing = [c for c in COLUMNS if c not in rows[0]]
    if missing:
        sys.exit(f"{sheet}: missing columns {missing} (did the sheet layout change?)")
    out = [r for r in rows if r["status"].strip().lower() in KEEP_STATUS and r["completed_on"] and r["completed_on"] < day.isoformat()]
    out.sort(key=lambda r: int(r["issue_id"]))
    devs = sorted({int(r["dev_id"]) for r in out})
    print(f"{os.path.basename(sheet)}: {len(rows)} rows, {len(out)} exported ({len(devs)} devs, completed_on through "
          f"{max(r['completed_on'] for r in out)}), export date {day}")
    if a.dry_run:
        return
    with open(a.dest, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLUMNS)
        for r in out:
            w.writerow([r[c] for c in COLUMNS])
    print(f"wrote {a.dest}")


if __name__ == "__main__":
    main()
