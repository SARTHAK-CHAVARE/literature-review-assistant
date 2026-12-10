# Learning Log: Literature-Review Assistant

## Milestone 0: Python + first LLM call (25 Nov)

- **What I built:** a Python project with a virtual environment, and `app/llm.py`
  with an `ask()` function that sends a prompt to Ollama (llama3.1:8b) on my
  laptop and returns the answer.
- **How it works:** Ollama runs a small web server on my laptop (localhost:11434).
  `ask()` sends it an HTTP POST request with JSON (model, prompt, options), and
  the answer comes back as JSON. I take the text from the `"response"` field.
- **What confused me:**
  - `.venv\Scripts\python.exe not recognized`: I had named the venv `.env`, so the
    folder VS Code looked for didn't exist.
  - `No module named 'app'`: I ran `try_import.py` from inside the `app` folder.
  - In the temperature test, all results came out different because I wrote
    `temperature=i` (the inner loop counter) instead of `t`.
- **What fixed it:**
  - Recreated the venv as `.venv`, selected it as the interpreter, and checked that
    the prompt shows `(.venv)`.
  - Moved the script next to the `app` folder. Files inside `app/` are run with
    `python -m app.filename`.
  - Used the outer loop's variable `t`. The first title of each group matching
    was the clue.
- **Key idea:** `if __name__ == "__main__":` runs only when the file is run
  directly (`__name__` is `"__main__"`). When imported, `__name__` is
  `"app.llm"`, so the test code stays quiet. It's like Java's `main` method.
- **Temperature:** 0 gives the same answer every time; 1.5 gives a different one
  each time. Fact extraction uses 0.
- **Prompting:** "Reply with only the title" removed the chatter. The prompt
  controls the output format. 

## Milestone 1: How LLMs work (25 Nov)
- **Tokens:** the chunks of text an LLM reads, roughly ¾ of a word each.
  Length, speed and cost are all measured in tokens.
- **Context window:** the maximum number of tokens the model can handle in one
  request, prompt and answer together. Ollama's default is about 2,000;
  I set `num_ctx` to 8192.
- **When text doesn't fit:** it's dropped silently, with no error. The model
  answers confidently from partial input. In my test it missed "BANANA42" at the
  start, until I raised the window to 16,384 (which took about 1 minute with the
  GPU at full load).
- **Temperature 0 for facts:** the same input gives the same output, so extracted
  facts don't change between runs, and bugs are reproducible and debuggable.
- **Why RAG:** most papers (5k–39k tokens) don't fit the window, and long inputs
  are slow and memory-hungry. So we send only the chunks relevant to the question.

## Milestone 2: Papers + database (26–27 Nov)
- **My tables:** `papers`, `authors` and `paper_authors`. Papers and authors are
  many-to-many (one paper has many authors, one author writes many papers),
  which needs a junction table. `paper_authors` has a composite primary key
  `(paper_id, author_id)`, plus `position` for author order.
- **Why `?` placeholders:** (1) values like titles with apostrophes ("Don't...")
  would break an f-string query; (2) they prevent SQL injection, because the
  database treats values as data, never as SQL.
- **Why ORDER BY for "first":** SQL tables have no guaranteed row order (a
  relation is a set). Two queries without ORDER BY gave me different "first"
  papers. Author order matters (first author = main contributor), so I store it
  in `position` and use `ORDER BY position`.
- **Migration / ALTER TABLE:** I needed a new `full_text` column, but the table
  already had 20 rows. Dropping and recreating it would delete them, so
  `ALTER TABLE ... ADD COLUMN` changed the schema and kept the data. I check
  `PRAGMA table_info` first, so rerunning doesn't crash (idempotent).
- **UPDATE without WHERE:** every row gets overwritten each time. After the loop,
  all 20 papers would hold the same text (the last PDF's), with no error.
- **PDF text problems:** words split by hyphens across lines, lines broken where
  the PDF column ended, footnote markers stuck to words, footnotes inserted in
  the middle of paragraphs, equations turned into odd symbols, and affiliations
  and emails before the abstract.

## Milestone 3: Embeddings and search (RAG)

### Part 1: Cleaning and chunking (27 Nov)
- **Chunking:** an LLM's context window is too small for a full paper, so each
  paper is split into chunks and only the 4–5 chunks relevant to a question are
  sent to the LLM.
- **Chunk size trade-off:** too small and chunks lose context ("it improves
  speed", but what is "it"?); too big and chunks mix topics, so search gets
  vague and fewer chunks fit in the window. I used 300 words.
- **Overlap:** neighbouring chunks share 50 words, so a sentence cut at a
  boundary still appears whole in one chunk. With size 4 and overlap 1,
  a..j gave abcd, defg, ghij. The `break` stops a useless last fragment ("j").
- **Regex cleaning:** rejoins words split by a hyphen at the end of a line,
  turns line breaks into spaces, and collapses repeated spaces. **Trade-off:**
  it also joins real hyphenated words that break at a line end
  ("Spec-Drafter" becomes "SpecDrafter"). It's rare, so acceptable.
- **Page boundaries:** `extract_text` now joins pages with `\f` (form feed), so
  the page numbers survive. Chunks never cross pages, so every citation points
  to one exact page.
- **chunks table:** chunk_id (PK), paper_id (FK, NOT NULL), chunk_index,
  page_no, text. Papers → chunks is **one-to-many**, so a foreign key on the
  "many" side is enough, no junction table. I left author_id out on purpose:
  storing it would duplicate data already in paper_authors (normalisation).
- **Rerun safety:** the chunker starts with `DELETE FROM chunks`, so running it
  again never duplicates chunks.
- **SQL learned:** `GROUP BY` collects rows into groups, so `COUNT` and `AVG`
  work per paper. `COUNT(column)` skips NULLs; `COUNT(*)` counts every row.
- **Result:** 946 chunks from 20 papers.
- **Surprise finding:** the paper with the most chunks (2405.19261v2: 112 chunks)
  wasn't the longest. It has 159 pages with little text each (931 characters
  per chunk on average, against about 1,550 for dense papers), and about 47
  pages yielded no text at all (figures or scanned images).
  - Short chunks from appendix and table pages add noise to search. Possible fix:
    merge chunks under ~50 words.
  - Text that only exists in images is invisible to the pipeline. Possible fix:
    OCR (reading text out of images).
  
### Part 2: Embeddings and semantic search (28 Nov)
- **Embedding:** a list of numbers (768 for nomic-embed-text) that captures a
  text's meaning. Similar meaning gives nearby vectors, even with different words.
- **Cosine similarity:** the angle between two vectors:
  `np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))`. `norm` is the
  vector's length (Pythagoras in 768 dimensions: [3, 4] gives 5).
- **Ranking matters, not the raw score:** an unrelated sentence still scored
  0.39, not 0. Take the top-k results; don't trust a fixed cutoff.
- **Key finding (limitation):** "5 times faster" vs "5 times slower" scored
  **0.952**, higher than a true paraphrase ("5x speedup", 0.653). Embeddings
  capture topic and wording, not logic, negation or direction. So retrieval
  gathers candidates, and the LLM must still read them carefully.
  Fixes: rerankers, hybrid keyword + vector search, retrieving more chunks,
  evaluation.
- **Why ChromaDB:** at 946 chunks brute force is fine, but at millions a vector
  database's index (HNSW) finds nearest neighbours without checking every
  vector. **Cost:** two stores to keep in sync. SQLite is the source of truth;
  Chroma holds the vectors, linked by chunk_id. If I rechunk, I must delete
  chroma_db and reindex.
- **Indexing:** embedded in batches of 32; `upsert` makes reruns safe; the
  "search_document:" / "search_query:" prefixes help this embedding model.
- **First search result:** for "How much speedup does speculative decoding
  achieve?", 3 of the top 5 chunks contained "speedup" (rough precision@5 = 60%).
  Three problems:
  1. Printing only 200 characters hid the answers (display issue).
  2. Page-1 chunks (title + abstract) won on topic similarity; all scores were
     0.84–0.86.
  3. An unrelated quantum-error-correction paper got into the data. Fix:
     restrict the arXiv search to cs.CL / cs.LG. Garbage in, garbage out.
- **Big lesson:** retrieval finds relevant pages; it doesn't answer the question.
  Reading and extracting is the LLM's job (Milestone 4).

## Milestone 4: Agents with LangGraph (28 Nov)
- **LangGraph basics:** a State (shared dict) passed between Nodes (functions
  that return only the fields they change), connected by Edges. LangGraph merges
  each node's output into the state, so nodes never call each other.
- **First RAG answer:** retrieve → answer gave one formula instead of numbers.
  The question had no single answer, and the prompt didn't define a good one.
  Rewriting the prompt with a goal ("concrete numbers"), a format ("one bullet
  per paper") and a process ("go through ALL sources") gave per-paper numbers
  with citations.
- **Extract node:** 5 fields per paper as JSON. Ollama's `format: "json"`
  guarantees output that parses.
- **Coverage improvements (useful cells out of 35, 7 papers):**
  - One generic search: 15 (43%). Mostly page-1 chunks, so datasets and
    limitations were missing or guessed (e.g. model names given as "datasets").
  - Per-field, per-paper search (Chroma `where={"paper_id": ...}`): 19 (54%).
  - Plus always including the paper's first chunk: 25 (71%). Secure SD had only
    appendix chunks (proofs matched every query), so the model never saw its
    abstract.
- **Lesson:** retrieval quality caps extraction quality. Debug which chunks the
  model saw before blaming the model.
- **Writer node:** plain code, no LLM. Builds review.md as a Markdown table
  with arXiv links, escaping `|` and line breaks inside cells.
- **Checker + conditional edges:** check_node finds rule breaks in code
  (missing "(p. N)", model names in dataset). A router sends the graph to
  "fix" (re-extract with feedback) or "write". A max of 1 retry prevents
  infinite loops.
- **Result of the loop:** it added missed benchmarks (Jailbreak,
  OpenPromptInjection), but the 8B model still ignored both rules. Feedback
  loops help but don't guarantee compliance.
- **Deterministic safety net:** repair() strips model names in code, and cells
  without citations are flagged "⚠ unverified", never passed silently.
- **Bug I caused and caught:** splitting the dataset on commas attached
  "(p. 33)" to the last item (a model), so removing it removed the citation,
  and the cell was falsely flagged. Fix: pull the citations out with regex
  before splitting, then put them back. Lesson: check the output of every fix.
- **Trade-off:** mixed items like "Qwen 3.5 MTP+27B GPQA" are dropped whole.
  I prefer missing an item over showing a wrong one.

### Milestone 4: Coding mistakes and fixes
| Problem | Cause | Fix |
| --- | --- | --- |
| Wrote edges as `"keywords"->"answer"` | Wrote the flowchart idea, not Python | Every arrow is `graph.add_edge("from", "to")`; END has no quotes (it's a constant) |
| JSON mode: wrote `"format": json` | Dict-literal syntax used on an existing dict; `json` unquoted is a variable name | `payload["format"] = "json"` (add a key with `dict[key] = value`) |
| Router: `problem==true AND retried>1` | Variables not read from state; SQL-style `AND`; comparison backwards | `"fix" if state["problems"] and state["retries"] < 1 else "write"`. An empty dict counts as false |
| `where` filter in retrieve | Didn't know Python's one-line if/else | `{"paper_id": paper_id} if paper_id else None` (like Java's `a ? b : c`) |
| first_chunk SQL: `SELECT page_no,text FROM chunks WHERE paper_id=?` | Missing ORDER BY and LIMIT; unclosed quote | `... ORDER BY chunk_index LIMIT 1`. Without ORDER BY, "first" is random |
| Where to put write_node | Unsure about file order | A function must be defined above the line that uses it when that line runs (graph section) |
| review.md identical after adding the checker | Opened the old file before the run finished, or file not saved | Save (`Ctrl+S`), wait for the run to end, check the terminal for `check:` lines |
| Pages printed out of order in the debug line | print() placed before sorted() | Print after sorting |

## Milestone 5 — Evaluation (done 1 Dec 2026)

### What I built
- `eval_sheet.py` → eval.csv: one row per (paper, field) = 35 cells to grade
- `eval_view.py` → eval_review.md: each claim next to the text of the page it cites
- `eval_judge.py` → eval_auto.csv: automatic grading with rules + an LLM judge
- `eval_metrics.py` → faithfulness, "not stated" accuracy, coverage, missed facts

### Key concepts
- **Faithfulness (groundedness):** does the cited page support the claim? Needs no domain expertise, unlike "is it correct?"
- **Three separate metrics:** a model that says "not stated" everywhere gets 100% faithfulness and 0% coverage, so one number can hide failure
- **LLM-as-a-judge:** the model grades claims against evidence; it must be validated against a human check before its numbers mean anything
- **Rules before LLM:** cheap deterministic checks run first (numbers on page, quote exists, word overlap); the LLM only handles the rest
- **JSON key order matters:** an LLM writes left to right, so `quote` must come before `verdict`, or it decides before reading the evidence
- **Temperature 0 ≠ fully deterministic** on a GPU: row 8 changed between runs → freeze one snapshot

### Results (7 papers, 35 cells)
| Metric | Value |
| --- | --- |
| Faithfulness | 88% (22/25) |
| "Not stated" accuracy | 50% (3/6) |
| Coverage | 83% (29/35) |
| Judge agreement with manual check | 72% → 88% → 92% |

- Weakest field: **limitation**, missed in 3 papers that do state one (Decoding SD, Online SD, RASD)
- Online SD: all cells uncited → flagged "⚠ unverified"
- Hardest error: row 21, words match but meaning is reversed; only a human catches it

### Problems faced and how I solved them
| # | Problem | Cause | Fix |
| --- | --- | --- | --- |
| 1 | eval.csv had the header text repeated in every row | Wrote `"paper_id"` strings instead of `e["paper_id"]` | Use the variables from the loop |
| 2 | `ConnectionRefusedError` (WinError 10061) | Ollama wasn't running | Start Ollama, check with `ollama list` |
| 3 | Grading every cell by hand was too hard | "Is it correct?" needs expert knowledge of each paper | Grade only faithfulness; code pulls the cited page text next to each claim |
| 4 | Verdicts typed as `C` | My label didn't match the script, which counts `S` | One fixed label set: S / N / ? / NS-ok / NS-miss |
| 5 | Judge v1 agreed only 72% (said N with a perfect quote) | JSON asked for the verdict before the quote | Ask for the quote first, then yes/no |
| 6 | Judge mixed up NS-ok / NS-miss | Backwards label names confused the model | Ask a plain yes/no; code maps it with `NS_MAP` |
| 7 | Good quotes flagged as not found | Raw text had hyphen splits like `fu- ture` | `norm()` compares letters and digits only |
| 8 | Judge copied the claim as its "evidence" | The LLM invents evidence when unsure | If the quote isn't on the page → verdict `?` |
| 9 | Judge said N to a word-for-word quote (rows 4, 5) | An 8B model's yes/no is noisy | Overlap rule: ≥80% of claim words in a found quote → `S` |
| 10 | Row 8 changed between runs | GPU non-determinism even at temperature 0 | Freeze one snapshot for reporting |
| 11 | Row 21 still wrong | Word overlap can't see a meaning flip | Known limitation, covered by the human spot-check |

### Interview line
"I evaluated my extractor for faithfulness with a rules-plus-LLM-judge pipeline. The judge started at 72% agreement with manual checks; fixing JSON key order, moving labels into code and adding deterministic checks got it to 92%. The extractor scored 88% faithfulness, and the eval showed that the limitation field was the weak spot."


## Milestone 5.5 — Limitation fix + re-wired checker (done Dec 2026)

### What I changed
- `limitation_chunks()` in agent.py: SQL `LIKE` finds chunks with "limitation", "future work", "we leave",
  ranks them by keyword count, and always adds the top 2 to each paper's context
- Prompt rule: "limitation" = a weakness of THIS paper, never of other papers
- `eval_metric.py`: new "supported" column + optional file argument (compare before/after runs)
- Re-wired the LangGraph edges: extract → check → (fix → check) → write

### Key concepts
- **Keyword search vs embeddings:** exact words authors really use ("limitation", "future work") beat semantic search,
  which matched intro sentences about *other* papers' limitations
- **Rank, don't take the first match:** the first hit is often in the intro; a real Limitations section scores highest
- **Measure before fixing:** I guessed context truncation; the prompt-token counts (3.6k–4.6k ≪ 8192) disproved it
- **Silent regressions:** a broken graph edge raised no error; only the eval metrics revealed it
- **Self-correction loop:** check → feedback → re-extract fixed 17/17 flagged citation problems in one retry

### Results (before → after)
| Metric | Before | After |
| --- | --- | --- |
| Limitation supported | 1/7 (really 0) | 4/7 |
| Limitation "not stated" though present | 3 | 0 |
| Supported cells (all fields) | 22/35 | 24/35 |
| Coverage | 83% | 94% |
| Uncited cells before the fix loop / after | — | 17 → 0 |
| Faithfulness (judge) | 88% | 83% (judge-noisy on "method") |
| Faithfulness (after human check) | 22/25 supported | 26/33 filled cells verified, 0 confirmed wrong, 7 unverifiable |

### Problems faced and how I solved them
| # | Problem | Cause | Fix |
| 12 | Judge marked correct "method" claims as N (rows 6, 23) | 8B judge is noisy on long paraphrases; once quoted the bibliography | Human audit of every N; report verified/unverifiable separately |
| 1 | `reverse=` unsure | `sort()` is ascending by default | `reverse=True` so the highest score comes first |
| 2 | `SyntaxError: f-string unmatched '['` | Python 3.11 can't nest the same quote type inside an f-string | Build the string in a variable first, outer `"` / inner `'` |
| 3 | `UnboundLocalError: chunks` | Added a line before the list existed | Put it after the list is created |
| 4 | `TypeError: dict += list` | `fc` is one chunk (dict), not a list | Collect `candidates` (list) first, then dedupe once |
| 5 | 3 whole papers lost their citations | Graph skipped check/fix (extract → write) | Re-wired edges: extract → check → fix → check → write |
| 6 | Would have crashed with `KeyError: 'retries'` | `invoke` didn't set the starting state | `workflow.invoke({..., "retries": 0})` |
| 7 | Wrong guess: "context truncation" | Didn't measure first | Read the prompt-token counts: well below 8192, so I reverted `num_ctx` |
| 8 | `ConnectionRefusedError` (WinError 10061) | Ollama had stopped | Start Ollama, check with `ollama list` |
| 9 | `KeyboardInterrupt` during the import | Interrupted the slow first LangGraph import | Wait 10–30 s |
| 10 | Chained commands ran the judge on stale data | PowerShell runs the next line even after a crash | Run one command at a time |
| 11 | Judge quoted a bibliography line | Late-page limitation chunks run into the references | Known limitation, covered by the human check |

### Interview line
"My eval showed the limitation field was the weak spot, so I added keyword-ranked retrieval of each paper's Limitations
section: supported limitations went from 0 to 4 of 7. The same eval caught a silent regression where a graph edge skipped
my citation checker; re-wiring it let the self-correction loop fix 17 of 17 uncited cells in one retry."

## Milestone 6 — Web app with background jobs (done 10 Dec 2026)

### What I built
- `pipeline.py`: `run_pipeline(topic)`, the whole flow as one function; every step is incremental (skips work already done)
- `server.py`: FastAPI, with `/health`, `POST /jobs`, `GET /jobs`, `/jobs/{id}`, `/jobs/{id}/review`, `/jobs/{id}/papers`, and `/` (the page)
- `worker.py`: background thread, FIFO job queue in SQLite, progress updates, crash recovery, friendly errors
- `static/index.html`: topic box, live progress (polling every 3 s), cited table, recent jobs
- New tables: `jobs` (lifecycle + CHECK constraint), `job_papers` (N:M junction)

### Key concepts
- **Function vs script:** a server needs callable functions, not `__main__` blocks
- **Idempotent pipeline:** running a topic twice re-downloads nothing → makes crash recovery safe
- **HTTP:** routes, GET vs POST, status codes 200/201/404/409/422, Pydantic validation, path parameters
- **Producer–consumer (OS):** API produces jobs, one worker consumes them; atomic claim (`UPDATE ... WHERE status='queued'` + `rowcount`)
- **One worker on purpose:** one local GPU; parallel workers would fight over Ollama
- **FIFO vs starvation:** worker takes `ORDER BY job_id ASC`; the UI list shows `DESC`
- **WAL mode:** the page can read job status while the worker writes
- **Contracts:** the DB, API and page must use the same exact words (`done`, not `success`)
- **XSS:** escape outside text before inserting it into HTML (same idea as `?` placeholders for SQL)
- **Robustness:** crash recovery, fail fast, skip bad items, retry transient errors with backoff, friendly messages

### Results
- New topics end-to-end from the browser: RAG (8/8 papers reviewed), knowledge distillation (7), GNN (7)
- API stays responsive during jobs (status polled every 3 s while the agent runs)
- All robustness tests passed: crash recovery, Ollama down, no results, 404 PDF, arXiv connection drop

### Problems faced and how I solved them
| # | Problem | Cause | Fix |
| --- | --- | --- | --- |
| 1 | Re-chunking would leave stale vectors in Chroma | `DELETE FROM chunks` + AUTOINCREMENT gives new ids | Incremental steps: only chunk/index what's new |
| 2 | Replaced the whole query for a 2-word blank | Dropped `IN (...)` → wrong papers + binding-count error | Edit only the blank (`IS NULL`) |
| 3 | `IndentationError` in `run_pipeline` | `if job_id` block indented too far | Align with surrounding code (8 spaces) |
| 4 | Agent still searched all papers | `invoke` didn't pass `paper_ids` | `invoke({..., "paper_ids": ids})` |
| 5 | `GET / 404` | No page route yet | Added `/` serving `static/index.html` |
| 6 | `422 int_parsing` on `/jobs/N/review` | Typed the placeholder `N` | Use the real id; type hints validate input |
| 7 | "ascending" for newest-first; DESC for the worker | Mixed up display order and queue order | Display `DESC`, worker `ASC` (FIFO, no starvation) |
| 8 | Wanted "5xx" / "success" / "retrying" as job status | Confused HTTP codes with DB values | Only the 4 CHECK values: queued/running/done/failed |
| 9 | Couldn't find the server terminal | Several terminals open | The terminal running uvicorn = the server; use a 2nd one for commands |
| 10 | `⚠ unverified: ⚠ unverified:` | `repair()` mutated in place and ran twice | Made `repair()` idempotent; tested by calling it twice |
| 11 | Status line showed old text | Browser cached the old page | `Ctrl+F5` hard refresh |
| 12 | Quantum topic found nothing | Search limited to cs.CL / cs.LG | Friendly "try a broader topic"; app scoped to ML/NLP |
| 13 | One 404 PDF failed the whole job | No per-paper error handling | Fallback to unversioned URL, else skip the paper |
| 14 | "Could not reach arXiv" | arXiv API drops connections | Retry with backoff (5 s, 10 s); don't retry permanent errors |
| 15 | Only 5 of 8 papers reviewed | Papers chosen from top-12 chunks; my edit wasn't applied | `extract_node` uses all job `paper_ids` |
| 16 | Jobs stuck `running` after Ctrl+C | Nobody resets them | Re-queue `running` jobs at startup |
| 17 | Ollama-down error only after downloads | Ollama was first used late in the pipeline | Fail fast: check Ollama before starting |

### Interview lines
- "Long LLM jobs run in a background worker with job state in SQLite, so the API answers instantly and the page polls progress."
- "Because every pipeline step is idempotent, crash recovery is just re-queuing — finished work is skipped."
- "Real arXiv data broke my pipeline twice — a withdrawn PDF and API connection drops — so I added per-paper skipping and retry with backoff."