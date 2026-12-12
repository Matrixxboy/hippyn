---
title: "Architecture"
---

# Architecture

Public usage lives in this `docs/` tree. This page is the website-facing architecture (merged from `docBook/07-system-architecture.md`).

## High level

```mermaid
flowchart TD
    User["Agent / your app"] --> Memory["Memory facade"]
    Memory --> Extract["filetypes.extract_file"]
    Memory --> Emb["Embeddings"]
    Memory --> Store["InMemoryStore or PostgresStore"]
    Extract --> Doc["DocumentData"]
    Doc --> Ingest["IngestionPipeline"]
    Emb --> Ingest
    Ingest --> Dense["Dense index"]
    Ingest --> Sparse["Sparse index"]
    Ingest --> DS["DocumentStore adjacency"]
    User --> Search["RetrievalPipeline"]
    Search --> Hybrid["HybridSearchEngine RRF"]
    Hybrid --> Dense
    Hybrid --> Sparse
    Search --> DS
```

## Packages

| Package | Role |
|---|---|
| `hippyn.memory` | `Memory` facade: `add`, `add_text`, `search`, `delete`, `list_sources` |
| `hippyn.api` | `build_retrieval_stack`, re-exports |
| `hippyn.embeddings` | `Embeddings` ABC, HuggingFace / OpenAI / Fake |
| `hippyn.vectorstores` | `InMemoryStore`, `PostgresStore`, `VectorStoreBundle` |
| `hippyn.config` | `MemoryConfig`, env / DSN resolution |
| `hippyn.filetypes` | Extractors + `ExtractorRegistry` |
| `hippyn.processes` | Ingestion, retrieval, document store, chunking, memory scoring |
| `hippyn.vectorDB` | HNSW, BM25, Postgres indexes, hybrid RRF |
| `hippyn.utils` | `DocumentData`, exceptions, optional AI providers |

## Stores

**In-memory:** `HNSWDenseIndex` + `BM25SparseIndex`. Volatile. `max_elements` is fixed at index creation.

**Postgres:** one table (default `hippyn_chunks`) with `vector(dim)` + `tsvector`. `dim` is `embeddings.dimension`. Changing embedding width requires a new table (or drop/recreate).

## There is no HTTP API in this package

HIPPYN 0.2.0 on PyPI is a **library**. HTTP routes, if any, belong to a separate app that *uses* this package. Do not document REST endpoints that are not in `src/hippyn`.

## Related

- [System capabilities](https://github.com/Matrixxboy/hippyn/blob/main/docBook/04-system-capabilities.md)
- [Core workflows](https://github.com/Matrixxboy/hippyn/blob/main/docBook/08-core-workflows.md)
