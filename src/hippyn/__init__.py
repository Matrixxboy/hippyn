"""HIPPYN — composable hybrid memory / RAG for agents.

Install::

    pip install hippyn[postgres,embeddings,extractors]

Quick start::

    from hippyn import Memory
    from hippyn.embeddings import HuggingFaceEmbeddings
    from hippyn.vectorstores import PostgresStore

    embeddings = HuggingFaceEmbeddings(model="BAAI/bge-small-en-v1.5")
    memory = Memory(
        embeddings=embeddings,
        store=PostgresStore(
            connection="postgresql://user:pass@localhost:5432/hippyn",
            embeddings=embeddings,
        ),
    )
    memory.add("report.pdf")
    memory.add_text("User prefers dark mode.", memory_type="semantic")
    print(memory.search("what is the revenue?"))
"""

from __future__ import annotations

from typing import Any

__version__ = "0.2.1"

__all__ = [
    "Memory",
    "MemoryConfig",
    "Embeddings",
    "HuggingFaceEmbeddings",
    "FakeEmbeddings",
    "OpenAIEmbeddings",
    "PostgresStore",
    "InMemoryStore",
    "ConfigurationError",
    "ExtractorRegistry",
    "register_extractor",
    "unregister_extractor",
    "build_retrieval_stack",
]


def __getattr__(name: str) -> Any:
    if name == "Memory":
        from hippyn.memory import Memory

        return Memory
    if name == "MemoryConfig":
        from hippyn.config import MemoryConfig

        return MemoryConfig
    if name in {"Embeddings", "HuggingFaceEmbeddings", "FakeEmbeddings", "OpenAIEmbeddings"}:
        from hippyn import embeddings as _embeddings

        return getattr(_embeddings, name)
    if name in {"PostgresStore", "InMemoryStore"}:
        from hippyn import vectorstores as _stores

        return getattr(_stores, name)
    if name == "ConfigurationError":
        from hippyn.utils.exceptions import ConfigurationError

        return ConfigurationError
    if name == "build_retrieval_stack":
        from hippyn.api import build_retrieval_stack

        return build_retrieval_stack
    if name in {"ExtractorRegistry", "register_extractor", "unregister_extractor"}:
        from hippyn.filetypes import registry as _registry

        return getattr(_registry, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
