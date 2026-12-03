# Publication and forks

The [manuscript configuration](manuscript/config.yaml) holds paper metadata,
publication identifiers, and project rule and render settings. Forks can
copy the [example configuration](manuscript/config.yaml.example) and edit
the new project's citation metadata. The standalone repository's citation
sidecars remain in the root.

From the pinned Template checkout after project registration, regenerate the
README status with the configuration path supplied explicitly.

```sh
uv run python -m infrastructure.publishing.status_report \
  --project "$project" --config "$project/docs/manuscript/config.yaml" --write
```

After regeneration, review the generated status block and footer in
`README.md`. Manuscript links should resolve under `docs/manuscript/`, and
the footer should name `docs/manuscript/config.yaml` as the live configuration.
Run the [offline link check](quickstart.md#full-integration-and-render) before
staging the README.

## Preparing a new edition

Set the release version in the manuscript configuration, package metadata,
and citation sidecars. Regenerate the dependency lock after the package
version changes. Align the manuscript date with the citation release date.
The concept DOI identifies the publication series. Use the new edition's
DOI and record URL for the version-specific fields once they are assigned.

Preserve the tracked output from the previous release until preparing
another release. Build from the committed edition source using the
[pinned integration and render](quickstart.md#full-integration-and-render).
Check the PDF contents destinations, chapter HTML, and slide decks. Keep
the validated reports, manifest, and checksums with the same reader bytes
in the repository and release bundle.
