"""Extractor Plugin Registry for dynamically registering filetype extractors."""

from __future__ import annotations

from importlib import metadata
from typing import Callable, Dict, Optional

ENTRY_POINT_GROUP = "hippyn.extractors"


def _normalize_extension(extension: str) -> str:
    """Normalize a file extension to lowercase with a leading dot (e.g., '.tsv')."""
    ext = (extension or "").strip().lower()
    if not ext:
        raise ValueError("Extension must be a non-empty string (e.g., '.tsv')")
    return ext if ext.startswith(".") else f".{ext}"


def _validate_extractor(extractor_func: Callable) -> None:
    if not callable(extractor_func) and not callable(getattr(extractor_func, "extract", None)):
        raise TypeError(
            "Extractor must be a callable or an object with an .extract(path) method"
        )


class ExtractorRegistry:
    """Global registry mapping file extensions to custom extractor callables or objects."""

    _extractors: Dict[str, Callable] = {}
    _plugins_loaded: bool = False

    @classmethod
    def register(cls, extension: str, extractor_func: Callable) -> None:
        """Register a new extractor function or `.extract(path)` object for an extension."""
        _validate_extractor(extractor_func)
        cls._extractors[_normalize_extension(extension)] = extractor_func

    @classmethod
    def unregister(cls, extension: str) -> Optional[Callable]:
        """Remove and return a registered extractor for an extension, if present."""
        return cls._extractors.pop(_normalize_extension(extension), None)

    @classmethod
    def clear(cls) -> None:
        """Remove all dynamically registered extractors and reset plugin discovery state."""
        cls._extractors.clear()
        cls._plugins_loaded = False

    @classmethod
    def load_plugins(cls, *, force: bool = False) -> list[str]:
        """
        Discover and register installed ``hippyn.extractors`` entry-point plugins.

        Explicit runtime registrations take precedence and are never overwritten.
        Returns the list of extensions newly registered from entry points.
        """
        if cls._plugins_loaded and not force:
            return []

        loaded: list[str] = []
        cls._plugins_loaded = True
        for ep in metadata.entry_points(group=ENTRY_POINT_GROUP):
            ext = _normalize_extension(ep.name)
            if ext in cls._extractors:
                continue
            plugin = ep.load()
            _validate_extractor(plugin)
            cls._extractors[ext] = plugin
            loaded.append(ext)
        return loaded

    @classmethod
    def get_extractor(cls, extension: str) -> Optional[Callable]:
        """Get the registered extractor for a specific extension."""
        if not extension or not str(extension).strip():
            return None
        cls.load_plugins()
        return cls._extractors.get(_normalize_extension(extension))

    @classmethod
    def supported_extensions(cls) -> list[str]:
        """List all supported extensions registered in the plugin registry."""
        cls.load_plugins()
        return sorted(cls._extractors.keys())


def register_extractor(extension: str, extractor_func: Callable) -> None:
    """Register a custom extractor globally for ``extension`` (e.g., '.tsv' or 'tsv')."""
    ExtractorRegistry.register(extension, extractor_func)


def unregister_extractor(extension: str) -> Optional[Callable]:
    """Unregister a custom extractor globally for ``extension``."""
    return ExtractorRegistry.unregister(extension)
