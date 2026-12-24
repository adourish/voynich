"""Add a row to TRIED.csv. Every setting, key or idea that is tried gets one, also the bad ones."""
import csv
import datetime

from loader import ROOT

FILE = ROOT / "TRIED.csv"


def add(step, what, setting, text, result, passed):
    """passed: "yes", "no" or "-" (not a pass-or-fail thing). The commit is the one that adds the row."""
    with FILE.open(encoding="utf-8", newline="") as f:
        number = sum(1 for _ in csv.reader(f))
    with FILE.open("a", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerow(
            [number, datetime.date.today().isoformat(), step, what, setting, text, result, passed,
             "the commit that added this row"])
    return number
