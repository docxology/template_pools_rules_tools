"""Guards against invalid publication identifiers in the manuscript config."""

from __future__ import annotations

import pathlib
import re

import yaml

PROJECT = pathlib.Path(__file__).resolve().parents[1]
ARXIV_ID = re.compile(r"^(?P<yymm>\d{4})\.(?P<num>\d{5})(?:v\d+)?$")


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
