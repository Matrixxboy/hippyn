"""11 — PostgresStore when DATABASE_URL is set."""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from hippyn import Memory
from hippyn.embeddings import FakeEmbeddings
from hippyn.vectorstores import PostgresStore

SAMPLES = Path(__file__).resolve().parent.parent / "samples"


def main() -> None:
    dsn = os.getenv("DATABASE_URL")
    if not dsn:
        print("SKIP: set DATABASE_URL to run Postgres demo")
        return
    embeddings = FakeEmbeddings(dim=8)
    memory = Memory(
        embeddings=embeddings,
        store=PostgresStore(
            connection=dsn,
            embeddings=embeddings,
            table_name="hippyn_demolive",
        ),
    )
    print(memory.add(SAMPLES / "notes.txt"))
    print(memory.search("revenue", top_k=1))
    memory.close()


if __name__ == "__main__":
    main()
