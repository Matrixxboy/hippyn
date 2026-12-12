---
title: "Extractors API"
---

# Extractors API

```python
from hippyn import register_extractor, unregister_extractor, ExtractorRegistry
from hippyn.filetypes import extract_file, supported_extensions
```

(`register_extractor`, `unregister_extractor`, and `ExtractorRegistry` are also importable from `hippyn.filetypes`.)

- `extract_file(path, *, describe_images=True, generate_srt=False)` — same router `Memory.add` uses by default. Checks `ExtractorRegistry` before built-in routers.
- `supported_extensions()` — sorted list of wired + registered suffixes (including loaded plugins).
- `register_extractor(extension, fn_or_instance)` — register a callable or `.extract(path)` object for an extension (leading dot optional, e.g. `".tsv"` or `"tsv"`).
- `unregister_extractor(extension)` — remove and return a registered extractor.
- `ExtractorRegistry.clear()` — clear all registered extractors and reset plugin discovery state.
- `ExtractorRegistry.load_plugins(force=False)` — discover installed `hippyn.extractors` entry-point plugins without overwriting explicit runtime registrations.

`DocumentData` fields: `metadata`, `sections`, `tables`, `images`, `text`, `raw_text`, `language`, `summary`, `transcripts`, `validation`.

Helper: `hippyn.utils.outputSturcture.build_document`.
