import csv
import json
import re
from app.llm import ask
from app.db import get_connection

FIELDS = ["problem", "method", "dataset", "result", "limitation"]
NS_KEYWORDS = {
    "problem": ["challenge", "problem"],
    "method": ["we propose", "our method"],
    "dataset": ["dataset", "benchmark"],
    "result": ["speedup", "faster", "improve"],
    "limitation": ["limitation", "future work", "drawback"],
}

JUDGE_PROMPT = """You are a strict fact-checker.
CLAIM: {claim}
SOURCE TEXT: {source}

Step 1: copy the ONE sentence from the SOURCE TEXT most related to the CLAIM, word for word.
Step 2: does that sentence say the same thing as the CLAIM? A paraphrase counts.
Return ONLY JSON in this order: {{"quote": "...", "supports": "yes" or "no" or "unclear"}}"""

NS_PROMPT = """You are a strict fact-checker.
TEXT FROM A PAPER: {source}

Step 1: copy the ONE sentence that best describes THIS paper's own {field} (not other papers'), word for word. If none, write "none".
Step 2: does that sentence state this paper's own {field}?
Return ONLY JSON in this order: {{"quote": "...", "states_it": "yes" or "no"}}"""

SUPPORT_MAP = {"yes": "S", "no": "N", "unclear": "?"}
NS_MAP = {"yes": "NS-miss", "no": "NS-ok"}     # paper DOES state it -> the extractor missed it

conn = get_connection()


def page_text(paper_id, pages):
    rows = []
    for p in pages:
        rows += conn.execute(
            "SELECT text FROM chunks WHERE paper_id = ? AND page_no = ? ORDER BY chunk_index",
            (paper_id, p),
        ).fetchall()
    return " ".join(r[0] for r in rows)


def keyword_snippets(paper_id, words, limit=3):
    full = conn.execute("SELECT full_text FROM papers WHERE paper_id = ?", (paper_id,)).fetchone()[0] or ""
    low, found = full.lower(), []
    for w in words:
        i = low.find(w)
        if i != -1:
            found.append(full[max(0, i - 150): i + 350].replace("\n", " "))
        if len(found) >= limit:
            break
    return found


def judge(prompt, key):
    try:
        out = json.loads(ask(prompt, temperature=0, json_mode=True))
        return str(out.get(key, "")).strip().lower(), str(out.get("quote", ""))
    except json.JSONDecodeError:
        return "", "judge returned bad JSON"


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())     # letters + digits only: "fu- ture" == "future"

def overlap(claim, quote):
    claim_words = set(re.findall(r"[a-z0-9]+", claim.lower()))
    quote_words = set(re.findall(r"[a-z0-9]+", quote.lower()))
    return len(claim_words & quote_words) / len(claim_words) if claim_words else 0


with open("extractions.json", encoding="utf-8") as f:
    extractions = json.load(f)

results = []
row = 2
for e in extractions:
    for field in FIELDS:
        value = str(e.get(field, ""))
        judged, source, claim = False, "", ""

        if value.lower().startswith("not stated"):
            snippets = keyword_snippets(e["paper_id"], NS_KEYWORDS[field])
            source = " ... ".join(snippets)
            if not snippets:
                verdict, quote = "NS-ok", "no keyword hits in paper"
            else:
                answer, quote = judge(NS_PROMPT.format(field=field, source=source), "states_it")
                verdict = NS_MAP.get(answer, "?")
                judged = True
        else:
            pages = [int(p) for p in re.findall(r"p\.\s*(\d+)", value)]
            claim = re.sub(r"\(p\.[^)]*\)", "", value).replace("⚠ unverified:", "").strip()
            source = page_text(e["paper_id"], pages)[:6000] if pages else ""
            numbers = re.findall(r"\d+(?:\.\d+)?", claim)
            missing = [n for n in numbers if n not in source]
            if not source:
                verdict, quote = "?", "no cited page"
            elif missing:
                verdict, quote = "N", f"numbers not on cited page: {missing}"     # rule beats LLM
            else:
                answer, quote = judge(JUDGE_PROMPT.format(claim=claim, source=source), "supports")
                verdict = SUPPORT_MAP.get(answer, "?")
                judged = True

        if judged:
            if quote.strip().lower() == "none":
                quote_found = "-"                 # judge honestly found nothing
            else:
                quote_found = "yes" if quote and norm(quote)[:60] in norm(source) else "no"
                if quote_found == "no":
                    verdict = "?"                 # invented evidence can't count
        else:
            quote_found = "-"

        if judged and claim and quote_found == "yes" and overlap(claim, quote) >= 0.8:
            verdict = "S"                     # evidence clearly matches: rule overrides a noisy "no"
        results.append([row, e["paper_id"], e["title"], field, value, verdict, quote, quote_found, ""])
        print(row, field, verdict, quote_found)
        row += 1

with open("eval_auto.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["row", "paper_id", "title", "field", "value", "judge", "quote", "quote_found", "my_check"])
    w.writerows(results)
print("wrote eval_auto.csv")