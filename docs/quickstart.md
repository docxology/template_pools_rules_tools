# Run the integration and render the manuscript

## Standalone smoke check

This repository requires Python 3.14 or newer and `uv`. A standalone export
carries its declared public resources under
`_template_resources/{fonds,rules,tools}/templates/`, and the package depends on
the genuine matching `research-project-template` SDK wheel rather than the
source-only monorepo path in `pyproject.toml`.

Set `TEMPLATE_SDK_WHEEL` to the absolute path of the genuine SDK wheel that
matches the pinned version, then prepare the project virtualenv from the
standalone project root. Use a disposable checkout for regeneration because
scripts write into `output/`, which includes tracked publication artifacts.

```sh
: "${TEMPLATE_SDK_WHEEL:?Set the absolute path to the genuine matching SDK wheel}"
uv venv --python 3.14 .venv
uv pip install --python .venv/bin/python "$TEMPLATE_SDK_WHEEL" ".[dev]"
.venv/bin/python -I -m pytest tests/ --cov=src --cov-branch --cov-report=json --cov-fail-under=90
.venv/bin/python scripts/01_validate_sources.py
.venv/bin/python scripts/02_run_integration.py
.venv/bin/python scripts/03_generate_manuscript.py
.venv/bin/python scripts/04_validate_strong_rules.py
```

To run the same check with CPython 3.15, use
`uv venv --python 3.15 .venv` for the environment step.

The complete `_template_resources/` bundle is mandatory. Missing, private, or
symlinked resources fail the acceptance gate; they are not a reduced smoke-run
condition. The coverage JSON report produced by `pytest --cov-report=json`
feeds the strong-rule coverage gate evaluated by
`scripts/04_validate_strong_rules.py`.

## Full integration and render

Use Python 3.14 for the full integration and render (3.15 is also supported for
the project test profile). The verified run used
Python 3.14.10. Install uv, jq, GNU `timeout` or `gtimeout`, Pandoc 3.14,
pandoc-crossref v0.3.26b, and XeLaTeX with the
[Template TeX packages](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/README.md#L565-L574).
Set `POOLS_CHECKOUT` to the absolute path of this checkout. From its parent,
create and initialize the complete pinned runner. Template includes the
tracked runner-root `.gitignore` in the rendered provenance fingerprint.

```sh
git clone https://github.com/docxology/template.git pools-template-runner
cd pools-template-runner
git checkout --detach 87704feae0a4490ef7dad9c931d268e8c30273c2
uv sync --locked --python 3.14
project=projects/working/template_pools_rules_tools
mkdir -p projects/working
git -C "$POOLS_CHECKOUT" worktree add --detach "$PWD/$project" HEAD
export SOURCE_DATE_EPOCH="$(git -C "$project" show -s --format=%ct HEAD)"
mv "$project/output" "$(mktemp -d)/published-output"

uv run pytest "$project/tests" --cov="$project/src" --cov-fail-under=90 \
  --cov-report=json:"$project/coverage.json"
for script in "$project"/scripts/0[1-5]_*.py; do
  uv run python "$script" || exit $?
done
git -C "$project" restore --source=HEAD --worktree -- docs/manuscript/figures/
uv run python scripts/pipeline/stage_03_render.py --project working/template_pools_rules_tools
uv run python scripts/pipeline/stage_04_validate.py --project working/template_pools_rules_tools
uv run python - <<'PY'
from pathlib import Path

from infrastructure.validation.publication.rendered_provenance import validate_current_rendered_provenance

result = validate_current_rendered_provenance(Path.cwd(), "working/template_pools_rules_tools")
if not result.valid:
    raise SystemExit(result.issues)
PY
```

Run the analysis scripts in order. The figure script writes to the checkout's
manuscript figure directory and mirrors the regenerated images and registry
into `output/figures/`. The restore command reinstates the manuscript figure
inputs from the selected commit in the disposable worktree. Stage 03 calls
the hydration hook and renders the output figure mirror. Stage 04 writes the
validation report and rendered provenance, and the final check verifies them
against the committed source and pinned runner. See the
[artifact inventory](resource_contracts.md#outputs) for the result paths.

From the standalone project directory, use Lychee for an offline Markdown link
check and let Git check patch whitespace:

```sh
lychee --offline README.md STANDALONE.md AGENTS.md 'docs/**/*.md'
git diff --check
```
