---
title: "HIPPYN"
description: "AI Memory & Knowledge Engine — Read. Understand. Connect. Remember."
---

# HIPPYN

### AI Memory & Knowledge Engine

**Read. Understand. Connect. Remember.**

Inspired by the *Hippocampus*, **HIPPYN** is a **Python library** that gives an AI agent long-term memory over files and free-text facts. You pick embeddings, pick a store, then call `add` / `add_text` / `search` / `delete`.

It is **not** a hosted service, **not** a chat UI, and **not** an LLM. You retrieve chunks, then you pass those chunks into your own model.

```python
from hippyn import Memory
from hippyn.embeddings import HuggingFaceEmbeddings
from hippyn.vectorstores import InMemoryStore

embeddings = HuggingFaceEmbeddings(model="BAAI/bge-small-en-v1.5")
memory = Memory(embeddings=embeddings, store=InMemoryStore(embeddings))

memory.add_text("User prefers dark mode.", memory_type="semantic", source_id="prefs")
hits = memory.search("what theme does the user want?", top_k=3)
memory.close()
```

## Core philosophy

- **Read** — Extract information from diverse files and data sources.
- **Understand** — Interpret content and identify meaningful information.
- **Connect** — Build relationships between concepts, including knowledge-graph formats.
- **Remember** — Preserve structured knowledge for contextual retrieval and future use.

## What it does

| You need | HIPPYN does |
|---|---|
| Agent long-term memory | `add_text` for facts, chat turns, procedures (`semantic` / `episodic` / `procedural`) |
| RAG over files | `add("report.pdf")` then `search("what is the revenue?")` |
| Hybrid retrieval | Dense vectors (HNSW or pgvector) + sparse keywords (BM25 or Postgres `tsvector`), fused with RRF |
| Tight context | Default `top_k=3` and neighbor-window expansion, not five full files |
| Explicit config | You pass the embedding model and DSN. Nothing is silently defaulted. |

## Install

```bash
pip install hippyn
```

A bare install only includes `python-dotenv`. To construct `Memory` you need an extra:

```bash
pip install "hippyn[memory]"
```

See [Installation](./installation.md) for every extra (`postgres`, `extractors`, `openai`, `audio`, `all`).

## Documentation map

| Section | Start here |
|---|---|
| Get started | [Installation](./installation.md) · [Quickstart](./quickstart.md) · [Configuration](./configuration.md) |
| How it works | [Concepts](./concepts/overview.md) · [Architecture](./concepts/architecture.md) · [Hybrid search](./concepts/hybrid-search.md) |
| Every use case | [Use cases](./use-cases/index.md) |
| API | [`Memory`](./api/memory.md) · [Embeddings](./api/embeddings.md) · [Stores](./api/vectorstores.md) |
| Live demos | [DemoCodeLive](https://github.com/Matrixxboy/hippyn/tree/main/DemoCodeLive) |
| Internal architecture notes | [docBook](https://github.com/Matrixxboy/hippyn/tree/main/docBook) |

## Public API surface

From `hippyn`:

- `Memory`, `MemoryConfig`, `build_retrieval_stack`
- `register_extractor`, `unregister_extractor`, `ExtractorRegistry`
- `HuggingFaceEmbeddings`, `OpenAIEmbeddings`, `FakeEmbeddings`, `Embeddings`
- `InMemoryStore`, `PostgresStore`
- `ConfigurationError`

Source version: **0.2.1** (`__version__` matches `pyproject.toml`). Python **3.10+**. License: MIT.

**Inspired by human memory. Engineered for artificial intelligence.**  
Developed by **Matrixxboy (Utsav Lankapati)** · An independent technology project by **The World Of Matrix (TWOM)**.

## Live demo project

Runnable scripts that import the installed **`hippyn`** package (not this repo’s `src/`):

[`DemoCodeLive/`](https://github.com/Matrixxboy/hippyn/tree/main/DemoCodeLive)

```bash
cd DemoCodeLive
python -m venv .venv
.venv/Scripts/activate   # Windows
pip install "hippyn[memory]"
python run_all.py
```
