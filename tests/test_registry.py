from pathlib import Path
from types import SimpleNamespace

import pytest

from hippyn import (
    ExtractorRegistry,
    Memory,
    register_extractor,
    unregister_extractor,
)
from hippyn.embeddings import FakeEmbeddings
from hippyn.filetypes import extract_file, supported_extensions
from hippyn.utils.outputSturcture import build_document


class DummyExtractor:
    def extract(self, path: Path, **kwargs):
        return {"extracted": True, "path": str(path), "type": "dummy_class"}


def dummy_extractor_func(path: Path, **kwargs):
    return {"extracted": True, "path": str(path), "type": "dummy_func"}


@pytest.fixture(autouse=True)
def _clean_dummy_extensions():
    for ext in (".dummy1", ".dummy2", ".tsv_demo", ".nodot", ".ep_ext"):
        unregister_extractor(ext)
    ExtractorRegistry._plugins_loaded = False
    yield
    for ext in (".dummy1", ".dummy2", ".tsv_demo", ".nodot", ".ep_ext"):
        unregister_extractor(ext)
    ExtractorRegistry._plugins_loaded = False


def test_registry_class_extractor(tmp_path):
    test_file = tmp_path / "test.dummy1"
    test_file.touch()

    register_extractor(".dummy1", DummyExtractor())
    assert ".dummy1" in ExtractorRegistry.supported_extensions()

    result = extract_file(test_file)
    assert result["extracted"] is True
    assert result["type"] == "dummy_class"


def test_registry_func_extractor(tmp_path):
    test_file = tmp_path / "test.dummy2"
    test_file.touch()

    register_extractor(".dummy2", dummy_extractor_func)
    assert ".dummy2" in ExtractorRegistry.supported_extensions()

    result = extract_file(test_file)
    assert result["extracted"] is True
    assert result["type"] == "dummy_func"


def test_registry_normalizes_missing_dot_and_unregisters(tmp_path):
    test_file = tmp_path / "sample.nodot"
    test_file.write_text("hello", encoding="utf-8")

    register_extractor("NoDot", lambda p: build_document(p, p.read_text(encoding="utf-8")))
    assert ".nodot" in supported_extensions()
    doc = extract_file(test_file)
    assert doc.text == "hello"

    removed = unregister_extractor("nodot")
    assert removed is not None
    assert ".nodot" not in ExtractorRegistry.supported_extensions()


def test_registry_rejects_invalid_inputs():
    with pytest.raises(ValueError):
        register_extractor("   ", dummy_extractor_func)
    with pytest.raises(TypeError):
        register_extractor(".dummy1", "not-callable")  # type: ignore[arg-type]


def test_registry_loads_entrypoint_plugins_and_respects_runtime_override(monkeypatch, tmp_path):
    def ep_extractor(path: Path):
        return build_document(path, f"EP:{path.read_text(encoding='utf-8')}")

    fake_ep = SimpleNamespace(name=".ep_ext", load=lambda: ep_extractor)
    monkeypatch.setattr(
        "hippyn.filetypes.registry.metadata.entry_points",
        lambda group=None: [fake_ep] if group == "hippyn.extractors" else [],
    )

    f = tmp_path / "item.ep_ext"
    f.write_text("payload", encoding="utf-8")
    assert ".ep_ext" in supported_extensions()
    assert extract_file(f).text == "EP:payload"

    # Explicit runtime registration must win even if plugins are reloaded
    register_extractor(".ep_ext", lambda p: build_document(p, "RUNTIME"))
    loaded = ExtractorRegistry.load_plugins(force=True)
    assert loaded == []
    assert extract_file(f).text == "RUNTIME"


def test_registry_integrates_with_memory_add_and_search(tmp_path):
    tsv_file = tmp_path / "notes.tsv_demo"
    tsv_file.write_text("term\tmeaning\nhippocampus\tbrain memory center\n", encoding="utf-8")

    def extract_tsv(path: Path):
        lines = [line.replace("\t", ": ") for line in path.read_text(encoding="utf-8").splitlines()]
        return build_document(path, "\n".join(lines), extra_metadata={"file_type": "tsv_demo"})

    register_extractor(".tsv_demo", extract_tsv)
    memory = Memory(embeddings=FakeEmbeddings(dim=8), backend="memory")
    try:
        stats = memory.add(tsv_file)
        assert stats["chunks"] >= 1
        hits = memory.search("hippocampus memory center", top_k=2)
        assert len(hits) >= 1
        assert "hippocampus" in hits[0]["chunk_text"]
    finally:
        memory.close()
