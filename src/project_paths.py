"""Resolve project manuscript and resource paths without Template infrastructure."""

from pathlib import Path

from .template_pools_rules_tools.project_paths import manuscript_source_dir

__all__ = ["manuscript_source_dir", "resource_templates_dir"]


def resource_templates_dir(module_path: Path, layer: str) -> Path:
    """Prefer bundled templates, then the shared layer in the monorepo layout."""
    parents = module_path.resolve().parents
    bundled = parents[1] / "_template_resources" / layer / "templates"
    if bundled.is_dir() or len(parents) <= 4:
        return bundled
    return parents[4] / layer / "templates"
