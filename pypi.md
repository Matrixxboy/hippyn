# HIPPYN

### AI Memory & Knowledge Engine

**Read. Understand. Connect. Remember.**

HIPPYN lets an agent remember files and free-text facts with composable building blocks: pick embeddings, pick a store, then `add` / `search` / `delete`. It is a Python library — not an LLM, not a chat UI, and not a hosted service.

Inspired by the *Hippocampus*, HIPPYN transforms information from multiple sources and file formats into structured, searchable knowledge — chunking documents, storing **dense vectors** (semantic) plus a **keyword index** (BM25 or Postgres full-text), and retrieving a small context window with hybrid search, optional rerank, and neighbor expansion.

- [Website](https://matrixxboy.github.io/hippyn/)
- [GitHub](https://github.com/Matrixxboy/hippyn)
- [Documentation](https://github.com/Matrixxboy/hippyn/blob/main/docs/index.md)

---

## Core Philosophy

- **Read** — Extract information from diverse files and data sources.
- **Understand** — Interpret content and identify meaningful information.
- **Connect** — Build relationships between concepts, including knowledge-graph formats.
- **Remember** — Preserve structured knowledge for contextual retrieval and future use.

---

## Why use it

| You need | HIPPYN does |
|---|---|
| Agent long-term memory | `add_text` for facts, chat turns, procedures (`semantic` / `episodic` / `procedural`) |
| RAG over files | `add("report.pdf")` then `search("what is the revenue?")` |
| Hybrid retrieval | Dense (HNSW or pgvector) + sparse (BM25 or Postgres `tsvector`), fused with RRF |
| Tight context | Default `top_k=3` and neighbor-window expansion, not five full files |
| No silent secrets | You pass the embedding model and DSN. Nothing is defaulted. |

---

## Install

Python **3.10+**. A bare `pip install hippyn` only installs `python-dotenv`. From **0.2.1**, importing `Memory` no longer requires Pillow. `InMemoryStore` still needs `[local]` or `[memory]` (`hnswlib` + `rank-bm25`). On Windows, `hnswlib` compiles from source (Microsoft C++ Build Tools).

```bash
pip install hippyn[memory]
```

Postgres + file extractors:

```bash
pip install hippyn[postgres,memory,extractors]
```

| Extra | Enables |
|---|---|
| `memory` | in-process HNSW + BM25 + Sentence-Transformers (minimum to construct `Memory`) |
| `local` | HNSW + BM25 |
| `embeddings` | HuggingFace / Sentence-Transformers |
| `postgres` | PostgreSQL + pgvector |
| `extractors` | PDF, Office, HTML, CSV, images, RDF, … |
| `openai` | OpenAI embeddings and vision |
| `audio` | Whisper transcription |
| `all` | everything above |

---

## Quick start

```python
from hippyn import Memory
from hippyn.embeddings import HuggingFaceEmbeddings
from hippyn.vectorstores import InMemoryStore

embeddings = HuggingFaceEmbeddings(model="BAAI/bge-small-en-v1.5")
memory = Memory(embeddings=embeddings, store=InMemoryStore(embeddings))

memory.add_text("User prefers dark mode.", memory_type="semantic", source_id="prefs")
hits = memory.search("what theme does the user want?", top_k=3)
memory.delete("prefs")
memory.close()
```

Files:

```python
memory.add("report.pdf")
hits = memory.search("what is the revenue?", memory_type="semantic")
print(memory.list_sources())
```

Postgres:

```python
import os
from hippyn.vectorstores import PostgresStore

embeddings = HuggingFaceEmbeddings(model=os.environ["EMBEDDING_MODEL"])
memory = Memory(
    embeddings=embeddings,
    store=PostgresStore(connection=os.environ["DATABASE_URL"], embeddings=embeddings),
)
```

Or from the environment (`EMBEDDING_MODEL` required; `DATABASE_URL` when `HIPPYN_BACKEND=postgres`):

```python
from hippyn import Memory
memory = Memory.from_env()
```

---

## Agent memory

```python
memory.add_text("Shipped hybrid search.", memory_type="episodic", session_id="2026-09-03")
memory.add_text("Always cite source_path.", memory_type="procedural")
memory.search("how should answers be cited?", memory_type="procedural")
```

`session_id` and `memory_type` are exact-match payload filters.

---

## What it can ingest

PDF, DOCX, PPTX, TXT, Markdown, HTML, EPUB, CSV, Excel (`.xlsx`), JSON (FHIR / GeoJSON / chat sniff), YAML, XML, SQL, images, video, audio (`[audio]`), source code, SCORM, knowledge graphs, GeoJSON, email (`.eml` / `.mbox`), chat exports, and `.log` files.

Generic `.zip` and BIFF `.xls` are not supported. Convert spreadsheets to `.xlsx`.

Plug in your own extractor:

```python
memory = Memory(embeddings=embeddings, extract_file=my_extractor)
```

---

## Identity & Links

**Inspired by human memory. Engineered for artificial intelligence.**

Developed by **Matrixxboy (Utsav Lankapati)** — An independent technology project by **The World Of Matrix (TWOM)**.

- Source: [github.com/Matrixxboy/hippyn](https://github.com/Matrixxboy/hippyn)
- Full API: [docs](https://github.com/Matrixxboy/hippyn/blob/main/docs/index.md)
- License: MIT
