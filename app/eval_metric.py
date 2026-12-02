import csv
import sys
from collections import Counter, defaultdict

FIELDS = ["problem", "method", "dataset", "result", "limitation"]
FILE = sys.argv[1] if len(sys.argv) > 1 else "eval_auto.csv"     # optional: python -m app.eval_metrics other.csv

counts = defaultdict(Counter)          # counts["dataset"]["S"] -> how many S verdicts for dataset
missed = []

with open(FILE, encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):                        # each row becomes a dict: r["judge"], r["field"], ...
        v = r["judge"].replace(" ", "").upper()        # "NS - miss" -> "NS-MISS", "s" -> "S"
        if not v:
            continue                                   # not graded
        counts[r["field"]][v] += 1
        if v in ("N", "NS-MISS"):
            missed.append(f"{r['title'][:40]} / {r['field']} [{v}]: {r['quote'][:120]}")

def pct(a, b):
    return f"{100 * a / b:.0f}% ({a}/{b})" if b else "n/a"

print("file:", FILE)
total = Counter()
print(f"{'field':<12}{'supported':<12}{'faithfulness':<16}{'NS accuracy':<16}")
for field in FIELDS:
    c = counts[field]
    total += c
    n_cells = sum(c.values())
    supported = f"{c['S']}/{n_cells}"
    print(f"{field:<12}{supported:<12}"
          f"{pct(c['S'], c['S'] + c['N']):<16}"
          f"{pct(c['NS-OK'], c['NS-OK'] + c['NS-MISS']):<16}")

graded = sum(total.values())
filled = total["S"] + total["N"] + total["?"]
print("\nOVERALL")
print("graded      :", graded)
print("faithfulness:", pct(total["S"], total["S"] + total["N"]))
print("NS accuracy :", pct(total["NS-OK"], total["NS-OK"] + total["NS-MISS"]))
print("coverage    :", pct(filled, graded))
print("can't tell  :", total["?"])

print("\nMISSED / WRONG")
for m in missed:
    print("-", m)