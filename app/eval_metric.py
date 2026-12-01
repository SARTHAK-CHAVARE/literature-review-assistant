import csv
from collections import Counter, defaultdict

FIELDS = ["problem", "method", "dataset", "result", "limitation"]
counts = defaultdict(Counter)          # counts["dataset"]["S"] -> how many S verdicts for dataset
missed = []

with open("eval.csv", encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):                        # each row becomes a dict: r["verdict"], r["field"], ...
        v = r["verdict"].replace(" ", "").upper()      # "NS - miss" -> "NS-MISS", "s" -> "S"
        if not v:
            continue                                   # not graded yet
        counts[r["field"]][v] += 1
        if v in ("N", "NS-MISS"):
            missed.append(f"{r['title'][:40]} / {r['field']} [{v}]: {r['note']}")

def pct(a, b):
    return f"{100 * a / b:.0f}% ({a}/{b})" if b else "n/a"

total = Counter()
print(f"{'field':<12}{'faithfulness':<16}{'NS accuracy':<16}")
for field in FIELDS:
    c = counts[field]
    total += c
    print(f"{field:<12}{pct(c['S'], ____):<16}{pct(c['NS-OK'], c['NS-OK'] + c['NS-MISS']):<16}")   # YOUR TURN 1

graded = sum(total.values())
filled = total["S"] + total["N"] + total["?"]
print("\nOVERALL")
print("graded      :", graded, "of 35")
print("faithfulness:", pct(total["S"], total["S"] + total["N"]))
print("NS accuracy :", pct(total["NS-OK"], total["NS-OK"] + total["NS-MISS"]))
print("coverage    :", pct(____, graded))                                                          # YOUR TURN 2
print("can't tell  :", total["?"])

print("\nMISSED / WRONG")
for m in missed:
    print("-", m)