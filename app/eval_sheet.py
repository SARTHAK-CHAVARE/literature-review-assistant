import csv
import json

FIELDS = ["problem", "method", "dataset", "result", "limitation"]

with open("extractions.json", encoding="utf-8") as f:
    extractions = json.load(f)

with open("eval.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)

    # header row: written ONCE, fixed text in quotes
    writer.writerow(["paper_id", "title", "field", "value", "verdict", "note"])

    # data rows: one per cell, real values from each extraction (no quotes around e[...])
    for e in extractions:
        for field in FIELDS:
            writer.writerow([e["paper_id"], e["title"], field, e.get(field, ""), "", ""])

print("wrote eval.csv with", len(extractions) * len(FIELDS), "rows")