"""Guards against invalid publication identifiers in the manuscript config."""

from __future__ import annotations

import json
import pathlib
import re

import yaml

PROJECT = pathlib.Path(__file__).resolve().parents[1]
ARXIV_ID = re.compile(r"^(?P<yymm>\d{4})\.(?P<num>\d{5})(?:v\d+)?$")


def test_citations_describe_the_published_edition() -> None:
    config = yaml.safe_load((PROJECT / "docs/manuscript/config.yaml").read_text(encoding="utf-8"))
    publication = config["publication"]
    version = publication["last_published_version"]
    citation = yaml.safe_load((PROJECT / "CITATION.cff").read_text(encoding="utf-8"))
    assert citation["version"] == version
    for name in ("codemeta.json", ".zenodo.json"):
        metadata = json.loads((PROJECT / name).read_text(encoding="utf-8"))
        assert metadata["version"] == version, name


def test_manuscript_config_has_no_invalid_arxiv_placeholder() -> None:
    config = yaml.safe_load(
        (PROJECT / "docs" / "manuscript" / "config.yaml").read_text(encoding="utf-8")
    )
    publication = config.get("publication", {})
    preprint_id = publication.get("preprint_id")
    if preprint_id:
        match = ARXIV_ID.match(preprint_id)
        assert match is not None, f"malformed preprint_id: {preprint_id!r}"
        month = int(match.group("yymm")[2:])
        assert 1 <= month <= 12, f"invalid arXiv month in preprint_id: {preprint_id!r}"
    assert preprint_id != "2026.00000"


def test_manuscript_docs_match_current_api_and_paths() -> None:
    docs = PROJECT / "docs" / "manuscript"
    integration = (docs / "06_integration.md").read_text(encoding="utf-8")
    tools = (docs / "05_tools.md").read_text(encoding="utf-8")
    rules = (docs / "04_rules.md").read_text(encoding="utf-8")
    frontmatter = (docs / "00_frontmatter.md").read_text(encoding="utf-8")

    assert '"bib_text"' in integration
    assert "missing_scripts" not in integration
    assert "missing_scripts" not in tools
    assert '"valid": bool' in tools
    assert "soft_count" not in rules
    assert "strong_count" not in rules
    assert "docs/manuscript/figures/" in frontmatter
    assert "`manuscript/figures/`" not in frontmatter
