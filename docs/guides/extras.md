---
title: "Optional extras"
---

# Optional extras

Copied from `pyproject.toml` extras. Install only what you use.

```bash
pip install hippyn
pip install "hippyn[memory]"
pip install "hippyn[postgres,memory,extractors]"
pip install "hippyn[all]"
```

See the table in [Installation](../installation.md).

`extractors` is an alias of `all-extractors`. Granular extras: `pdf`, `docx`, `pptx`, `excel`, `images`, `html`, `knowledge`, `yaml`.
