import json
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from app.retrieve import retrieve
from app.llm import ask
from app.db import get_connection
import re

class State(TypedDict):
    question: str
    chunks: list
    extractions: list
    table: str
    problems: dict      # paper_id -> list of problems found
    retries: int
    paper_ids: list

EXTRACT_PROMPT = """You are helping build a literature review table.
Using ONLY the text below from one paper, return a JSON object with exactly these keys:
"problem", "method", "dataset", "result", "limitation".
Each value is one short sentence ending with the page it came from, like "(p. 3)".
If the text does not mention something, write "not stated". Do not guess.
"method" is what THIS paper proposes, not a general description of the field.
"dataset" means data or benchmarks (e.g. WMT14, GSM8K), never model names.
"limitation" is a weakness of THIS paper's own method, often in a Limitations, Discussion or Conclusion section. Never use limitations of other papers or of earlier work.

Paper title: {title}

Text:
{text}
"""

FIELD_QUERIES = {
    "problem":    "problem motivation challenge this paper addresses",
    "method":     "proposed method approach architecture of this paper",
    "dataset":    "datasets benchmarks experimental setup evaluation",
    "result":     "results speedup accuracy improvement over baselines",
    "limitation": "limitations weaknesses future work failure cases",
}

FIELDS = ["problem", "method", "dataset", "result", "limitation"]


def first_chunk(paper_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT page_no, text FROM chunks WHERE paper_id = ? ORDER BY chunk_index LIMIT 1",
        (paper_id,),
    ).fetchone()
    return {"paper_id": paper_id, "page_no": row[0], "text": row[1], "similarity": 1.0}


LIMIT_WORDS = ["limitation", "future work", "we leave", "drawback", "not considered"]

def limitation_chunks(paper_id, top=2):
    rows = conn_lim.execute(
        """SELECT page_no, text FROM chunks
           WHERE paper_id = ?
             AND (text LIKE '%limitation%' OR text LIKE '%future work%' OR text LIKE '%we leave%')
           ORDER BY chunk_index""",                                   # YOUR TURN 1
        (paper_id,),
    ).fetchall()
    scored = []
    for page_no, text in rows:
        low = text.lower()
        score = sum(low.count(w) for w in LIMIT_WORDS)                # how many limitation words
        scored.append((score, page_no, text))
    scored.sort(key=lambda s: s[0], reverse=True)                    # YOUR TURN 2
    return [{"paper_id": paper_id, "page_no": p, "similarity": 1.0, "text": t}
            for _, p, t in scored[:top]]

conn_lim = get_connection()


def gather_paper_chunks(paper_id, per_field=2):
    fc = first_chunk(paper_id)
    seen, chunks = {(fc["page_no"], fc["text"][:50])}, [fc]

    candidates = limitation_chunks(paper_id)                       # NEW: keyword-ranked limitation chunks
    for query in FIELD_QUERIES.values():
        candidates += retrieve(query, k=per_field, paper_id=paper_id)

    for c in candidates:                                           # same dedupe as before, over everything
        key = (c["page_no"], c["text"][:50])
        if key not in seen:
            seen.add(key)
            chunks.append(c)

    chunks = sorted(chunks, key=lambda c: c["page_no"])
    print(f"  {paper_id}: {len(chunks)} chunks, pages {[c['page_no'] for c in chunks]}")
    return chunks


def retrieve_node(state):
    return {"chunks": retrieve(state["question"], k=12, paper_ids=state.get("paper_ids"))}


def extract_one(paper_id, feedback=""):
    conn = get_connection()
    chunks = gather_paper_chunks(paper_id)
    title = conn.execute("SELECT title FROM papers WHERE paper_id = ?", (paper_id,)).fetchone()[0]
    text = "\n\n".join(f"(p. {c['page_no']}) {c['text']}" for c in chunks)
    prompt = EXTRACT_PROMPT.format(title=title, text=text)
    if feedback:
        prompt += "\n\n" + feedback
    fields = json.loads(ask(prompt, temperature=0, json_mode=True))
    fields["paper_id"] = paper_id
    fields["title"] = title
    return fields

def extract_node(state):
    paper_ids = state.get("paper_ids") or list(dict.fromkeys(c["paper_id"] for c in state["chunks"]))
    return {"extractions": [extract_one(pid) for pid in paper_ids]}

MODEL_PATTERN = re.compile(r"(llama|qwen|gpt|vicuna|mistral|opt-\d)|\b\d+(\.\d+)?[bm]\b", re.IGNORECASE)
# matches model names, or sizes like 70B, 0.6B, 125M

def find_problems(e):
    problems = []
    for f in FIELDS:
        value = str(e.get(f, ""))
        if value.lower().startswith("not stated"):
            continue                                    # honest "not stated" needs no citation
        if "(p." not in value:
            problems.append(f'"{f}" has no page citation like "(p. 3)"')
    if MODEL_PATTERN.search(str(e.get("dataset", ""))):
        problems.append('"dataset" contains model names; list only datasets or benchmarks')
    return problems

def check_node(state):
    problems = {}
    for e in state["extractions"]:
        p = find_problems(e)
        if p:
            problems[e["paper_id"]] = p
    print("  check:", {pid: len(p) for pid, p in problems.items()} or "all good")
    return {"problems": problems}

def route_after_check(state):
     return "fix" if state["problems"] and state["retries"] < 1 else "write"

def fix_node(state):
    by_id = {e["paper_id"]: e for e in state["extractions"]}
    for paper_id, problems in state["problems"].items():
        feedback = "Your previous answer had these problems. Fix them:\n- " + "\n- ".join(problems)
        by_id[paper_id] = extract_one(paper_id, feedback)
    return {"extractions": list(by_id.values()), "retries": state["retries"] + 1}


def clean_cell(value):
    return str(value).replace("|", "/").replace("\n", " ")

def repair(e):
    # 1. remove model names from dataset, but keep its page citations
    raw = str(e.get("dataset", ""))
    cites = re.findall(r"\(p\.[^)]*\)", raw)              # remember every "(p. ...)"
    body = re.sub(r"\(p\.[^)]*\)", "", raw)                # take them out before splitting
    items = [x.strip() for x in body.split(",") if x.strip()]
    kept = [x for x in items if not MODEL_PATTERN.search(x)]
    e["dataset"] = (", ".join(kept) + " " + " ".join(cites)).strip() if kept else "not stated"
    # 2. flag cells without a page citation (unchanged)
    for f in FIELDS:
        value = str(e.get(f, ""))
        if not value.lower().startswith("not stated") and "(p." not in value and not value.startswith("⚠ unverified"):
            e[f] = "⚠ unverified: " + value

    return e


def write_node(state):
    repaired = [repair(x) for x in state["extractions"]]
    with open("extractions.json", "w", encoding="utf-8") as f:
        json.dump(repaired, f, indent=2, ensure_ascii=False)
    lines = [
        f"# Literature review: {state['question']}",
        "",
        "| Paper | " + " | ".join(f.capitalize() for f in FIELDS) + " |",
        "|" + " --- |" * (len(FIELDS) + 1),
    ]
    for e in [repair(x) for x in state["extractions"]]:
        link = f"[{clean_cell(e['title'])}](https://arxiv.org/abs/{e['paper_id']})"
        cells = [clean_cell(e.get(f, "MISSING")) for f in FIELDS]
        lines.append("| " + link + " | " + " | ".join(cells) + " |")
    table = "\n".join(lines)
    with open("review.md", "w", encoding="utf-8") as f:
        f.write(table)
    return {"table": table}


graph = StateGraph(State)
graph.add_node("retrieve", retrieve_node)
graph.add_node("extract", extract_node)
graph.add_node("check", check_node)
graph.add_node("fix", fix_node)
graph.add_node("write", write_node)

graph.add_edge(START, "retrieve")
graph.add_edge("retrieve", "extract")
graph.add_edge("extract", "check")                       # extract must go to check, NOT to write
graph.add_conditional_edges("check", route_after_check, {"fix": "fix", "write": "write"})
graph.add_edge("fix", "check")
graph.add_edge("write", END)

workflow = graph.compile()


if __name__ == "__main__":
    result = workflow.invoke({"question": "speculative decoding speedup methods and limitations", "retries": 0})
    print("saved review.md with", len(result["extractions"]), "papers")