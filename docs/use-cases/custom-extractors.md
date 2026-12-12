---
title: "Custom extractors"
---

# Use case: custom extractors

Two extension points exist in HIPPYN.

## 1. Plugin Registry (per extension)

```python
from pathlib import Path
from hippyn import register_extractor, unregister_extractor
from hippyn.utils.outputSturcture import build_document

def extract_myext(path: Path):
    text = path.read_text(encoding="utf-8")
    return build_document(path, text, extra_metadata={"file_type": "myext"})

register_extractor(".myext", extract_myext)
memory.add("data/file.myext")

# Remove when no longer needed:
# unregister_extractor(".myext")
```

A class with `.extract(path)` also works, and leading dots are optional (`"myext"` normalizes to `".myext"`). The registry is checked **before** built-in routers, so you can also override existing types like `.pdf`.

Third-party packages can also auto-register extractors via the `hippyn.extractors` entry-point group in `pyproject.toml`:

```toml
[project.entry-points."hippyn.extractors"]
".tsv" = "my_plugin:extract_tsv"
```

## 2. Constructor router

```python
memory = Memory(embeddings=embeddings, extract_file=my_full_router)
```

`my_full_router` replaces **all** routing for that `Memory` instance. It must accept `describe_images` and `generate_srt` keyword arguments (see `Memory.extract`).

Extractors must return `DocumentData` (`hippyn.utils.models`).

Demo: `DemoCodeLive/demos/07_custom_extractor.py`.
