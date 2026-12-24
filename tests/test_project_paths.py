"""Regression tests for the shared docs/manuscript path resolver."""

from __future__ import annotations

import pathlib

from template_pools_rules_tools.figures import cover_figure, figures, rule_hierarchy_figure
from template_pools_rules_tools.project_paths import manuscript_source_dir

PROJECT = pathlib.Path(__file__).resolve().parents[1]


def test_manuscript_source_dir_prefers_docs_then_legacy(tmp_path: pathlib.Path) -> None:
    project = tmp_path / "project"
    (project / "manuscript").mkdir(parents=True)
    assert manuscript_source_dir(project) == project / "manuscript"
    (project / "docs" / "manuscript").mkdir(parents=True)
    assert manuscript_source_dir(project) == project / "docs" / "manuscript"


def test_manuscript_source_dir_defaults_to_docs_when_absent(tmp_path: pathlib.Path) -> None:
    assert manuscript_source_dir(tmp_path) == tmp_path / "docs" / "manuscript"


def test_package_figure_defaults_resolve_docs_manuscript_figures() -> None:
    expected = PROJECT / "docs" / "manuscript" / "figures"
    assert figures._default_output_dir() == expected
    assert cover_figure._default_output_dir() == expected
    assert rule_hierarchy_figure._default_output_dir() == expected
