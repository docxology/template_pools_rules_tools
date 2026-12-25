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

While preparing an unreleased edition, align the manuscript and package
versions with `publication.intended_version` and regenerate the lock. Set
`publication.release_status` to `unreleased`. Keep `last_published_version`,
the recorded version DOI and record URL, and the citation sidecars tied to
the last published edition. The working manuscript can carry the date of
its source snapshot.

When publishing the edition, align the manuscript date with the citation
release date and update the citation sidecars and publication status
together. Keep the concept DOI for the series and use the new edition's
assigned version DOI and record URL.

Build from the committed edition source using the
[pinned integration and render](quickstart.md#full-integration-and-render).
Check the PDF contents destinations, chapter HTML, and slide decks. Keep
the validated reports, manifest, and checksums with the same reader bytes
in the repository and release bundle.

## Finding the readers

The [tracked PDF](../output/pdf/template_pools_rules_tools_combined.pdf)
and [tracked HTML](../output/web/index.html) are snapshots from the last pinned
runner render and may lag the working manuscript. `docs/manuscript/` is the
source of truth for prose and configuration; regenerate `output/manuscript/`,
`output/pdf/`, `output/web/`, `output/slides/`, and
`output/reports/rendered_provenance.json` with the
[pinned integration and render](quickstart.md#full-integration-and-render)
before publishing an edition. An unreleased reader uses the date of its source
snapshot. Use the
[GitHub release page](https://github.com/docxology/template_pools_rules_tools/releases)
to find the published source tag and its checksummed reader archive.
The manuscript configuration records the version DOI and archive URL
for the last published edition.
