import json
import re
from app.db import get_connection

FIELDS = ["problem", "method", "dataset", "result", "limitation"]
NS_KEYWORDS = {
    "problem": ["challenge", "problem"],
    "method": ["we propose", "our method"],
    "dataset": ["dataset", "benchmark"],
    "result": ["speedup", "faster", "improve"],
    "limitation": ["limitation", "future work", "drawback"],
}

conn = get_connection()

def page_text(paper_id, pages):
    rows = []
    for p in pages:
        rows += conn.execute(
            "SELECT text FROM chunks WHERE paper_id = ? AND page_no = ? ORDER BY chunk_index",
            (paper_id, p),
        ).fetchall()
    return " ".join(r[0] for r in rows)

def keyword_snippets(paper_id, words, limit=2):
    full = conn.execute("SELECT full_text FROM papers WHERE paper_id = ?", (paper_id,)).fetchone()[0] or ""
    low, found = full.lower(), []
    for w in words:
        i = low.find(w)
        if i != -1:
            found.append("…" + full[max(0, i - 150): i + 250].replace("\n", " ") + "…")
        if len(found) >= limit:
            break
    return found

with open("extractions.json", encoding="utf-8") as f:
    extractions = json.load(f)

out = ["# Evaluation evidence\n"]
row = 2                                                     # matches the row numbers in eval.csv
for e in extractions:
    for field in FIELDS:
        value = str(e.get(field, ""))
        out.append(f"## Row {row}: {e['title']} / {field}\n")
        out.append(f"**Claim:** {value}\n")
        if value.lower().startswith("not stated"):
            snippets = keyword_snippets(e["paper_id"], NS_KEYWORDS[field])
            out.append("**Keyword hits in the paper** (judge NS-ok or NS-miss):\n")
            out += [f"> {s}\n" for s in snippets] or ["> (no hits)\n"]
        else:
            pages = [int(p) for p in re.findall(r"p\.\s*(\d+)", value)]
            claim = re.sub(r"\(p\.[^)]*\)", "", value)
            numbers = re.findall(r"\d+(?:\.\d+)?", claim)
            text = page_text(e["paper_id"], pages) if pages else ""
            missing = [n for n in numbers if n not in text]
            if not pages:
                out.append("**Auto-check:** no page cited, so look in the PDF or mark ?\n")
            elif not numbers:
                out.append("**Auto-check:** no numbers to check, so compare the meaning\n")
            elif missing:
                out.append(f"**Auto-check:** ✘ numbers not on cited page: {missing}\n")
            else:
                out.append("**Auto-check:** ✔ all numbers found on cited page\n")
            if text:
                out.append(f"**Cited page text (p. {pages}):**\n\n> {text[:1500]}…\n")
        out.append("---\n")
        row += 1

with open("eval_review.md", "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("wrote eval_review.md")