# How to Add Custom File Extractors

HIPPYN supports 60 extensions out of the box, and you can add support for any custom or unsupported format (like `.tsv`, `.myext`, or an internal XML schema) using the **Extractor Plugin Registry** without forking the SDK.

## 1. Create a Custom Extractor

Extractors should return a `DocumentData` object from `hippyn.utils.models`. The `build_document` helper makes this straightforward.

```python
from pathlib import Path
from hippyn.utils.outputSturcture import build_document

class MyCustomExtractor:
    def extract(self, path: Path, **kwargs):
        content = path.read_text(encoding="utf-8")
        parsed_text = f"Parsed custom file: {content.strip()}"
        return build_document(
            path=path,
            text=parsed_text,
            extra_metadata={"file_type": "myext", "parser": "MyCustomExtractor"},
        )
```

You can also use a simple function instead of a class:

```python
def extract_tsv(path: Path):
    lines = [line.replace("\t", " | ") for line in path.read_text(encoding="utf-8").splitlines()]
    return build_document(path, "\n".join(lines), extra_metadata={"file_type": "tsv"})
```

## 2. Register the Extractor

Use `register_extractor` from `hippyn` (or `hippyn.filetypes`). Leading dots are optional (`".tsv"` and `"tsv"` normalize to `".tsv"`):

```python
from hippyn import register_extractor, unregister_extractor

# Register a class instance or function
register_extractor(".myext", MyCustomExtractor())
register_extractor(".tsv", extract_tsv)

# Remove later if needed
# unregister_extractor(".myext")
```

## 3. Use HIPPYN as Normal

Once registered, `Memory.add()` and `Memory.extract()` automatically route files with your custom extension to your extractor:

```python
from hippyn import Memory
from hippyn.embeddings import FakeEmbeddings

memory = Memory(embeddings=FakeEmbeddings(dim=8), backend="memory")
memory.add("data/custom_file.myext")
hits = memory.search("your query")
```

## 4. Packaging Reusable Plugins (Entry Points)

To distribute extractors as a standalone `pip`-installable package, declare the `hippyn.extractors` entry-point group in the plugin's `pyproject.toml`:

```toml
[project.entry-points."hippyn.extractors"]
".tsv" = "my_hippyn_plugin:extract_tsv"
```

HIPPYN automatically discovers installed entry-point plugins on the first `extract_file()` or `supported_extensions()` call. Explicit runtime calls to `register_extractor()` always take precedence over entry-point plugins.

## Fallbacks and Overrides

You can override built-in extractors by registering a custom one for an existing extension:

```python
register_extractor(".pdf", MyBetterPDFExtractor())
```
