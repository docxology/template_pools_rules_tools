# Versioning and releases

`pyproject.toml`, the package `__version__` and the working manuscript
track the intended version, currently `2.0.0`. While it is unreleased,
`CITATION.cff`, `codemeta.json` and `.zenodo.json` describe the last published
edition, `1.0.0`. Update them together at publication as described in the
[publishing guide](../publishing.md#preparing-a-new-edition).

Before release: regenerate derived docs, run tests, add release notes under
`docs/releases/`, and tag only with maintainer authorization. Never move or
delete tags or minted DOIs.
