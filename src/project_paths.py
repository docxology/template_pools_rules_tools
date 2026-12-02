"""Resolve project manuscript and resource paths without Template infrastructure."""

from pathlib import Path

__all__ = ["manuscript_source_dir", "resource_templates_dir"]


def manuscript_source_dir(project_root: Path) -> Path:
    """Use the maintained layout and support existing callers with legacy trees."""
    canonical = project_root / "docs" / "manuscript"
    legacy = project_root / "manuscript"
    if canonical.is_dir() or not legacy.is_dir():
        return canonical
    return legacy


def resource_templates_dir(module_path: Path, layer: str) -> Path:
    """Prefer bundled templates, then the shared layer in the monorepo layout."""
    parents = module_path.resolve().parents
    bundled = parents[1] / "_template_resources" / layer / "templates"
    if bundled.is_dir() or len(parents) <= 4:
        return bundled
    return parents[4] / layer / "templates"
