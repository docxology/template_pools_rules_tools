"""Resolve project manuscript paths without Template infrastructure."""

from pathlib import Path

__all__ = ["manuscript_source_dir"]


def manuscript_source_dir(project_root: Path) -> Path:
    """Use the maintained docs/manuscript layout and support legacy trees."""
    canonical = project_root / "docs" / "manuscript"
    legacy = project_root / "manuscript"
    if canonical.is_dir() or not legacy.is_dir():
        return canonical
    return legacy
